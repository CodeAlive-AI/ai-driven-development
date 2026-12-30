## C.32.HCS - Architecture-Bearing Family Characteristic Starter Packs

> **Type:** Architectural characterization subpattern under C.32
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.32.HCS:1 - Problem frame

Use this pattern when a catalogue offers many possible qualities and you need to choose the first questions to ask about a particular architecture. Begin with what is being organized and for whose use. Changing the structure of a review method, changing the people available for reviews and investigating one completed review can each call for different characteristics.

Primary working reader: an architect or architecture-responsible practitioner choosing a small first set of architecture-characteristic heads for an admitted holon family or another recovered architecture-bearing family, after naming the described holon or source-bearing episteme or publication context and any recovery patterns used.

Typical entry phrases:

```text
"The source catalogue has hundreds of quality names; which few heads should we inspect first?"
"The source calls this a review practice or method; what described holon, method-side structure, work family, and system-role side are under pressure?"
"A system-role assignment, organization, built asset, or evidence workflow has reliability-like pressure, but the bearer and scale are unclear."
```

**First-minute use slice.** A review lead must choose qualities for a reusable review method. Recovering the source word "practice" through A.3.1 identifies the Method itself as the described non-agentive holon. The lead inspects how its parts connect evidence, judgement and repair, then asks which of repeatability, transferability, evidence reuse and exception growth matters for the receiving work. A particular completed review is a separate A.15.1 Work occurrence; its actual coverage, elapsed time and rework require their own observations. The organization that performs reviews is another possible System, with different coordination and staffing questions. Teachability is a likely C.25 Q-Bundle. HCS returns these distinct starter questions to `C.32.ACS`; it does not replace the Method with the performing organization.

The primary `EntityOfConcern` is one architecture-bearing family starter pack for beginning to turn broad architecture-characteristic names into project criteria rows. A starter head is only a possible characteristic head before project bearer, scale, use class, proxy risk, and protected counter-characteristics are bound. Carry admitted starter heads to ACS. Keep Q-Bundles, measurements, eval programs, candidate palettes, comparison rules, G.5 result declarations, actual publications, and architecture decisions as separate objects handled by their applicable patterns.

For a first choice, take one job and trace what in the arrangement lets the user do it. Look for characteristics of those parts or connections in the starter pack for that family, or propose a missing one (§4.1). Take each plausible characteristic and its first project question to `C.32.ACS` to establish what it describes, on what scale and for what use.

The first useful result is a small set of plausible characteristic heads and the questions needed to bind them to the project. An ordinary account can suffice. Use the following optional `ArchitectureBearingFamilyCharacteristicStarterPack@FPF` record when a reusable family guide helps. Its suggestions remain candidate heads; project criteria and stronger uses need their own grounds:

```text
ArchitectureBearingFamilyCharacteristicStarterPack@FPF:
  architectureBearingFamilyRef:
  describedHolonRef?:
  presentationCarrierRef?:
  starterPackUse:
  recoveryPatternRefs?:
  typicalSelectedStructureRefs:
  starterCharacteristicHeads:
    - architectureCharacteristicHead:
      usualBearerOrSelectedStructureRefs:
      likelyQBundleBoundary?:
      firstProjectQuestion:
      usualNextQuestionPatternRef:
  nonUniversalCaution?: include only when a plausible generalization would change use
  criteriaRowPatternRef: C.32.ACS
```

Use `describedHolonRef` when the starter heads concern a particular holon. Use `presentationCarrierRef` only when the carrier itself changes how the starter pack is presented or used; do not fill it as a substitute for the described holon.

A copied quality catalogue can hide what bears the characteristic, especially when software-module names are applied to a Method, organization, built asset or evidence workflow. Recover that object before narrowing the heads.

The practitioner gains a small starting set for C.32.ACS to bind to project use. The later choice of optimization indicators and guardrails depends on that use; mandatory constraints remain binding.

The result is a short starter set with first project questions. Likely bearers and scales remain proposals until their project binding is established.

Reuse criteria already covering the question. Return here if another concern calls for a characteristic the current set lacks. Use the subject method for composite-quality modeling, measurement, eval design, candidate synthesis, comparison, selected-set result declaration, actual publication, local choice, or project architecture decision.

Common exits by claim kind:

- `C.32.ACS` for project criteria rows.
- `C.25` for Q-Bundles and composite quality families.
- `C.16` for measurement and `C.32.ACE` for eval programs or eval results.
- `E.13` when a source-looking cue, score, benchmark, or dashboard starts replacing the architecture concern.
- `C.32` for candidate synthesis when the relevant characteristic pressure is recoverable; use existing criteria or develop missing ones through ACS.
- `A.19.CPM` for explicit comparison and `A.19.SelectorMechanism` for set-returning selection.
- `G.5` for selected-set result declaration, `C.11` for local choice, and `C.32.PAD` for a project decision. For publication, use `E.24.PUB` for the publication occurrence and audience availability, and `E.17` when a source-backed face and source return are needed.

### C.32.HCS:2 - Problem

Characteristic heads such as reliability, substitutability, change reach, evidence reuse, control separation or coordination load recur across admitted holons and across method, system-role-assignment, work, evidence, or cultural-evolution structures. The same head may require a different bearer, scale, use, or pattern definition or test. Recurrence alone neither establishes that a source-labelled method-like object satisfies `U.Method`, nor turns a local system-role kind into a holon, nor admits practice or culture as holon kinds.

A function depends on what performs it, while a functional demand may also depend on the holon that needs that performance. A saw-as-system can cut; a system may satisfy a local system-role-kind criterion; an obtaining system-role assignment may place that system in work-facing use; and a responsibility relation may hold independently. A method description can guide work, an enacted work family can be repeatable, and an organization-as-system can coordinate. A culture or practice label must first be resolved into systems, disciplines, method and work families, local system-role kinds and assignments, canon or memory epistemes, recognition and selection regimes, or mediation systems. A project therefore needs starter packs that suggest common heads while requiring the practitioner to re-identify the bearer, any separate demand holder, and the scale before optimization.

### C.32.HCS:3 - Forces

| Force | Tension |
|---|---|
| Broad catalogues | Standards, textbooks, and local sources offer many possible quality names. |
| Project attention | A project needs a small first set of draft criteria rows, not a catalogue. |
| Bearer recovery | The same head can recur across admitted holon families and adjacent structures, but the family, bearer, scale, and any needed source-label recovery can change. |
| Software-source overfit | Mature software sources are useful but overfit to code modules, services, and operations if copied. |
| Q-Bundle boundary | Many `-ility` heads are composite quality families, not one architecture characteristic. |

### C.32.HCS:4 - Solution

Identify the entity whose organization might affect the result. If there is a starter pack for that kind of entity, use it to find candidate characteristics. To develop one, start from the work as in §4.1. For each one, ask how a change in that characteristic could alter what the recipient obtains. Carry the questions with a plausible connection into `C.32.ACS` to specify the project criteria.

#### C.32.HCS:4.1 - Starter pack construction

Build or use a starter pack in this order:

1. Name the admitted holon family or recovered architecture-bearing family. If the source label is method, role, practice, culture, tradition, style, or evidence practice, recover the bearer before choosing heads. A Method admitted by A.3.1 is itself a non-agentive holon; its description, a Work occurrence under A.15.1, and the performing System remain separate. When the label is only a description-side family, name the source-bearing episteme or publication context. Record only the recovery patterns used.
2. For a single project, follow a task the recipient needs to perform. Who or what supplies each required contribution (C.30 §4.5)? Try varying a connection or a shared limit. What property of the arrangement could explain a resulting difference in the work? Propose it as a characteristic. To recommend a question across a family, show how the same dependence could affect the work across the intended projects, identify an applicable rule that calls for the assessment throughout, or give evidence of its usefulness across that range. A locally useful characteristic can remain a candidate for wider use.
3. For each head, name the likely bearer or selected structure.
4. Record likely C.25 Q-Bundle boundaries when a head is usually composite.
5. Turn the possible effect in step 2 into a question for this project. Ask what the arrangement has to permit or how much of a burden it would impose, and under which conditions. If the evidence allows different answers, try two. Take the characteristic to `C.32.ACS` if the difference could affect a design, a required assessment or its grounds. Include characteristics the project must document even if the answer is already known.
6. Hand the resulting starter heads to `C.32.ACS`; do not optimize or measure inside HCS.

Choose with four distinct considerations: the common characterization method, the bearer kind, the domain or practice, and the concrete use and interests. These considerations intersect. A software-development Method and an instructional Method share a bearer kind but serve different work; a biological system and Work performed in the same project share a domain but have different bearers. Neither domain membership nor a shared quality name supplies the missing structure, value meaning or observation.

#### C.32.HCS:4.2 - Built-in starter packs

| Architecture-bearing family or recovered source label | Structures and related values to inspect | Starter heads to inspect first | Likely C.25 boundary |
|---|---|---|---|
| Engineered system, product family, or built asset | module, component, placement, deployment, maintenance access, control, information, evidence, manufacture, operation | reliability, availability, maintainability, safety, latency, locality, access, substitutability, evidence reuse, source-return cost, scale amenability | availability, safety, maintainability, resilience, security |
| Method admitted by A.3.1, including a source "practice" when recovery establishes that bearer | Method parts and their input/result, ordering, guard, feedback, refinement and substitution relations; C.30.ASV:4.5a distinguishes these from description, performer and Work structures | repeatability under stated conditions, transferability, exception growth, evidence reuse, change reach and enactment burden; first ask which relation changes the attainable work result | teachability, review quality, reliability of enactment |
| Work occurrence admitted by A.15.1, or a family of such occurrences | constituent performances, their obtaining connections, time and resource conditions, required contributions and observed results; keep a WorkPlan and the reusable Method separate | completion of needed contributions, coordination delay, recovery or rework, resource burden and result adequacy; first ask what happened in the occurrence and which structural difference could matter for a later one | delivery reliability, cost of useful completion, robustness of coordinated performance |
| Role-word, team, organization, or changing-holon case after the applicable recovery | Use `E.10.ROLE` only for unresolved claim-bearing *role* wording; A.2/C.3 and A.2.7 only for a local system-role kind, a separate System-classification judgment, or a relation among kinds; A.2.1 only for an assignment species or occurrence; A.14 only when a changing-holon question is current. Otherwise use the relation, architecture, organization, representation, function, responsibility, availability, staffing, Work-coverage, or ordinary non-use route recovered. | Carry the head recovered for that question into ACS, marking any provisional interpretation as such: for example coordination load, independent change, testability, deployability, control separation, decision latency, evidence custody, kind substitutability, assignment continuity, holder replacement, staffing, Work coverage, availability, or responsibility. Infer no branch from another. | team performance, organizational effectiveness, reliability of service delivery |
| Discipline or cultural-evolution case after C.20/C.36 recovery | discipline holon, collective systems, method and work families, local system-role kinds and assignments, canon or memory epistemes, publication structures, review records, evidence relations, succession of systems in assignments, recognition and selection regimes | norm transfer, correction latency, coherence of enacted methods and work, evidence reuse, learning reach, variant containment, source-return cost, continuity of needed contributions | cultural quality, discipline health, trustworthiness |
| AI-agent setup, model-supported workflow, or information system | model boundary, tool boundary, retrieval service, supervisor relation, evidence refresh relation, deployment placement, action interface | function-bearer fit, observability, evidence refresh, policy controllability, latency, resource load, interface grammar burden, rollback, benchmark transfer risk | safety, trustworthiness, robustness, usefulness |
| Evidence-bearing assurance or certification work arrangement after A.10/A.15 recovery | evidence packages, claim scopes, audit trails, inspection work, certification mechanisms, evidence-provenance entries, source-currentness relation records, method descriptions, system-role assignments, responsibility relations | evidence reuse, traceability, source-return cost, inspection latency, certification burden, scope stability, mechanism visibility, change reach | assurance-case quality, certification-work quality, compliance-work quality |

In HCS, `source-return cost` is a starter head for a holon family when recovering the source could impose decision-relevant effort, delay or exposure, once or repeatedly. The return is from a derivative, coarsened, extracted, rendered, or reused publication or evidence carrier back to the named source expression, selected source `U.Episteme`, `EpistemePublicationRelation` occurrence when availability matters, source-bearing relation, evidence-provenance entry, evidence relation, transform record, or defining ClaimGraph needed for stronger reliance. It is not a generic source-quality name. Can the recipient reach the source in time? If access fails or remains uncertain, raise recoverability itself in `C.32.ACS`. A request to interpret a catalogue term can stop with its source meaning.

A commissioning team may need a single archived reading before releasing an installation. If recovering it would stop work for two days, its cost already matters. Frequency matters when the project decision depends on cumulative burden.

#### C.32.HCS:4.3 - Rebinding rule

When a starter head is reused at another bearer kind, composition scale, domain, or concrete use, rebind it. Identify the target bearer, relevant relations and receiving result. State what is known about the conditions, quality meaning and attainable observation; carry unanswered binding questions to ACS. If the source gives a way to judge the property, try it on the new subject. With just a name, use §4.1 to find a question about the new work. Trace what you would have to observe and what you could infer. Reuse the steps their grounds still support and propose replacements where those grounds fail. The reusable item is a candidate head, not an already valid project row.

Example: `availability` for an engineered service may use time-window and service-scope measures. A method-side case may ask whether a particular System can access a Method description and evidence relation in the working situation. A kind case may ask whether A.2.7 admits substitution; an assignment case may ask whether holder replacement or assignment continuity obtains; a responsibility case needs its own relation. These are different bearers, predicates, and scales.

Refresh the starter pack when a change in the family, source, bearer or use changes which heads help a project establish its criteria. One project can expose a missing head or refute a claim that every eligible project needs a particular one. Several projects in one domain can justify narrowing the guidance for that domain. To move a question from the usual starting set to guidance for specialist projects, establish where asking it first helps and where it can wait. Keep the question available wherever it still matters. A claim that no eligible project needs the characteristic requires grounds covering the whole family. Retain project-specific criteria in C.32.ACS, measurements in C.16 and evaluation programs in C.32.ACE.

#### C.32.HCS:4.4 - ACS Criteria-Row Use

HCS stops with starter heads and first project questions. The next `C.32.ACS` use governs:

- whether C.32.ACS admits the head as a draft project criteria row;
- whether it is one characteristic or a C.25 Q-Bundle;
- whether the project uses it as an optimization indicator, monitored guardrail, or context-only row;
- which scale, reading, and pattern for the next question apply.

Before ACS criteria-row use, ask whether improving a visible catalogue, benchmark or dashboard value could hide a loss in the architecture concern. Retain a plausible action-changing risk; do not invent one to qualify the head. Carry a head when the architecture-bearing family, likely bearer, concern and first project question are recoverable. A likely scale or composite-quality boundary can remain an explicit question for ACS or C.25. Preserve the source item and relevant source-to-use connection for a borrowed head, or the inspection basis for a directly recovered one. Name formal source identity or publication availability when the receiving use depends on it. If no architecture concern can be recovered, keep the term as source vocabulary or remove it from the starter set.

**Stop condition.** Stop C.32.HCS when the family, plausible starter heads, likely bearers or selected structures, and first ACS questions are recoverable. Carry a suspected composite boundary or unresolved scale as a question for C.25 or ACS, and retain a caution only when it changes use. The next project criteria-row work belongs to `C.32.ACS`.

**Lowering condition.** Keep a term as source vocabulary, or remove it from this starter set, when its architecture-bearing family, likely bearer, concern or first project question cannot be recovered. Repeated rejection during ACS binding can justify narrowing or revising the family guidance; inspect why the head failed before excluding another use. An unresolved scale or composite boundary is a question to resolve before stronger reliance, not evidence that the head is irrelevant. Use C.25 for composite quality and ACS for project binding; measurement, evaluation, comparison and decisions retain their own conditions.

### C.32.HCS:5 - Worked slices

**Engineered-system family.** Reliability, maintainability, substitutability, evidence reuse, locality and source-return cost are possible starting questions for a field device. When a particular operator requires continuity during replacement and prefers less service work, C.32.ACS develops those two criteria and their distinct roles. Other projects can impose different requirements.

**Method and Work.** A reusable review Method connects source recovery, comparison, judgement and correction. Evidence reuse and change reach are plausible starter heads because changing how a dependent claim is found can alter both missed defects and repeated reading. A completed review has a separate Work question: were the required comparisons performed, and what delay or rework occurred? Improving the next Method version cannot retroactively change that Work. If the issue is reviewer staffing, select the performing organization and its contributions instead. Local system-role-kind substitution uses A.2.7; assignment continuity and Work coverage retain their own bearers.

**Same bearer, different domain.** An instructional Method also has parts, order and feedback, but its receiving result concerns what a learner can do under specified support. Removing corrective feedback may simplify the description while weakening the Method. Carry the learner result and help conditions into ACS; do not reuse software throughput or readability as if either measured learning. With the task, preparation and permitted help fixed, time to the first correct unprompted performance can answer a question about that time. A broader judgement of teachability can also depend on the instructor’s effort and on what the learner can still do later. Use C.25 to keep those contributions distinct.

For example, a correct architecture diagram may reproduce the solution included in an exercise. To assess the learner’s design work, recover the decisions the task left open, the help available, what the learner actually designed and the grounds they supplied. A learner who set and justified a timeout can receive credit for that choice. Credit for the complete design also requires the structural decisions the assignment placed with its designer. Earlier project work can already provide that evidence. If the purpose is to apply an approved design, supplying it is appropriate.

**AI-agent workflow.** Suppose a service retrieves the rule an archivist needs before a decision deadline. Serving an obsolete rule promptly and serving the applicable rule too late can each defeat that use. The update path and retrieval time therefore suggest separate characteristics to examine. If maintainers must restore a previously working retrieval policy, ask which configurations permit that recovery. A benchmark result can support a project comparison once its subject, scale and conditions fit that use.

**Starter-pack proxy near-miss.** A review team copies availability, throughput, and testability from a software quality catalogue because the list looks mature. The copied heads make the starter pack look complete, but they hide exception growth, evidence reuse, kind substitution, assignment continuity, and Work coverage, which have different bearers and predicates. C.32.HCS keeps the catalogue terms as source wording; A.3.1 and A.15 separate the Method, descriptions, assignments, and Work, while A.2.7 supplies kind-relation structure and substitution only for kinds. HCS carries only the recovered questions to `C.32.ACS`.

### C.32.HCS:6 - Receiving-Claim Boundary

Use C.32.HCS only to build architecture-bearing family starter packs. For work beyond starter-pack construction, use the exits in §1. C.32.HCS neither establishes a source-labelled object as `U.Method`, nor turns a local system-role kind into a holon, nor admits practice, culture, tradition, or style as holon kinds.

### C.32.HCS:7 - Conformance checklist

| Check | Required result |
|---|---|
| `CC-HCS-1` | The architecture-bearing family is named; when it is not itself an admitted holon family, the described holon or the source-bearing episteme or publication context for a description-side family is named, together with any recovery-pattern refs used. |
| `CC-HCS-2` | Starter heads are paired with likely bearers or selected structures and the first project question for each. |
| `CC-HCS-3` | Q-Bundle boundaries are marked when the head is composite. |
| `CC-HCS-4` | Cross-family reuse identifies the target bearer and the source meaning that survives. An unresolved scale remains a project question; a stronger claim of applicability needs its conditions established. |
| `CC-HCS-5` | Before relying on a starter head for optimization, measurement, comparison or selection, establish its project meaning and required binding through ACS or reuse an adequate existing binding. An unresolved head can remain a question, but cannot support that stronger use. |
| `CC-HCS-6` | A catalogue, benchmark or dashboard cue supports a starter head only when its architecture concern and likely bearer are recoverable. Plausible proxy loss is retained; absence of a manufactured counterexample does not reject the head. |

### C.32.HCS:8 - Common failures and repairs

| Failure | Symptom | Repair |
|---|---|---|
| `CatalogueAsStarterPack` | Hundreds of terms are copied into the project. | Identify what is being organized and for whom (§4.1). Carry the characteristics needed for the design or the requested assessment, with their first project questions, to C.32.ACS (§4.1, step 5). |
| `SoftwarePackOverfit` | Code-module terms are used for a method, role, practice, culture, or tradition without resolving the source label and rebinding bearer and scale. | Recover the described holon or the source-bearing episteme or publication context for a description-side family; name any recovery pattern used, then recover the likely bearer and first project question. Carry an unresolved scale to ACS. Retain only source wording where no such use is identified. |
| `FunctionalHeadAsArchitectureHead` | A domain function is used as the starter architecture characteristic. | Keep the user’s task fixed. Try supplying the same function after a change of part, load or staffing. Trace any difference back to the arrangement and propose a characteristic that would expose it (§4.1). |
| `QBundleHeadAsScalar` | Maintainability, trustworthiness, or teachability is treated as one scalar without a composition rule. | If one specified measure answers the question, state its meaning and conditions. For a wider quality, use C.25 to recover its components and the grounds for any combination. Pass an unresolved boundary to ACS. |
| `CatalogueCueAsStarterHead` | Catalogue maturity, benchmark performance, or dashboard cleanliness is used to admit a starter head without a recoverable architecture concern, likely bearer or first ACS question. | Recover the architecture concern and likely bearer. Carry a plausible head with its first ACS question, including an unresolved scale or composite boundary; keep decorative vocabulary as source wording. |

### C.32.HCS:9 - Consequences

| Consequence | Benefit | Cost |
|---|---|---|
| Criteria-row narrowing starts from architecture-bearing family. | The practitioner is not forced to read a giant catalogue first. | Starter packs must be maintained as FPF architecture practice grows. |
| Cross-family generalization is disciplined. | Software sources can inform starter packs without importing software ontology or admitting source labels as holon kinds. | A changed family, bearer, domain or use requires rebinding; unchanged adequate bindings can be reused. Record a recovery pattern only when source wording needed recovery. |
| ACS remains project-specific. | HCS does not overload project criteria construction. | Optimization requires an adequate project binding, whether newly constructed through ACS or reused. |

### C.32.HCS:10 - Rationale

The 300-to-3 problem needs a middle step. A project cannot optimize from a catalogue, but it also should not invent criteria from scratch. Architecture-bearing starter packs give a small, recognizable entry.

### C.32.HCS:11 - SoTA-Echoing

These sources inform the starter-pack fields, ACS criteria-use conditions, and blocked overreads described below.

| Source to inspect | Why this source is load-bearing here | Transfer into HCS | Blocked overread |
|---|---|---|---|
| ISO/IEC 25010:2023 (`https://www.iso.org/standard/78176.html`) and SQuaRE quality-model practice | Standard source for ICT product quality vocabulary; useful as a stable catalogue reference, not as FPF ontology. | Use quality-model terms as source catalogue wording that must be rebound to the admitted holon family or recovered architecture-bearing family. | An ICT product quality-model characteristic is not automatically a project criterion, holon ontology, scale row, eval program, or admission of a source label as a holon kind. |
| Richards and Ford, `Fundamentals of Software Architecture`, 2nd ed. (`https://www.oreilly.com/library/view/fundamentals-of-software/9781098175504/`) | Practitioner source for architectural characteristics, trade-offs, scope, and limiting the working set before measurement or governance. | Keep the recurring-head idea, identify its target family and bearer, and resolve its project meaning and scale before stronger reliance. | Software architecture characteristic groupings cannot be copied into methods, roles, cultures, practices, built assets, or evidence workflows named by source wording without recovery and rebinding. |
| Ford, Parsons, Kua, and Sadalage, `Building Evolutionary Architectures`, 2nd ed. (`https://www.oreilly.com/library/view/building-evolutionary-architectures/9781492097532/`); Ciceri et al., `Software Architecture Metrics` (`https://www.oreilly.com/library/view/software-architecture-metrics/9781098112226/`) | Practitioner treatment of guided change, architecture characteristics, and metric or eval work after quality goals are named. | Put HCS before metrics and eval programs: it supplies starter heads, then ACS chooses project rows and ACE defines eval programs when needed. | A metric, dashboard, imported fitness-function name, or imported eval-program name is not a starter pack, project criterion, architecture-characteristic eval program, or architecture decision. |
| Current FPF `C.25`, `C.30`, `C.32.ACS`, `C.32.ACE`, and `C.16` | Local rules for Q-Bundles, grounded architecture, project criteria rows, eval programs, and measurement. | Use HCS only for starter packs; use the named pattern for each stronger claim. | A starter head is not a Q-Bundle, selected structure, measurement method, eval result, comparison rule, declared selected-set result, published selected set, local choice, or project architecture decision. |

The bearer/domain distinction in §4.1 also uses C.30.ASV:4.5a and the developed instructional-design example in van Merriënboer, [*4C/ID: An Overview of Main Design Principles*](https://www.4cid.org/wp-content/uploads/2021/04/vanmerrienboer-4cid-overview-of-main-design-principles-2021.pdf) (2019; author-hosted copy uploaded in 2021), its explanation of whole tasks, support and feedback. This is retained design lineage: it shows why a Method’s parts and their relations can matter to a learner result. HCS adopts that question, not a claim of instructional effectiveness for an untested population. Reopen the transfer when the target Method needs a relation or outcome the recovered structure does not represent.

**Source-currentness boundary.** Use ISO/IEC 25010:2023 as ICT product-quality vocabulary, not as holon-family ontology. Use the O'Reilly architecture-characteristic and evolutionary-architecture sources for recurring starter heads and for later metric or eval work after the heads are named. Use an FPF row only for the claim it defines, constrains, or tests. Reopen HCS when a named source edition changes starter-head guidance, when the pattern for a next question changes how it handles that source family, when an applicable project requires a missing head or shows that a head has a different range of use, or when source-label recovery changes the recovered family or bearer.

### C.32.HCS:12 - Relations

- **Receiving use:** `C.32.ACS` project criteria-set construction, including scale rows and use classes when the project later needs them; `C.32.P2S` when starter heads are needed before the architecturing flow can bind project criteria, candidate synthesis, eval, and refresh.
- **Uses:** `C.25` when a starter head is composite; `C.30` and `C.30.ASV` when the selected structures are not yet recoverable.
- **Boundary:** HCS is not a catalogue, measurement pattern, Q-Bundle pattern, optimization method, or architecture decision pattern.

### C.32.HCS:End
