## A.15.PROD - Production Work, Entity-Identity Inception, and Production Completion Recovery

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Name.** Separate production work, when this entity first exists, and when production was completed.

**At a glance.** Establish which work constituted production or formed part of it. To date first existence, find when the applicable identity rule was first met. To say which work brought that about, trace its effects. To date completion, check when the product met the completion criterion and what else, if anything, the rule for closing the work required. Ask only the questions you need. A history can establish a date or bound even when attribution remains open (§§4.3–4.6, §5.9).

Call one specification or criterion an edition of another only when their C.2.1 `EpistemeEditionRelation` obtains.

**Claim-record gloss.** A local compound relation-bearing claim combines governed facts into one checkable statement. The claims can share facts while answering different questions.

### A.15.PROD:1 - Problem Frame

**Use this when.** You **SHOULD** separate the claims behind “made”, “assembled”, “grew”, “generated” or “finished” when the distinction could change the answer, its grounds or a decision. Look especially for concurrent or nested work, a product identifiable before work ends, or a report of acceptance being used to date completion.

**EntityOfConcern by selected branch.** Production wording is the umbrella. A production-work-participation claim concerns `currentWork`; an entity-inception claim concerns `producedEntity` after inception. Completion needs two claims when Work closure is asserted: the state-satisfaction claim concerns `completionSubject`, while the production-work-completion claim concerns `productionWork` and cites the separate closure governor.

Keep each in its own C.2.1 episteme when persisted; never manufacture a union concern.

**Working reader.** Anyone who must settle a production, identity or completion question in practice, from assembly and construction to research and audit.

**Viewpoint.** You **SHOULD** identify the `EntityOfConcern` for each answer you need and stop once you can give that answer or explain what prevents it.

**First useful move.** You **SHOULD** ask what needs establishing and what any further decision depends on.

1. Is this dated Work the whole production Work for this use, or a declared proper part of it?
2. Under the applicable identity rule, when did this entity first exist? If the recipient also asks which Work brought it into existence, establish how that Work changed the conditions in the rule.
3. Which subject state satisfies the applicable completion criterion, and which declared predicate or local claim makes that satisfaction close the production Work at this boundary?

The practitioner **MUST NOT** substitute one branch's conclusion for another branch's answer. Shared facts may support more than one branch only through each branch's own predicate and applicability.

**What goes wrong if missed.** The first observation becomes the date of creation. A timestamp alone is taken to prove which Work made the change. A later rejection appears to undo earlier completion.

**What this buys.** You can establish what a finishing operation contributed even if the product already existed. A later change can call for rework while leaving the earlier completion finding intact under the criterion that applied then.

**Cross-domain recognition test.** Try the questions on these reports.

| Recognition situation | First current question | Blocked overread |
| --- | --- | --- |
| A fastening step is said to have "produced Car 42". | Is the step whole production work or a proper part, did Car 42 already exist, and which completion criterion applies at the boundary? | The last visible step establishes neither first existence nor completion by narrative order. |
| A culture run or spontaneous biological process is said to have "produced Batch B17". | Does the user need the first time the batch existed, the time it met a state criterion, or attribution to particular Work? For attribution, apply the performer and Work route in section 4.2. | Growth or reaction may ground a transformation, while production through Work requires independently admitted Work and its own attribution basis. |
| A build pipeline is said to have "produced ReleaseBinary 12". | Which dated build work and governed effects first established the artifact identity, or satisfied the build-completion criterion? | Build success, publication, release, deployment, and availability remain different claims. |

For the difference between a missing link to the change and a missing rule for closing the work, see §5.1.

**So-what adoption test.** If the distinction changes what you can schedule, accept, release, audit or reopen, you **SHOULD** recover the separate answers.

**Not this pattern when.** For a single adjacent question you **SHOULD** go straight to its source. Use A.15.1 for the work performed, A.3.4 for the change, A.3.1 for the Method and the subject pattern for identity. Evaluation, evidence, assurance, delivery, acceptance, release, publication and availability each have their own grounds.

For example, to establish use of a tool, trace its contribution to the operation (A.15:4). Date first use only if its boundary is at or before every other qualifying use in the history. Several uses can share that date.

**Local claim and ontology boundary.** This pattern introduces neither a production-Work U-kind nor universal production, inception or completion relation kinds. The default result is a local compound claim under A.6.RCD disposition 2; identify its C.2.1 episteme when a receiving use needs that separate identity.

A reusable predicate-definition episteme is justified when its parameterized participant meanings serve a named use. Consider a derived relation-kind candidate when a named use needs an obtaining occurrence as a participant, comparison object or otherwise identified relation; A.6.RCD and later admission govern that continuation.

### A.15.PROD:2 - Problem

Production speech crosses several ontological boundaries. Dated Work is an occurrence. A transformation is the bounded change of a referent. An identity-specification episteme states when a candidate counts as the entity in question; a named applicability predicate or filled local claim applies it to the candidate basis and boundary. Entity-identity inception is the first boundary at which that applicable rule becomes true.

For completion, a criterion first tests the state of `completionSubject`; a separate closure predicate or local claim says whether that satisfaction closes `productionWork`. A measurement or evaluation result is a separately defined value or episteme about its own concern; it is neither the produced entity nor Work completion.

These boundaries often differ. A ship can first exist while outfitting continues. A car can already exist before a required nut is fastened. A finished product can later be damaged, delivered, rejected, repaired, republished, or made unavailable. One broad production predicate hides those differences and also hides the missing governor when attribution cannot be established.

### A.15.PROD:3 - Forces

| Force | Tension |
| --- | --- |
| Familiar production language vs claim identity | One sentence often carries work participation, entity inception, completion, and later acceptance at once. |
| Narrow work vs containing work | A finishing occurrence may be production work for one bounded use and a proper part of a larger production occurrence for another. |
| Product-class identity before the entity exists | Establish that the identity rule applied to the candidate basis and context at the claimed boundary. You can make this judgement later. No surrogate future entity is needed. |
| Actual work effects vs observation | Logs, deltas, pictures, and first observations may support a claim; named predicates and obtaining facts establish the Work-to-change or change-to-identity links. |
| Work composition vs transformation composition | A.15.1 may ground composite work while no accepted transformation-composition governor exists. |
| First existence vs completion | Identity and completion may coincide, but neither criterion entails the other. |
| Historical truth vs later state | Index earlier completion by its criterion, applicability basis, boundary, and state; later damage, loss, rework, delivery, or acceptance receives a separate claim. |
| Reusable language vs ontology economy | Repeated domain use may justify predicate semantics, but a convenient production label does not justify a universal relation kind. |

### A.15.PROD:4 - Solution

The practitioner **MUST** separate the production questions the recipient needs answered, identify the subject of the requested claim and gather the facts that decide it. Identify the Work when attributing a change or closing production. The practitioner **MUST** state each answer as a separate local compound relation-bearing claim and **MUST** stop or return a blocker when a required predicate, criterion, applicability rule, boundary fact, work granularity, or transformation-composition rule is missing.

When the receiving use needs the separately referable claim, identify its C.2.1 episteme. When the receiving use also depends on availability to an audience through a form or carrier, establish the separate E.24.PUB publication occurrence.

**Core and branch cut.** Start from the production question. For each answer identify the participants and connect the facts through declared predicates or a local compound claim under A.6.RCD disposition 2.

Recover Work, transformations, identity, evidence and later uses under their own rules. Carry over a fact only where it supports the selected claim.

#### A.15.PROD:4.1 - Split the three questions before recovering evidence

| Question | Claim content | Ordinary stopping result | What it does not establish |
| --- | --- | --- | --- |
| Production-work participation | `currentWork` is `productionWork`, or `currentWork` is a declared proper work part of `productionWork` | one local positive or negative compound claim, or a work-grounding blocker | entity inception, completion, delivery, acceptance, or a universal production-work kind |
| Entity-identity inception | `producedEntity` first satisfied the applicable `productIdentitySpecification` at `inceptionBoundary`. Attribution identifies the governed effects of the Work that first satisfied the rule, including the joint effects of separate Work occurrences where applicable | the first time or a supported bound on it. When attributing inception, the supported Work claim or claims, or the missing ground | production completion, later persistence, acceptance, or a reusable binary relation kind |
| Production completion | `completionSubject` satisfies applicable `productionCompletionCriterion` at `completionBoundary`, and a separate declared closure predicate or local claim connects that satisfaction to `productionWork` | one state-satisfaction claim plus, when asserted, one historically indexed Work-completion claim; otherwise the closure blocker | entity inception, delivery, acceptance, release, publication, or availability |

A single record can support claims about different subjects at different times.

#### A.15.PROD:4.2 - Recover the smallest base

The practitioner **MUST** use only objects needed by the selected branch:

| Working name | Object and governor | Required contribution |
| --- | --- | --- |
| `productIdentitySpecification` | one C.2.1 predicate-definition episteme whose subject pattern states the identity rule; any continuing-edition relation to another specification episteme is stated separately | identifies the rule applicable at inception without presupposing a future entity |
| identity-specification applicability basis | one named applicability predicate with its participants and boundary facts, or one filled local compound claim selected under A.6.RCD disposition 2 | applies the specification episteme to the candidate basis, subject context, and candidate `inceptionBoundary`; it introduces no universal applicability relation |
| `producedEntity` | one `U.Entity`, designated only after inception | is the entity whose identity rule first became true |
| `productionMethod` | one `U.Method` under A.3.1 | states the governed way of doing, intended production effect, applicability, and relevant identity or completion criterion meaning |
| `currentWork` | one Work individual admitted under `U.Work` by A.15.1 | designates the world-side dated occurrence; the grounding instructions below recover its basis |
| `productionWork` | one Work individual admitted under `U.Work` by A.15.1 | designates either the same occurrence as `currentWork` or the larger Work occurrence of which `currentWork` is a declared proper part |
| `actualTransformation` | one or more independently identified `U.Transformation` occurrences under A.3.4 | names what changed without becoming the work or the produced entity |
| work-to-change basis | one named domain predicate with Work and transformation participants and obtaining case facts, or one filled local compound claim selected under A.6.RCD disposition 2 | establishes that selected changes are effects of work; coincidence is insufficient |
| `completionSubject` | the state-bearing entity or continuing referent judged by the completion criterion | keeps the criterion's subject explicit instead of applying a product-state test to Work |
| `productionCompletionCriterion` | one C.2.1 predicate-definition episteme whose subject pattern states the state-satisfaction rule; any continuing-edition relation to another criterion episteme is stated separately | specifies which state of `completionSubject` counts as complete under that rule at the candidate boundary |
| production-work closure governor | one declared subject predicate or one filled local A.6.RCD claim that connects criterion satisfaction for `completionSubject` to closure of `productionWork` at the boundary | states why the Work is complete; criterion satisfaction alone does not supply this link |
| local assertion | one C.2.1 episteme | states one answer, including a separate claim for state satisfaction and another for Work completion when both matter |

For `currentWork`, recover every performer through A.13. Apply [A.15.1 §4.1](16-a-15-1---u-work-dated-performed-work-occurrence.md#a15141---definition-and-occurrence-identity) to the independently identified action. Establish its construction and performance history, which Method it actually followed, its extent and the facts placing it within a System boundary throughout that extent under a declared local rule. After admission as Work, state the obtaining `enactsMethod` and containing-System relations for that occurrence.

When this production claim also consumes assignment-bound attribution, reuse the already grounded A.13 assignment occurrence and its directly declared species, then test the separate F.6 relation through that same assignment.

Missing or failed F.6 alone preserves independently admitted Work. If the same finding questions an admission premise, recheck that premise and its dependent claims.

Name an additional enactment, binding, resource-use, or affected-referent relation only when the production claim uses that independently obtaining fact; none is a field stored in the occurrence.

A neighboring object enters only when a named predicate or filled local claim connects it to the selected Work, entity, or claim and omitting that connection could change the required finding, its grounds or the action. Otherwise keep method descriptions, work plans, objectives, commitments, product specifications, evaluation results, and E.24.PUB publication occurrences, forms, and carriers separate. None is constitutive of every production occurrence.

#### A.15.PROD:4.3 - Select one production-work branch

**Whole-work branch.** `currentWork = productionWork` is admissible only when that dated Work enacts `productionMethod`; the method states its intended production effect; a named applicability claim applies the method to this case's inputs and conditions; the named work-to-change predicates obtain for the Work and transformations; and the identity or completion criterion that decides the selected question is named and applicable.

A familiar broader production label establishes no parent work.

**Proper-part branch.** `currentWork` is admissible as a proper part of `productionWork` only when `OperationalPartOf_work` or another A.15.1 work-part relation with fitting occurrence semantics obtains. Interval overlap or concurrency is asserted separately and establishes neither parthood nor coordination.

The containing Work must likewise enact the production method; the method must state its intended production effect; a named applicability claim must apply it to the containing case; the named work-to-change predicates must obtain; and the identity or completion criterion that decides the selected question must be named and applicable. A shared label, project membership, common referent, temporal containment, overlap, or adjacency in a plan establishes no work parthood.

The two branches can support different bounded uses. A nut-fastening occurrence can be the whole production work for a narrowly bounded finishing operation and also a proper part of a larger car-production occurrence, provided each local claim names its extent, criterion, and work relation. `productionWork` is a relation-defined reading of one Work occurrence admitted under `U.Work`, not an intrinsic kind.

#### A.15.PROD:4.4 - Ground actual effects without inventing transformation composition

The practitioner **MUST** first recover every transformation independently through A.3.4: changed referent, exact extent or formal boundary, boundary conditions, before/during/after facts, and continuity or reidentification rule. For each direct link claimed, the practitioner **MUST** then name the declared domain predicate for the Work and transformation, state its participant order and show which facts establish that link.

If no one direct predicate suffices, use a local compound claim selected under A.6.RCD disposition 2 only when its constructor, governed base predicates, participants, and case facts are recoverable.

If neither a direct governor nor a sufficient compound-claim rule exists, keep the Work and transformation separate and return `missing-governor[work-to-change]`. If a governor exists but a deciding case fact is unavailable, return `missing-information`; if the available basis is sufficient and the positive test fails, return `factually unsupported`.

A negative conclusion additionally needs the governor's applicable non-obtaining criterion or complete closure basis.

Temporal overlap, a common changed referent, a delta expression, a log record, or a post-state picture may supply evidence for those facts; the declared predicate or compound claim and its obtaining facts establish the link.

One transformation identified at the resolution needed by the production claim establishes neither presence nor absence of finer transformation parts. Work parts, method parts, samples, temporal subdivisions, concurrent changes, and flow representations do not establish transformation parts or a composite transformation.

If the selected production claim uses only independently identified transformations, continue without a composition claim. If it asserts positive composite-transformation identity, transformation parthood, or transformation holonhood and no accepted governor supplies that basis, return the missing-governor blocker. Composite `identityClosingWork` under A.15.1 does not cure that blocker and does not imply an isomorphic composite transformation.

#### A.15.PROD:4.5 - Recover entity-identity inception

**Definition: A15PROD-D1 (Entity-identity inception).** Entity-identity inception is the boundary at which `producedEntity` first satisfies the identity rule stated by `productIdentitySpecification` and a named applicability predicate or filled local claim applies that specification to the candidate basis, subject context, and boundary.

Plain: **when this entity first exists**. `inceptionBoundary` is a case-local boundary designator, not a second technical term, claim kind, or relation kind.

**When did it first exist?** Read the identity rule for this candidate. Trace each required condition to what could establish or end it, including a change in the rule’s applicability. Look for the relevant events in the production history. Where the list may be incomplete, test whether an earlier qualifying state could have come and gone between observations. A first boundary must itself qualify and precede every other qualifying boundary under the declared order. In a partial order several minimal boundaries may be incomparable. If the order gives no first member, report what it does establish. If the earliest evidence only shows existence at a particular time, say “by then”. A complete state history can settle the time even if the worker is unknown.

**When must several conditions hold together?** Match the candidate, the applicable rule and the versions to which the conditions refer. Within each admissible history intersect the times when all required conditions hold, including renewals and the rule’s own applicability. A time possible for each condition in different histories need never be possible for all of them together. For instance, if each condition holds on a single interval `[sᵢ, eᵢ)` on the same timeline, take `s = max sᵢ` and `e = min eᵢ` over the finite, nonempty list. The joint times are exactly those at least `s` and below `e`. The first is `s` if `s < e`. Otherwise there is no common time. If the rule allows alternatives, take the union of the qualifying times for compatible alternatives **within that history** before finding its first time. Under the declared order check every possible earlier or incomparable boundary (§4.7). Could any of them also qualify? Establish that at least one history fits the evidence. If none does, resolve the discrepancy before deciding when this entity first existed. Otherwise compare the findings across all histories that fit. Give a definite first boundary only if every such history has that same first boundary. Otherwise report what holds across them, such as a supported bound, and what remains open.

**Which Work brought it about?**

1. Identify the C.2.1 predicate-definition episteme `productIdentitySpecification` stating the subject rule.

   Before inception refer to the candidate basis and to Work and its effects.
2. Give the applicability predicate or filled local claim for that specification, basis, context and boundary.
3. Establish `inceptionBoundary` as above. Designate `producedEntity` only on the after-side of that boundary.
4. Identify the contributions to first satisfaction. Several separately admitted Work occurrences may supply jointly necessary conditions. Name one `identityClosingWork` only with grounds for a single occurrence. For a composite establish its A.15.1 admission and work-part relations.
5. Connect each contribution through its governed Work-to-change and change-to-identity grounds to first satisfaction for that candidate, specification and boundary.

   Identify the claim's C.2.1 episteme for separate reference. Add an E.24.PUB occurrence if a named form or carrier must make it available.

A local inception claim **MUST** be indexed by the specification episteme and applicability basis used at `inceptionBoundary`. A later specification episteme does not silently rewrite that earlier claim.

A C.2.1 `EpistemeEditionRelation` can trigger refresh of a dependent use. Check the new specification's own applicability at the boundary in question.

Without that relation assess applicability independently. Reject continuity only on grounds supplied by the continuity rule.

If applicability changes, qualify a new claim or identify its blocker. Preserve the earlier indexed claim.

If separately established contributions together first meet the rule, credit each on the evidence for its effect, even when the works have not been shown to form one composite Work (§5.3). Keep incomparable minimal work composites separate unless a selection rule applies.

**Regulated-identification boundary.** Identifier allocation and entity inception are separate claims. If the applicable subject-identity rule makes allocation constitutive, apply that rule. When a practice keeps allocation at build or registration separate from entity status, the identifier helps identify the candidate again. Establish continuity separately. First existence then requires a separate applicable identity rule; its absence yields the identity-governor blocker.

#### A.15.PROD:4.6 - Recover state satisfaction and historically indexed production completion

Completion wording often hides two claims. Find the rule for counting this product as complete at the time in question. Establish what state the product was in then and any history the rule calls for. Use observations from that time or other evidence that establishes those facts. Apply the rule to that state and history. Then check the order or closure procedure for what the producer still owed. A build can make a file available at 09:11 and still have to keep it accessible for a full minute (§5.9). Check whether the rule for closing that Work makes the product’s state and history sufficient. If it calls for anything else, establish that separately. Where no such rule is available, retain the finding about the product and leave closure open.

The **state-satisfaction claim** names:

- `completionSubject` whose state is judged;
- `completionBoundary`;
- `productionCompletionCriterion` episteme applicable to that subject and boundary;
- the named applicability predicate or filled local claim; and
- the boundary-state facts and the criterion predicate they satisfy.

When persisted, this C.2.1 episteme has `completionSubject` as its EntityOfConcern. It says nothing yet about whether Work is complete.

The separate **production-work-completion claim** names `productionWork`, the state-satisfaction claim, the same boundary, and the declared closure predicate or filled local A.6.RCD claim. Show how that rule closes the Work on this state finding together with any other facts the rule requires. Its EntityOfConcern is `productionWork`.

If no closure governor is available, keep the positive state-satisfaction claim and return `missing-governor[production-work-completion]`; do not apply a subject-state predicate to Work by metonymy.

Index every historical state-satisfaction and Work-completion claim by its criterion episteme, applicability basis, boundary, and boundary-state facts.

Later damage, loss, destruction, delivery, rejection, acceptance, release, publication, or unavailability receives a separate claim. Rework or later production Work that closes under an applicable criterion at a later boundary receives another local Work-completion claim.

Entity-identity inception, criterion satisfaction, and production-Work completion remain separate even when they share a boundary. A later evaluation-result episteme may support one of these claims under a direct evidence-use relation; the branch's declared predicates and facts establish its boundary, subject state, and Work closure.

Past Work and the two completion claims remain addressable after later destruction or evidence decay. A later assertion carries its own evidence currentness and reliance status. The produced entity, measurement or evaluation result, delivered entity, acceptance verdict, release, publication, availability, and downstream effect remain objects and claims defined and tested separately.

**Practice-specific criteria stay local.** NASA systems-engineering guidance, Scrum's Definition of Done, and similar authoritative practice sources can supply a criterion for the subject and practice use they address.

A.15.1 Work identity and a subject-practice closure predicate or local claim separately establish whether criterion satisfaction closes that Work. Transition, delivery, review, and release retain their own claims.

#### A.15.PROD:4.7 - State one local claim and stop

The default A.6.RCD disposition is **local compound relation-bearing claim**. For an ordinary positive answer, the practitioner **MUST**:

1. select one production question the recipient needs answered. If the recipient needs the answer for a further action or decision, name that action or decision and state what the answer must settle;
2. recover the participants, direct predicates, applicability facts, and boundary facts needed by that question;
3. state the smallest readable conjunction of those governed facts and the one answer it supports, or return the missing-information, missing-governor, criterion, applicability, work-granularity, or boundary-state blocker; and
4. keep any durable answer in one truthful C.2.1 episteme with claim content, one `EntityOfConcern`, and an effective reference scheme, then stop without introducing a relation kind, relation signature, or relation occurrence.

This ordinary positive branch does not require the practitioner to name a substrate document, constructor, hidden-witness policy, polarity algebra, or ordered-boundary operator. It requires the governed facts and a readable answer.

Open author-side semantic replay only when A.6.RCD:4.2 requires a substrate pin—nontrivial, interoperability-facing, proof-bearing, high-consequence, or reusable use—or when the current negative claim or first-satisfying-boundary claim depends on negation, witness, ordering, or earliest-boundary semantics.

**Branch constructor semantics for the triggered replay.** These are branch-local claim constructors, not a universal production algebra:

| Branch | Least constructor over governed base claims | Hidden-participant, polarity, and time policy |
| --- | --- | --- |
| production-work participation | establish §4.3 for `productionWork` with its Method, affected referent, changes and applicable criterion. Identify `currentWork` with it or establish the admitted part and the particular A.15.1 work-part relation | retain each participant and conjunct, including transformation and criterion witnesses. A negative needs the substrate's negation law |
| entity-identity inception | select the first boundary satisfying the applicable identity rule over the declared ordered domain. For attribution, include the Work, its governed effects and the Work-to-change and change-to-identity links that establish which Work brought this first satisfaction about | the candidate basis remains distinct from the after-side entity; work parts and actual transformations remain named or follow the substrate's explicit witness policy; incomparable minimal work composites remain plural, and A.15.PROD supplies no arbitrary minimization rule |
| production completion | one boundary-indexed conjunction first states criterion satisfaction for `completionSubject`; a second conjunction states `productionWork`, that satisfaction claim, and the declared closure predicate or local closure rule | the claims keep their different entities of concern; no earliest-boundary operator is implied unless separately required, and missing closure semantics preserves satisfaction while blocking only Work completion |

For DPF or FPF authoring and every other pin-triggering use, the responsible author or modeler **MUST** name the selected substrate and edition and replay its constructor inputs, output claim, applicability, hidden witnesses, polarity law, and temporal policy.

A negative or earliest-boundary claim **MUST** recover the negation, witness, ordering, or selection semantics it consumes even when no broader replay is needed.

If no current substrate supplies semantics that the claim requires, return the **missing-substrate blocker**. A.15.PROD supplies no fallback operator.

For an ordinary positive result, the `EntityOfConcern` is `currentWork` for production-work participation and `producedEntity` for entity-identity inception. Completion uses `completionSubject` for the state-satisfaction episteme and `productionWork` for a separate Work-completion episteme.

A modeler **MUST** split claim content that cannot truthfully concern one entity and **MUST NOT** manufacture a union concern from work, method, transformations, criteria, evidence, and receivers.

A named use of reusable predicate semantics may justify one predicate-definition episteme, with the subject pattern locating its defining ClaimGraph.

Consider a subject-specific derived relation kind when a named use consumes occurrence identity. The subject definition must then state obtaining, applicability, base dependencies and occurrence identity, adding recurrence, cessation and continuation conditions when those distinctions matter. A.6.RCD defines that candidate-construction branch; A.15.PROD defines no such kind admission by itself.

#### A.15.PROD:4.8 - Separate recognition from assurance

**Recognition branch for ordinary work.** Use the three questions in section 1, the branch outcomes in section 4.1, and the ordinary claim rule in section 4.7. Stop with one readable answer or blocker; open only the semantic replay needed for a negative claim, an earliest-boundary judgement, or an A.6.RCD:4.2 substrate pin.

**Assurance branch for authors and high-consequence use.** Replay the basis in six visible groups:

- **Work and Method.** Check work identity and every relied-on work-part relation, the actual `enactsMethod` relation, method applicability, and the intended production effect.
- **Actual change and entity inception.** Check every work-to-change and change-to-identity predicate and retain the explicit non-inference from work or method composition to transformation composition.
- **State satisfaction and Work closure.** Check every criterion-applicability fact and boundary-state satisfaction fact. Keep the state-satisfaction claim separate from the closure predicate or local claim that closes the Work.
- **Claim epistemes and their current basis.** Check the identity-specification and completion-criterion epistemes, the named applicability predicate or filled local claim for each episteme at its claimed boundary, any separately current C.2.1 `EpistemeEditionRelation`, C.2.1 identity, and the evidence-use relations relied on.
- **Deciding premises.** Check that each conclusion is supported by the premises it consumes. Use positive or discriminating cases when needed to establish or explain that dependence; reuse sufficient existing proof or verification.
- **Pinned author substrate.** When A.6.RCD:4.2 requires a pin, DPF and FPF authors **MUST** record the selected substrate and edition and expose direct base predicates, applicability, hidden participants, polarity law, boundary domain and ordering, witness policy, and every earliest-boundary rule used by the claim.

Assurance may warrant reliance on the claim. Work, change, entity inception, and completion remain established by their branch predicates and obtaining facts.

**Assurance scope by use.** Replay only what the reliance consumes. For assurance of a model or declaration, check claim content, one truthful `EntityOfConcern`, reference scheme, participants, predicates, polarity, and boundary indexing.

A conformance use checks that the selected branch reaches one grounded answer or blocker and stops. Each assurance use assesses the stated claim; it neither widens that claim nor replaces the branch predicates and facts.

#### A.15.PROD:4.9 - Run the recovery sequence and stop

Use §4.7 for each question. Go to §4.3 for the whole or part, §4.5 for inception and attribution, §4.6 for completion. Stop with an answer or its blocker.

If later reuse needs a durable claim, identify its C.2.1 episteme; if the receiving use also needs availability through a form or carrier, establish the separate E.24.PUB occurrence.

Open delivery, acceptance, release, publication, availability, result, evidence, assurance, or relation-kind questions only where the requested finding, action or decision requires them. Establish each on its own grounds.



##### A.15.PROD:4.9.1 - Triggered author replay


Continue only for an A.6.RCD:4.2 pin-triggering use or when a negative or earliest-boundary answer consumes additional semantics:

1. name the branch-local constructor and, when a pin is required, the substrate and edition; expose only the inputs, applicability, hidden-participant or witness policy, polarity law, boundary domain and ordering, and temporal rule that can change this answer;
2. for entity inception, verify the ordered candidate-boundary domain and earliest-satisfying rule; for a negative claim, verify the applicable negation law; for completion, keep the claim indexed by its criterion, applicability basis, and boundary;
3. if one required operator or substrate is unavailable, return the missing-substrate blocker rather than lowering the absence to a negative production answer; and
4. stop after the author replay returns the same ordinary answer or blocker.

### A.15.PROD:5 - Archetypal Grounding

The following constructed cases isolate the production questions under stated domain premises. The ReleaseBinary case exposes a complete build-to-inception basis; the other cases retain their named assumptions and conditional claims.

#### A.15.PROD:5.1 - Car 42 and the required nut

**Identity boundary.** Car 42 already satisfies its identity rule before `NutFasteningWork-42`.

**Assignment declaration.** `Car42FasteningAssignmentSpecies` is a directly declared `U.SystemRoleAssignment` species. Its ordered participant positions are holder and assigned system-role kind; their domains are `U.System` and `Car42FasteningPerformerSystemRoleKindDomain`.

**Assignment occurrence rule.** The species applies to fastening Car 42. It assigns `Car42FasteningPerformerSystemRole` when the cell designation and enabled fastening-control connection obtain. The kind's criterion is condition-sensitive control of the specified fastener attachment; stipulated observations show that `FasteningCell-7` satisfies it.

The designation and connection establish `Car42FasteningAssignment-42` from 08:00 to 08:20 UTC on 27 August 2026. Holder, assigned-kind value and that uninterrupted interval identify the occurrence.

**Work and Method basis.** The common route in section 4.2 is instantiated here: A.13 recovers `FasteningCell-7 : U.System` through obtaining `Car42FasteningAssignment-42`. Its independent performance history places `NutFasteningWork-42` from 08:05 to 08:10 UTC on that date, enacting the admitted `Car42FasteningMethod`, within admitted `CarAssemblyService-42` under the declared `FasteningWorkOccursWithinService@Car42` predicate. These facts and the A.13 core independently admit the Work under A.15.1.

The fastening order under Car42FasteningAssignment-42 identifies the nut on Car 42. The cell’s run record ties NutFasteningWork-42 to its execution of that order. This supports the F.6 attribution.

**Actual-change basis.** A.3.4 separately identifies `Car42FastenerAttachmentTransformation`. It concerns the same continuing car and does not bring Car 42 into existence.

**Whole-work branch for the narrow use.** Here `Car42FasteningMethod` applies to this nut and attachment. During `NutFasteningWork-42` the cell tightened the nut and brought about `Car42FastenerAttachmentTransformation`. This satisfies `FasteningWorkChangedAttachment@Car42(work, transformation)`. For the task of making this attachment the fastening is the whole `productionWork`.

**State satisfaction.** Under `Car42FinishingCriterion-v1`, applicable at this boundary, the attachment just achieved suffices for this narrow use. `Car42FinishingStateSatisfactionClaim` has EntityOfConcern `Car42` and states that the car satisfies that criterion.

**Work closure.** Separately, subject-bounded `Car42FasteningClosureRule-v1` supports `Car42FasteningWorkCompletionClaim`, whose EntityOfConcern is `NutFasteningWork-42`, because the required attachment state is satisfied and no required fastening activity remains for this narrow use.

**Wider-work contrast.** For the broader factory use, the same occurrence can be a proper operational part of `CarProductionWork-42` under an A.15.1 part relation. The verb *fasten* and narrative order decide none of these claims.

**Result and missing grounds.** Applying section 4.7 to the case facts returns: **this Work completed the required fastening for this use; Car 42 already existed**. The case uses `Car42FasteningPredicates-v1` for the Work-to-change predicate and `Car42-Claims-v2` for the separate state-satisfaction and Work-completion claims.

If `FasteningWorkChangedAttachment@Car42` is undefined and no other grounded predicate or compound claim links the Work to the change, return `missing-governor[CAR42-FASTENING-WORK-TO-CHANGE]` and obtain its governing predicate before attributing the attachment change to this Work.

If `Car42FasteningClosureRule-v1` is absent and no other established rule closes this Work, preserve the independently grounded `Car42FinishingStateSatisfactionClaim` and return `missing-governor[CAR42-FASTENING-WORK-COMPLETION]`; obtain the completion rule before claiming that this Work completed the required fastening. These two missing grounds concern different claims.

#### A.15.PROD:5.2 - Incomplete but identifiable Ship 27

**Identity rule and applicability.** Ship-identity specification episteme `SHIP-ID-2` states the hull-closure rule. Local applicability claim `ShipIdentitySpecApplies-2` applies it to candidate hull basis `Ship27-HullBasis`, yard context `Yard-27`, and the ordered candidate boundaries ending at `inceptionBoundary`.

**Entity inception before later Work ends.** The hull first meets the closure rule at `inceptionBoundary` (`tI` in the replay below). At every earlier candidate boundary it was still open. Outfitting, software installation, trials and commissioning can continue after Ship 27 first exists under `SHIP-ID-2` and `ShipIdentitySpecApplies-2`.

**Ordinary answer.** Ship 27 first exists at `inceptionBoundary` under that specification and applicability basis; later Work continues, and production completion remains a separate question.

**Continuing edition — assignment declaration.** `ShipIdentityRuleRevisionAssignmentSpecies` is a directly declared `U.SystemRoleAssignment` species. Its ordered positions are holder and assigned system-role kind, with holder domain `U.System` and assigned-kind domain `ShipIdentityRuleReviserSystemRoleKindDomain`.

**Continuing edition — assignment predicate.** The assignment predicate applies to ship-identity revision in `Yard-27`. It obtains when the holder is designated to revise that rule and has the operative access needed for revision. `ShipIdentityRuleReviserSystemRole` requires controlled revision that preserves the declared identity claims and exposes a changed claim; the stipulated revision actions satisfy this criterion independently of Work admission.

The designation and access establish the assignment from 10:00 to 11:00 UTC on 27 August 2026. Holder, assigned-kind value, `Yard-27` and that uninterrupted interval identify one occurrence.

**Continuing edition — Work and Method.** Applying the common route in section 4.2, A.13 recovers `YardIdentityGovernanceSystem` through obtaining `ShipIdentityRuleReviserAssignment-2R`, whose assigned-kind value is `ShipIdentityRuleReviserSystemRole` and whose interval covers the full Work. The independent revision history runs from 10:05 to 10:30 UTC in that interval, enacts the admitted `ShipIdentityRuleRevisionMethod`, and lies within admitted `YardGovernanceService-27` under the declared `IdentityRevisionOccursWithinService@Yard27` predicate. With the A.13 core, these facts independently admit `ShipIdentityRuleRevisionWork-2R` under A.15.1.

The yard commissioned this rule revision under ShipIdentityRuleReviserAssignment-2R, and the recorded revision identifies ShipIdentityRuleRevisionWork-2R as the response to that commission. These facts support the F.6 attribution.

**Source expression and predicate.** C.2.P recovers the source expression *hull assembly closes Ship 27 identity* in `SHIP-ID-2`. Predicate-definition episteme `YardRevisionSourceUsePredicates-v1` declares case-local predicate `usesAsRevisionSource(work, sourceEpisteme)` with participant order `<revision Work, source episteme>`.

**Source-use obtaining test.** The predicate applies only to ship-identity revision Work under `ShipIdentityRuleRevisionMethod`. For such Work it holds exactly when that Method application opens the source episteme and uses the selected source claim as a premise.

**Edition basis.** The source-use participants are `ShipIdentityRuleRevisionWork-2R` and `SHIP-ID-2`. The revision Work opens `SHIP-ID-2`, selects its hull-closure claim as an explicit premise, and produces `SHIP-ID-2R`, whose separate C.2.1 ClaimContent says that hull assembly plus installed propulsion closes Ship 27 identity. Those facts make `usesAsRevisionSource(ShipIdentityRuleRevisionWork-2R, SHIP-ID-2)` obtain.

Under the local rule, a revision of what suffices for identity continues `SHIP-ID-2` exactly when it uses that source, identifies the correction and keeps the same identity-rule definition as EntityOfConcern, ship, hull basis, hull-closure requirement and reference scheme. This revision uses the source as shown above, preserves those features and adds installed propulsion as a requirement. Thus `ShipIdentitySpecEdition-2-to-2R : EpistemeEditionRelation` obtains for `SHIP-ID-2` and `SHIP-ID-2R`.

The performer, Method, Work, provenance, and replacement facts supply evidence for the test; no label makes continuity true. The lineage carries forward neither old applicability nor a new inception boundary.

**Lineage blockers.** Keep the two failures distinct:

- If the source-use predicate is not defined, return `missing-governor[SHIP-IDENTITY-REVISION-SOURCE-USE]`.
- If its definition is current but the premise-selection facts cannot be recovered, return `missing-information[SHIP-IDENTITY-REVISION-SOURCE-USE]`.

Either result keeps `SHIP-ID-2R` usable as a separately identified specification episteme but leaves `ShipIdentitySpecEdition-2-to-2R` unestablished. A similar title, later date, common publisher, or bare provenance edge does not restore that lineage.

**Unestablished continuity.** `SHIP-ID-3` is another specification episteme, but this case establishes no `EpistemeEditionRelation` from `SHIP-ID-2` or `SHIP-ID-2R` to it. That leaves continuity unresolved; it does not establish a negative result. A later date, similar ship terminology, and use by the same yard do not make it an edition.

A use selecting `SHIP-ID-3` must establish its applicability independently and constitute a separately qualified C.2.1 claim or return the blocker; lineage-based refresh cannot substitute it for either earlier specification.

The continuing edition reopens dependent current uses through the named lineage. A separately identified specification with unresolved continuity needs its own applicability basis without altering earlier claims.

**Author-side substrate.** Substrate edition `YardIdentityHistory-v3` defines time-indexed conjunction over the named work, applicability, actual-effect, work-to-change, change-to-identity, and identity-satisfaction claims. It also defines earliest selection over its declared ordered candidate-boundary domain.

The yard orders these boundaries on one timeline. The replay returns `tI` because the identity predicate stated by `SHIP-ID-2` is false at every earlier candidate boundary and true at `tI`. Work and transformation witnesses remain named.

**Nearest substrate failure.** A snapshot substrate can conjoin facts at `tI` but supplies no ordered boundary domain or earliest-selection law. It cannot establish inception even if a later image satisfies the rule, so the branch returns the missing-substrate blocker rather than treating first observation as first existence.

The example adds no universal earliest operator or arbitrary minimal-work selection.

**Designation is not identity.** The cited IMO integrated scheme uses an IMO ship identification number as a stable designator across later flag, name, ownership, or type changes and states that allocation does not define ship status. Ship identity and continuity therefore require their applicable subject rules.

If the receiving use cannot recover a separate ship-identity rule for this candidate basis and boundary, the inception branch returns the identity-governor blocker.

**Larger Work.** A larger production-work occurrence contains the identity-closing and later Work through declared A.15.1 part relations.

**State satisfaction.** At `completionBoundary`, one claim may state that Ship 27's state satisfies the applicable completion criterion.

**Work closure.** A separate yard closure predicate or local claim must connect that satisfaction to completion of the larger production Work. Without it, preserve the state claim and return `missing-governor[SHIP27-PRODUCTION-WORK-COMPLETION]`.

Delivery, class acceptance, and operational release remain separate. The sentence `the yard produced Ship 27` is admissible only after the writer selects Work participation, first existence, state satisfaction, or Work completion.

#### A.15.PROD:5.3 - Nested and concurrent attribution

**Recover the joint contribution.** Begin with the identity rule for the particular product. Suppose the rule for a release requires the accepted bytes and a valid signed manifest for those same bytes in the store. Establish which Work supplied each and when the two conditions first held together. Identical service names and execution times could accompany a manifest for another build. That manifest would leave the rule unsatisfied. If both contributions were needed and both were performed within this production Work, identify the relevant composite under A.15.1. If an accepted manifest was already available and was reused, its availability contributes to the result. Attribute a new manifest-producing Work to this execution only on evidence that it occurred as part of it.

**Plural minimal composites.** When two incomparable minimal composites qualify, keep both accounts of the same inception, each with the applicable specification and grounds. Having two accounts establishes neither a second inception nor transformation composition.

**Epistemic basis remains separate.** The identity-specification and completion-criterion epistemes remain cited by the local claims. Each applicability basis remains its named predicate or filled local claim, and any C.2.1 edition relation between such epistemes is separate. None is a work participant.

#### A.15.PROD:5.4 - Pressure adjustment without entity inception

**Work, Method, and change.** A dated pressure-adjustment Work occurrence may enact a pressure-adjustment method, while A.3.4 independently identifies a pressure transformation.

**Work-to-change claim.** Use the direct subject predicate or a sufficient local compound rule relating the Work and transformation. When its applicability conditions and case facts establish the relation, state the positive claim.

If neither rule is available, keep the two occurrences separately identified and return `missing-governor[pressure-work-to-change]`. An unavailable deciding fact yields `missing-information`; under an applicable rule, sufficient facts that fail the positive test yield `factually unsupported`. Report known inapplicability separately.

A negative claim additionally needs the applicable non-obtaining criterion or complete closure basis under §4.4.

**Stop.** If the affected vessel or process already exists and no production-completion criterion is current, the result records the Work, the transformation, and their obtaining Work-to-change predicate. The production-work-participation, entity-inception, and completion branches remain unopened.

#### A.15.PROD:5.5 - Can we date first existence without composing the PumpSkid changes?

**Actual Work and change.** Mounting, wiring, fluid-connection, and whole-configuration changes may each be independently identified under A.3.4, and work parts may be grounded under A.15.1.

**Inception basis.** Apply the PumpSkid identity rule to the candidate configuration at the relevant boundaries. To date first existence, establish the first satisfaction within the stated history or report the bound that history supplies. To attribute inception to the named assembly Work, also establish its relation to the changes and their role in first satisfying the identity rule. If those links remain open, retain the supported timing conclusion.

**Transformation-composition boundary.** Suppose the case supplies no rule for composing the changes. A claim requiring composite-transformation identity or transformation parthood then stops at `missing-governor[transformation-composition]`. Work or method decomposition cannot supply that rule.

#### A.15.PROD:5.6 - Completion persists after later destruction

**Historical positive case.** The product's state satisfied criterion episteme `PC-3` at boundary `tC`, and the subject-practice closure rule made that satisfaction sufficient to close the named production Work.

`CompletionHistory-v1` keeps the Work identity, applicability of `PC-3`, subject-state facts at `tC`, state-satisfaction claim, and separate Work-completion claim explicit. The two claims keep their different entities of concern. The history uses the declared boundary and does not apply an earliest operator.

Record a later accident and destruction in separate claims while retaining the historical claims at `tC`.

**Nearest historical failure.** Keep the later certificate or an unindexed current-state predicate, but remove the semantics that say the subject satisfied `PC-3` at `tC`. The historical check then returns the missing-substrate blocker; neither the certificate nor the current-state predicate supplies the missing boundary-indexed satisfaction or Work-completion basis.

If only the closure rule is missing, the state-satisfaction claim remains and only Work completion returns its missing governor. Current evidence, availability, replacement Work, acceptance status, and insurance decisions remain separate.

#### A.15.PROD:5.7 - Non-agentive biological synthesis

**Actual transformation.** A spontaneous reaction or biological growth process may be independently grounded as one or more actual transformations under A.3.4. The transformed referent may be a `U.System`; the performer question remains separate.

**Performer and Work result.** Apply the common route in section 4.2. A production-through-Work claim opens only after A.13 recovers every performer and A.15.1 independently admits dated Work with an applicable enacted Method. This case stipulates neither basis, so it retains the referent and transformations and returns the performer/Work blocker.

Assignment-bound attribution and F.6 are additional only when the receiving use consumes them; their absence is not itself a Work-membership failure.

The identity rule and history can date first existence or bound it. Apply the state criterion to dated facts about the batch to establish when it met the condition, or the bound on that time that the facts support. Closing production Work requires an applicable closure rule and the Work to which it applies. Attribute the growth to a particular performer only when the relevant performance and its effect have been established.

#### A.15.PROD:5.8 - Scrum Increment before review or release

**Product-state and identity basis.** The Scrum Guide and one organizational Definition of Done episteme are authoritative practice sources for this bounded software-product use. When `PBI-84` first satisfies that criterion at `tD`, the local product-state and Increment-identity claims may be stated under their applicability rules. Work that does not meet that Definition of Done is not part of the Increment.

**Review and release stay separate.** Multiple Increments may exist before Sprint Review, and review is not a release gate.

**A.15.PROD use.** The pattern may use the applicable Definition of Done for the state-satisfaction or identity question it answers, while keeping Sprint Review, delivery, and release separate.

**Work-completion boundary.** The guide does not identify A.15.1 Work, its performer basis, or a local predicate that makes satisfaction close that Work. A Work-completion claim therefore needs an additional subject-practice closure governor.

Otherwise keep the product-state claim and return the Work-completion blocker.

#### A.15.PROD:5.9 - ReleaseBinary 12: complete build-to-inception replay

BuildOps asks **when `ReleaseBinary_12` first existed**. A reviewer also asks **which Work produced it**.

**Ordinary answer.** The store first held the required tuple at 09:11. The runner's build wrote it and thereby satisfied the identity rule. The table gives the grounds for timing and attribution. A.15.1:6.7.1 gives the separate grounds for completion at 09:12.

| Needed fact | Case fact |
| --- | --- |
| Work, performer, and method | Applying the common route in section 4.2, A.15.1:6.7.1 first reuses `BuildRunner_A : U.System`'s A.13 core for this action, including the direct assignment species and obtaining occurrence `BuildRunnerAssignment_2026-07-21`; A.15.1 then independently admits `ReleaseBinary12_BuildWork_2026-07-21T0900_0912 : U.Work` from its performance history, enacted Method `ReproducibleBuild@BuildOps-v12`, interval 09:00–09:12, and the obtaining `BuildWorkOccursWithinServiceBoundary` relation to `BuildService_A`. The build request assigns this release build under BuildRunnerAssignment_2026-07-21, and the runner’s execution record ties this build Work to that request. This supports the F.6 attribution. The enacted Method states the intended effect of producing an immutable binary. Method-applicability claim `ReproducibleBuildApplies-12` applies that Method to build input and configuration `BuildInputSet_12`. |
| Application and candidate basis | After the produced entity exists, A.6.1 application `BuildApplication_12` has result binding `builtBinary -> ReleaseBinary_12`; that binding designates the returned entity but establishes neither its inception nor its boundary. The same identified application is an application of declared operation `storeWrite@BuildOps-v12` and has argument binding `storeTarget -> ArtifactStorePartition_12`; A.15.1:6.7.1 uses this application and binding in the obtaining test for the named Work-to-transformation predicate below. Before inception, `BuildOutputBasis_12` designates the candidate bytes, manifest, digest, and their positions in that partition, not a surrogate future binary. |
| Actual transformation | A.3.4 identifies `ArtifactStorePopulationTransformation_12 : U.Transformation` in `ArtifactStorePartition_12`. A complete store history from the first admissible boundary at 09:00 shows no qualifying tuple before 09:11. At 09:11 the immutable bytes, matching manifest and digest become addressable together by that digest and remain so through 09:12. |
| Work to change | A.15.1:6.7.1's BuildOps relation specification declares `BuildWorkPopulatedStore@BuildOps-v12(work, transformation)` with participant order `<work, transformation>`. The build wrote the tuple through its application to the bound target at 09:11. That write produced the change, making `BuildWorkPopulatedStore@BuildOps-v12(ReleaseBinary12_BuildWork_2026-07-21T0900_0912, ArtifactStorePopulationTransformation_12)` obtain. Shared timing or the result binding alone would not establish this predicate. |
| Identity criterion and applicability | Predicate-definition episteme `ReleaseBinaryIdentitySpec_v12` says that this BuildOps binary exists when one immutable byte sequence, manifest, and digest are fixed together and addressable by that digest in `ArtifactStorePartition_12`. Applicability claim `ReleaseBinaryIdentitySpecApplies-12` applies that episteme to `BuildOutputBasis_12`, the BuildOps-v12 context, and the ordered candidate boundaries from 09:00 through 09:12. This is the criterion episteme for the selected inception question; `BuildCompletionCriterion_v12` belongs to the separate completion question at 09:12. |
| Change to identity | BuildOps predicate-definition episteme `ReleaseBinaryIdentityPredicates-v12` declares case-local predicate `StorePopulationClosedBinaryIdentity@BuildOps-v12(transformation, identitySpecification, candidateBasis, boundary, producedEntity)` with that participant order. Its test requires that the applicable identity rule did not hold at any earlier admissible candidate boundary and that the governed store change brought about its first satisfaction at the named boundary. The stipulated case facts make it obtain for `<ArtifactStorePopulationTransformation_12, ReleaseBinaryIdentitySpec_v12, BuildOutputBasis_12, 09:11, ReleaseBinary_12>`. |
| Local result | C.2.1 episteme `ReleaseBinary12InceptionClaim` has `EntityOfConcern = ReleaseBinary_12` and states only that this entity first exists at 09:11 through the governed effects of `ReleaseBinary12_BuildWork_2026-07-21T0900_0912` under `ReleaseBinaryIdentitySpec_v12` and `ReleaseBinaryIdentitySpecApplies-12`. It asserts neither build completion nor verification, transfer, acceptance, release, deployment, publication, or availability. |

**Nearest failing variant.**

Remove just the declaration and obtaining fact for `StorePopulationClosedBinaryIdentity@BuildOps-v12`. Assume no other predicate or grounded compound claim connects the change to inception. Keep the independent store history, applicability, result binding and Work-to-change facts.

The history still gives 09:11 as the first time. Attribution returns `missing-governor[RELEASE-BINARY-CHANGE-TO-IDENTITY]` for `<ArtifactStorePopulationTransformation_12, ReleaseBinaryIdentitySpec_v12, BuildOutputBasis_12, 09:11, ReleaseBinary_12>`. If the earlier history is also lost and only the 09:11 state survives, retain “existed by 09:11”.

**Author-side replay of the same result.** Case substrate `ReleaseBinaryInceptionClaims-v1` defines a time-indexed conjunction over the named Work, performer basis, method applicability, the performed `storeWrite` application fact (not the later result binding), affected referent, transformation, work-to-change predicate, identity specification, applicability claim, and change-to-identity predicate.

On its timeline from 09:00 to 09:12 select the least boundary where the applicable identity rule holds. The history in the table gives 09:11. The additional Work and change facts then support `ReleaseBinary12InceptionClaim`.

In the failing variant this constructor lacks the change-to-identity conjunct and returns `missing-governor[RELEASE-BINARY-CHANGE-TO-IDENTITY]` for the claim attributing inception to the build Work. The independent time conclusion retains the extent supported by the state history. These case-local predicates and this substrate introduce no universal production, work-to-change, or change-to-identity relation kind.

### A.15.PROD:6 - Bias-Annotation

**Scope limitation.** These annotations cover the three production-recovery branches and their named neighboring claims; they do not classify production language outside a current A.15.PROD use.

| Bias | Countermeasure |
| --- | --- |
| Verb bias | The countermeasure treats *make*, *produce*, *build*, *finish*, and *complete* as retrieval cues and selects one of the three questions by facts. |
| Record bias | The countermeasure keeps plans, logs, pictures, tickets, certificates, and publications as epistemic or publication objects until direct relations connect them to work, change, identity, or completion. |
| Final-step bias | The check rejects creation by last-visible-step order and replays the applicable identity-specification episteme, its applicability basis, and the work effects. |
| Container bias | A project, factory, batch, case, or common referent supplies no proof of work parthood or production attribution. |
| Composition bias | Work parts, method parts, samples, and flow structure supply no transformation-part inference. |
| Present-state bias | The check evaluates completion at its historical boundary under the criterion episteme used there, not only from the entity's current state. |
| Universal-relation bias | The countermeasure prefers the local compound claim that answers the receiver over a broad production relation name. |

### A.15.PROD:7 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-A15.PROD-1` | The receiving use selects production-work participation, entity-identity inception, production completion, or a subset. One branch conclusion is never another branch's answer; shared facts support each branch only through its own predicate and applicability. |
| `CC-A15.PROD-2` | `currentWork` and `productionWork` designate A.15.1 Work occurrences admitted under `U.Work`, not plans, labels, methods, logs, publications, or records that describe those occurrences. |
| `CC-A15.PROD-3` | The whole-work branch names actual `enactsMethod`, method applicability and intended production effect, affected referent, work-to-change facts, and the criterion applicable at the boundary the receiver asks about. |
| `CC-A15.PROD-4` | The proper-part branch names an A.15.1 work-part relation and gives the containing work the same grounding required by the whole-work branch. |
| `CC-A15.PROD-5` | Every actual transformation is independently identified under A.3.4; work, method, samples, temporal subdivision, and flow representations do not imply transformation composition. |
| `CC-A15.PROD-6` | Every Work-to-change and change-to-identity link names a declared predicate with participant order and obtaining facts or a filled local A.6.RCD claim. Completion separately names the criterion-satisfaction predicate for `completionSubject` and the closure predicate or local claim for `productionWork`; neither substitutes for the other. |
| `CC-A15.PROD-7` | `productIdentitySpecification` is identified as a C.2.1 episteme without a surrogate future `producedEntity`. A named applicability predicate or filled local claim applies it to the candidate basis, subject context, and `inceptionBoundary`, and the entity is designated only once that applicable rule first holds. Distinguish this boundary from the time the claim is recorded. Publication availability, when required, is a separate E.24.PUB occurrence. Any claim that this is an edition of another specification names an obtaining C.2.1 `EpistemeEditionRelation`. |
| `CC-A15.PROD-8` | Apply `A15PROD-D1` to `producedEntity` under `productIdentitySpecification` and its applicability basis. Establish first satisfaction at `inceptionBoundary` across the admissible history, including alternatives. For attribution also identify the contributing Work and effects under §4.5. |
| `CC-A15.PROD-9` | For separately admitted Work occurrences whose effects jointly first satisfy the identity rule, establish each contribution, their joint sufficiency and the boundary. For a claim that these works constitute one identity-closing Work, establish the composite and its A.15.1 work-part relations. Incomparable minimal composites remain plural. Retain the applicable identity specification in each account. |
| `CC-A15.PROD-10` | A completion use first names `completionSubject`, criterion episteme, applicability, boundary-state facts, and state-satisfaction predicate. A separate Work-completion claim names `productionWork` and the closure predicate or local claim that closes it on that finding and any additional grounds the rule requires. Missing closure semantics blocks only Work completion. |
| `CC-A15.PROD-11` | Historical state-satisfaction and Work-completion claims retain their criterion episteme, applicability basis, boundary, and boundary-state facts. Rework, a later criterion, damage, loss, delivery, acceptance, release, publication, or availability receives a separate claim. |
| `CC-A15.PROD-12` | Each separately identified local assertion is one C.2.1 episteme with one truthful `EntityOfConcern`, claim content, effective reference scheme, and decided positive or negative polarity; no union concern is manufactured, and unresolved information sufficiency or reliance remains separately evaluated. |
| `CC-A15.PROD-13` | An unresolved basis is returned as the missing-information, missing-governor, work-granularity, criterion, applicability, boundary-state, or transformation-composition blocker, not as a third predicate value. |
| `CC-A15.PROD-14` | This pattern introduces no universal production relation kind, `U.ProductionWork`, relation signature, or relation occurrence and asserts no universal reducibility. A subject-specific candidate requires A.6.RCD when a named use consumes occurrence identity; its definition states obtaining, applicability, base dependencies and occurrence identity, with recurrence, cessation and continuation when relevant. A primitive candidate additionally demonstrates failed lossless derivation, one action-facing distinction every accepted derivation loses, and independent receiving uses. |
| `CC-A15.PROD-15` | Recognition and assurance remain separate. Evidence and evaluation can support a branch claim; the branch predicates and obtaining facts establish Work, transformation, entity inception, or completion. |
| `CC-A15.PROD-16` | The produced entity, measurement or evaluation result, delivered entity, acceptance verdict, release, publication, availability, and downstream effect remain distinct; each positive claim names its declared predicate or its own subject pattern, and a missing predicate returns the corresponding blocker. |
| `CC-A15.PROD-17` | A practice-specific source is used only for the branch question it answers: a stable identifier alone does not establish entity status or inception; a systems-engineering realization criterion does not collapse transition into completion; and a Scrum Definition of Done does not supply work identity, effects, review, or release. |
| `CC-A15.PROD-18` | An ordinary positive local claim names its governed base facts, the Method and/or criterion applicability consumed by its branch, readable conjunction, answer, and stop without requiring a substrate document. A pin-triggering use names the substrate and edition and replays only the constructor semantics it consumes. A negative or earliest-boundary claim exposes its polarity, witness, boundary-domain, ordering, or selection law; unavailable required semantics returns the missing-substrate blocker. |

### A.15.PROD:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure | Repair |
| --- | --- | --- |
| Every work-caused transformation is production | Modification of a continuing entity is treated as entity creation or completed production. | The repair first recovers work plus actual change and opens only the production question needed by the receiver. |
| The final visible step created the product | Narrative order substitutes for first satisfaction. | Date first satisfaction of the applicable identity rule. For attribution also establish the contributing Work and effects. Name a single `identityClosingWork` only on evidence for that occurrence. |
| Plan or log as production work | Intended or recorded material is treated as the dated occurrence. | The repair recovers A.15.1 work and relates plan, log, and evidence separately. |
| Shared label as work parthood | Two occurrences called *assembly* are treated as parent and part. | The repair states the A.15.1 work-part relation or keeps the occurrences separate. |
| Work parts imply transformation parts | Composite work is used as proof of a composite transformation. | The repair keeps transformations independently identified and returns the missing transformation-composition governor when needed. |
| Completion equals acceptance | A later customer or regulator verdict is used as the production-completion criterion. | State completion at its historical boundary and govern acceptance separately. |
| Current damage erases completion | Present nonconformance is used to deny an earlier satisfied criterion. | Keep the earlier claim indexed by its criterion, applicability basis, boundary, and boundary state; state the later transformation separately. |
| One omnibus production episteme | Work, inception, completion, delivery, and evidence are put into one claim with a union concern. | The repair splits one local C.2.1 episteme per selected question and neighboring claim. |
| Relation-name escalation | Familiar production wording is promoted to a universal relation kind. | The repair stops at A.6.RCD disposition 2 unless the named use of reusable predicate semantics or occurrence identity justifies the corresponding A.6.RCD continuation. |

### A.15.PROD:9 - Consequences

| Benefits | Trade-offs and mitigations |
| --- | --- |
| Production attribution becomes replayable at work boundaries. | More than one local claim may replace one familiar sentence; the three-question first move keeps ordinary use short. |
| Entity first-existence and production completion no longer overwrite each other. | The added cost is one identity-specification or completion-criterion episteme and its applicability basis for each current claim; name a separate C.2.1 edition relation only when lineage is current. Reuse the specification episteme already identified by the subject pattern instead of copying it. |
| Narrow and containing production work can coexist without a new kind. | Missing work-part grounds leave the containing Work claim open. Separately established contributions remain available. |
| Historical completion survives later change while current evidence remains refreshable. | Boundary truth and present reliance stay separate; the patterns governing evidence and refresh define or constrain current reliance. |
| Missing transformation composition no longer blocks independent production claims. | A composition-dependent claim stops at a blocker; independently identified transformations and blockers remain useful results. |

### A.15.PROD:10 - Rationale

Production-work participation, first existence and completion can concern different entities, predicates and boundaries. A branch-local claim connects the declared predicates and obtaining case facts needed by one receiving question. The bases differ across manufacturing, construction, biology, software and epistemic production; naming those bases preserves the domain distinctions and locates a missing predicate. A subject-specific use requiring another relation follows A.6.RCD.

Use A.6.RCD when a named use needs reusable participant meanings or relation-occurrence identity. Predicate reuse alone stops at a reusable predicate-definition episteme. A derived-kind candidate additionally states obtaining, applicability, base dependencies and stable occurrence identity, with recurrence, cessation and continuation when relevant. A primitive candidate additionally requires failed lossless derivation, one action-facing distinction lost by every accepted derivation, and independent receiving uses. This pattern neither forbids nor admits a subject-specific derived or primitive relation kind.

The three-question split also preserves temporal distinctions. Work may begin before an entity exists and continue after it first exists. Completion may occur at inception or later. Delivery, acceptance, release, publication, and availability may occur later still. Keeping each boundary and criterion separate gives practitioners useful historical claims without treating every neighboring event as part of production identity.

### A.15.PROD:11 - SoTA-Echoing

The Method combines Work identity and parthood with criteria supplied by each practice. Scrum, NASA and IMO have authority for the particular questions below. The other sources offer comparisons in manufacturing, product information, event logs, construction and provenance.

For the joint timing calculation in §4.5, [Abo Khamis et al., *The Complexity of Boolean Conjunctive Queries with Intersection Joins*](https://arxiv.org/abs/2106.13342) explain the test for a common point of several intervals. The identity rule determines which facts to match. Dating first satisfaction further requires an order and coverage of earlier candidates.

| Source, named branch question, and classification | Answer carried into A.15.PROD | Use and limit |
| --- | --- | --- |
| Schwaber and Sutherland, [*The Scrum Guide*](https://scrumguides.org/scrum-guide.html), official edition 2020. **Authoritative practice source for the bounded Scrum question.** | The guide makes the applicable Definition of Done the quality-state criterion, says that an Increment is born when a Product Backlog item meets it, excludes work that does not meet it, permits multiple Increments before Sprint Review, and says that review is not a release gate. The guide does not identify Work or provide the subject-practice rule that closes Work. | **Adopt for this bounded practice question, not as SoTA or a cross-domain production rule.** The Definition of Done supplies only the branch-specific criterion; a Sprint, backlog item, Increment label, review, or release supplies neither the A.15.1 Work, its performer and effects, nor a universal production rule. |
| NASA [NPR 7123.1D, *Systems Engineering Processes and Requirements*](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=Chapter3) and the official [NASA Systems Engineering Handbook product-realization guidance](https://www.nasa.gov/reference/5-0-product-realization/). **Authoritative agency practice source family for its tailored realization question.** | The sources distinguish implementation or integration, verification, validation, and transition. The handbook also keeps a validated end product separate from its later transition to the next product layer or user. They do not identify the local Work or make criterion satisfaction close that Work. | **Adopt for the named NASA practice branch, not as SoTA or a universal completion rule.** The tailored product-layer success, verification, or validation criterion can supply a local state-satisfaction basis; a validation report, transition record, or delivery is not the world-side boundary or the separate Work-closure governor. |
| IMO [Resolution A.1215(34), *Integrated IMO Identification Number Scheme*](https://wwwcdn.imo.org/localresources/en/OurWork/IIIS/Documents/A%2034-Res.1215%20-%20INTEGRATED%20IMO%20IDENTIFICATION%20NUMBER%20SCHEME%20%28Secretariat%29.pdf) and [Circular Letter No.5096](https://wwwcdn.imo.org/localresources/en/OurWork/IIIS/Documents/Circular%20Letter%20No.5096%20-%20Implementation%20of%20Resolution%20A.1215%2834%29%20-%20IMO%20Integrated%20Identification%20Number%20Scheme%20%28Secretariat%29.pdf). **Authoritative regulatory source family for ship designation.** | The cited scheme allocates an identifier at build or first registration, keeps it unchanged through the ship's life, and says that allocation does not define ship status. It supplies neither an applicable identity rule nor inception or Work completion. | **Adopt the stable-designation boundary, not as SoTA or an identity-inception rule.** The number can help reidentify Ship 27 but does not by itself make the hull basis the ship, locate first existence, or establish completion, delivery, or operational status. |
| [IEC 62264-2:2026](https://webstore.iec.ch/en/publication/75127). **Standard reference for the manufacturing-information question: which operations objects and relationships can an interface exchange?** | Sections 4.2, 4.6, and 4.8 keep work, actual resources, criterion or test content, boundary-state facts, records, and evaluation results separately recoverable; case 5.6 preserves an earlier completion claim after later destruction. | **Adopt and adapt as an information-interface reference, not a SoTA-bearing production-recovery answer.** An exchanged operations object, record, test result, or work definition establishes neither a Work occurrence admitted under `U.Work` nor any work-to-change, inception, or completion fact by form. |
| Failla, Rossoni, Quirini, and Colombo, ["Managing lifecycle of product information with an ontology-based knowledge framework"](https://doi.org/10.1016/j.jii.2025.100820), 2025. **Research proposal for the product-information traceability question.** | Sections 4.2 and 4.8 and cases 5.2 and 5.5 preserve traceability between product knowledge and a project instance while keeping templates, cloned information individuals, records, and the project-world entity distinct. | **Adapt for product-information lifecycle traceability, not physical or project-world inception.** The paper does not supply A.15.PROD's identity-specification applicability, earliest world-side boundary, work-to-change chain, or completion architecture. |
| [IEEE 1849-2023 XES](https://standards.ieee.org/ieee/1849/10907/). **Standard reference for the event-evidence interchange question.** | Sections 4.4 and 4.8 and the plan-or-log anti-pattern let logs and event streams support reconstruction while A.15.1 work, A.3.4 transformations, work-to-change facts, identity, and completion remain independently governed. | **Adopt for evidence interchange; reject as ontology.** A logged event, timestamp, trace order, or extension attribute establishes neither a performed occurrence nor a causal, production, identity, or completion link by form. |
| Borgo and Righetti, ["Towards Applied Constructional Ontology"](https://doi.org/10.3233/FAIA250480), 2025. **Ontology-design analogy about givens, constructors, dependence, mereology, and identity choices.** | The Rationale and the construction-label and composition anti-patterns retain only the caution that a chosen ontology construction or label does not settle a product-construction fact. The paper supplies no production-work, project-world inception, or production-completion practice answer. | **Retain as a limited design analogy, not SoTA-bearing product-construction evidence.** Lexical proximity between constructional ontology and constructing products supplies no support for sections 4.3-4.6 or case 5.5. |
| The historical [W3C PROV-DM Recommendation](https://www.w3.org/TR/prov-dm/), 2013. **Historical lineage for provenance generation and availability.** | Sections 4.1, 4.5, and 4.6 separate production-work participation, entity-identity inception, production completion, and later availability so each can have its own work, rule, boundary, and evidence. | **Reject wholesale; retain as lineage.** PROV remains useful for provenance interchange, but its generation bundle is not imported as FPF's universal production ontology. |

For each claim, check what the applicable practice source can settle. In the uses above, Scrum supplies an Increment criterion, NASA guidance distinguishes realization from transition and the IMO scheme governs ship identification numbers. To establish when the work ended, find the rule that closed that work (§4.6).

### A.15.PROD:12 - Relations

- **Builds on:** `A.13` for the performer; `A.15.1` for Work identity, Work parts, concurrency, continuity, and independent Work admission; `F.6` only for a production claim that consumes assignment-bound attribution through the same obtaining A.13 assignment; `A.3.1` for the production Method, intended effect, and applicability; `A.3.4` for actual transformations and the transformation-composition stop; `C.2.1` for local claim and predicate-definition epistemes; and `A.6.RCD` for disposition, derivation, blocker, and subject-specific continuation.
- **Coordinates with:** `A.1` and the subject-specific identity owner; `A.6.1` for an actual application and result binding without treating either as inception; `C.2.P` for source expressions; `A.15.2` for plans distinct from Work; `A.15.6` for project and process wording recovery; `A.10` for an evidence-use or bounded-reliance claim; `B.3` for assurance; `E.24.PUB` for availability through a publication occurrence, form, and carrier; and `G.11` when a pinned definition, substrate edition, or applicability settlement changes.
- **Coordinates with:** the characteristic-state, evaluation, completion-criterion, delivery, acceptance, release, availability, and refresh predicates or patterns selected by the current case.
- **Informs:** production attribution, manufacturing and construction histories, biological and informational entity inception, rework analysis, product-lifecycle records, completion audits, and P2W or P2S continuation when the receiving action or decision asks one of the three recovered questions.

### A.15.PROD:13 - Lowering, Repair, and Refresh Conditions

For a production-work claim recheck the Work, Method enactment, applicability, intended effect, affected referent, Work-to-change links and applicable criterion in §4.3. Loss of the part relation defeats the proper-part claim. The whole can still qualify.

If attribution loses a Work contribution or a necessary link to first satisfaction, withdraw only what depended on it. For timing, recheck the after-side entity, identity rule, applicability and first-satisfaction history. Retain a supported date or bound even when attribution fails (§5.9). If the lost evidence also excluded earlier satisfaction, reconsider the date too.

Retain state satisfaction while the subject, applicable criterion, boundary facts and predicate still support it. If the Work or its closure rule is missing, withdraw the Work-completion claim.

An ordinary positive claim needs no materialized substrate document. A negative claim needs the selected substrate's applicable negation law. A pin-triggering or earliest-boundary use needs only the constructor, witness, polarity, ordering, or time semantics it consumes; missing required semantics yields the missing-substrate blocker. A representation, record or publication may carry the required declared semantics or evidence. Its form or presence alone supplies no missing operator or rule.

A maintainer **MUST** repair only the affected local claim when later information changes work identity or parthood, a direct work-to-change fact, the identity-specification episteme or its applicability basis, the completion-criterion episteme or applicability relation, a boundary state, a relied-on base-predicate edition, or the selected substrate edition or constructor semantics.

An earlier inception or completion claim remains indexed by the specification or criterion episteme and applicability basis used at its boundary.

An obtaining C.2.1 `EpistemeEditionRelation` can trigger lineage-aware refresh of current dependent uses but does not rewrite that claim; a specification whose continuity is negative or unresolved needs an independent applicability judgement.

A later transformation, delivery, acceptance, release, publication, or availability claim does not by itself repair or invalidate an earlier production claim.

A relying practitioner **MUST** refresh an earlier claim after a change to its identity-specification episteme or applicability basis, completion-criterion episteme or applicability relation, any relied-on C.2.1 `EpistemeEditionRelation`, relied-on base-predicate edition, selected substrate edition, constructor semantics, witness or hidden-participant policy, polarity law, temporal policy, work-continuity policy, evidence basis, reference scheme, claim scope, or receiving use.

Follow an obtaining edition relation only to discover the continuing later episteme, then re-evaluate that episteme's applicability for the current use.

A separately identified replacement with unestablished continuity carries no warranted lineage or inherited applicability; keep continuity unresolved until its rule decides it.

Refresh claim currentness and reliance separately from the historically indexed occurrence, specification or criterion episteme, applicability, and boundary facts.

A maintainer **MUST** reopen source binding only for the branch whose practice answer changed: a changed Scrum Definition-of-Done rule reopens the software-Increment branch; a changed NASA realization, verification, validation, or transition rule reopens the affected systems-engineering completion use; and a changed IMO identification rule reopens regulated ship designation and continuity, not a generic entity-inception claim.

A new source that answers cross-domain whole/proper-part production-work attribution reopens section 4.3 and the FPF synthesis hypothesis.

A changed comparator reopens only the information, evidence, analogy, or lineage boundary it supports unless a direct subject rule also changes.

### A.15.PROD:End
