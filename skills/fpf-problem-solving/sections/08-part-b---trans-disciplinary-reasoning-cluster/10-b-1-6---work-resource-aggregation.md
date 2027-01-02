## B.1.6 - Work-Resource Aggregation

> **Type:** B-family aggregation pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Use this when.** You need to design or apply an account combining measured or estimated resource use, such as effort, time, energy, material, information or cost, across identified accounting subjects. To find what you can still promise, include demands on the same stock or capacity across the relevant accounting subjects. These may include dated Work occurrences, A.15.1 temporal or operational Work parts, event-bounded episodes, non-Work carrier phases with an established identity and `PhaseOf` relation, or boundary partitions with the relations needed for their resource account.

**Not this pattern when.** Use `A.3.1` to identify a Method, `A.3.2` for a MethodDescription or reliance on its claims, `A.15.2` for a WorkPlan. Use `A.15.1` for occurrence, temporal and operational Work parts, episodes, retries and resumptions, `A.15.5` for entry readiness including resources and full kit. For time relations alone use `B.1.4`, for transformations `A.3.4`, for whole identity `B.2` and for unclear emergence wording `B.2.P`.

**What goes wrong if missed.** A convenient resource total is taken from a method description, plan, dashboard or phase label without warranted input values, identified accounting subjects and a combination rule that handles any overlap.

**What this buys.** Design the account or justify a total, vector, interval or bound. Establish which uses to count once and when an upper bound suffices. To find what remains available for a new commitment, follow earlier reservations through use and release, and check which demands can coincide (§§2 and 5).

### B.1.6:1 - Problem Frame

One test can serve both selection and acceptance. Two trials may use one preparation. The resource question determines whether to count a contribution once, allocate it among users or find how much of it would be needed again. A Method, description, plan, phase label or dashboard alone establishes neither measured use nor the relations among the Works.

### B.1.6:1.0 - Problem

A convenient total becomes an unsupported resource claim when its input values, included subjects, accounting scope, time basis or combination rule are missing. Claims about performed Work also need evidence for those occurrences and their resource use; accounts that depend on holon delimitation, boundary crossing or stock relations need those relations established.

### B.1.6:1.1 - Forces

| Force | Tension |
| --- | --- |
| Measured work vs. planned work | Expected yield, duration, or resource use helps planning, but cannot prove performed-work resource use. |
| Typed resources vs. convenient totals | Energy, mass, time, cost, data volume and attention need compatible accounting bases and any conversion required for the proposed comparison. |
| Boundary accounting vs. local convenience | Resource values need an accounting scope and time basis, together with any holon-delimitation, boundary-crossing or stock relations on which that account depends. |
| Additivity vs. shared contributions | Add disjoint contributions where the quantity and accounting rule are additive. Handle overlap separately, since repeated inclusion of the same use, stock portion or contribution requires a justified allocation or deduplication rule. |
| Efficiency vs. whole reidentification | Apparent free gain may be measurement, changed accounting basis, substitution, or a new whole; B.1.6 cannot decide that by resource wording alone. |

### B.1.6:2 - Solution — separate measurement from aggregation

First identify whose resource, which use or availability, and what period the question concerns. A reading for the entire agreed boundary or a warranted bound can answer directly. If the answer depends on combining contributions, use the following form.

> Under rule `P`, the resource values attributed to the included subjects `S` within accounting boundary `B` and time window `T` yield typed result `R`, with the stated qualifications. The result statement identifies those inputs and grounds.

When the boundary and units are yours to choose, work back from the question. Which expenditure, stock, peak demand or right to draw matters to the requested account or action? Follow that quantity through the relevant Work, participants and transfers. Select a smaller unit only where its attribution, timing or interaction with another use can change the answer. Try shifting the same total between two users or two periods. If a limit can be met in one arrangement and missed in the other, retain that distinction and any restriction on which demands can occur together. An existing rule for the whole class of jobs can establish coverage without a separate entry for each job.

**What can we still promise?** Begin when a proposal could first affect someone’s plans (C.43 §4.1.1). For each affected use, find who can draw on the resource, how much and when. Follow the proposed and existing uses together. For which periods would they compete? Bring the predicted shortage, the commitments that cause it and the assumptions about sharing back to whoever can still revise the proposal in time. Check which commitments they have the authority and means to change. If a request itself commits capacity, carry that change into the next comparison even if the proposal is later withdrawn.

For a commission to design an accounting rule, specify the inputs and how they determine the required output across the admitted jobs. Give a computed result when the commission includes applying the rule. An ordinary sentence or table may suffice for either result. Stop when it answers the receiving resource question with the required basis. If an input or relation is unknown, carry the admissible possibilities through the rule. Give a supported answer, including a threshold decision from a sufficient bound, and identify any separately requested quantity or attribution still open.

For each input, retain its subject, resource Characteristic, Scale, applicable Unit, attribution basis and uncertainty relevant to the use. A claimed performed measurement retains its C.16 Work and result; an estimated or derived value retains the source values, model and conditions that warrant it. A ledger row supplies no missing basis merely by displaying the value.

For a structured account, the following outline is optional. Ordinary prose or a table can carry the same information. Use fields marked `?` where the claim or use calls for them (§5.1).

```text
WorkResourceAggregation@Context:
  aggregationConcernRef
  claimScopeRef?: U.ClaimScope
  accountingBoundaryRefs
  timeWindowRefs
  includedSubjectRefs
  aggregatedWorkOccurrenceRefs?
  resourceUseRelationRefs?
  workPartOrOverlapRelationRefs?
  nonWorkCarrierPhaseRelationRefs?
  resourceCharacteristicRefs
  resourceValueBasisRefs
  measurementWorkRefs?
  measurementResultEpistemeRefs?
  aggregationMethodRef?
  aggregationOperationDeclarationRef?
  aggregationPolicyRef
  conversionOrNormalizationRefs?
  aggregationWorkRef?
  aggregationResultRef
  aggregationResultEpistemeRef?
  provenancePathRefs?
  admissibleUse
  stopOrReturnCondition
  nonAdmissibleOverread?
```

`stopOrReturnCondition` states when to stop or return to another pattern. Include `nonAdmissibleOverread?` only when it passes F.19's plausible-reader test. `groundedNonAdmissibleOverread?` is an alias for that same optional value.

Use §5.1 to recover the content needed for the claim, even in an existing ledger. Keep the resource value, claim content, episteme and expression distinct. Establish the Work, participation, measurement, overlap and identity claims on which the use depends under their own predicates.

#### B.1.6:2.1 - Subject Pattern Map

| Claim | Subject pattern |
| --- | --- |
| Resource Characteristic, Scale, applicable Unit and value-attribution basis | `C.16` for measurement and derived value attribution; for a claimed measurement Work, A.13 identifies its performer and A.15.1 independently admits the occurrence. Add F.6 when assignment-bound attribution is needed, and A.6.1 for bindings when used. |
| Dated aggregation Work and performer | A.13 identifies the performer, then A.15.1 independently admits the Work. Add F.6 only if the result must also identify the assignment under which the Work was performed. Method enactment and inputs remain separately governed, including A.6.1 bindings when used. |
| Work temporal part, episode, operational part, partition, overlap, retry, resumption, or later occurrence | `A.15.1` and the Work relation pattern; use `B.1.4` only to aggregate already recovered temporal relations |
| Proper temporal restriction of another enduring carrier | that carrier's identity pattern plus `A.14` `PhaseOf`; never a substitute for Work relations |
| Overlap, shared-stock, boundary, and deduplication facts | C.27.TA for interval overlap; the stock, resource-use, boundary, or accounting relation pattern for the other fact |
| Aggregation policy and typed aggregation result | `B.1.6` |
| Measurement-result and aggregation-result epistemes | `C.2.1`; A.15.PROD only when their inception through work matters |
| Source recovery, replayable reliance, provenance or publication | Recover the sources needed for the claim. Use `A.10` for a needed replayable source-to-use reliance account, `G.6` for a needed stable address of that chain, `E.17` for presenting an accepted account in one or more forms and `E.24.PUB` for publication and availability. |
| Edition currentness | `G.11` |
| Planned work or resource readiness | `A.15.2` or `A.15.5`, never a measured aggregation result |
| Transformation, whole reidentification, assurance, comparison, or decision | the applicable A.3.4, B.2, B.3, A.19, C.11, or other pattern for that claim |

### B.1.6:3 - Optional `Gamma_work` Notation

`Gamma_work` is optional notation for a recovered `WorkResourceAggregation@Context`.

```text
Gamma_work(workResourceAggregationRecord, resourceBasis, aggregationPolicy)
  -> aggregationResultRef [, aggregationResultEpistemeRef when required by the receiving claim or use]
```

`Gamma_work` summarizes the inputs, rule and result in §5.1. Its use supplies no evidence for them.

### B.1.6:4 - Ledger Discipline

Read a ledger from the requested total back to its components. Apply §5.1 to each contribution and to the combined account. Include polarity where it matters. Trace the entries back through any copies and allocations to the uses they report or predict. Which entries could cover the same use, in whole or in part? Test the possible overlaps together. If several accounts fit, check whether bounds on the total settle the question (§5).

Keep visible which values are measured, estimated or planned and which normalization, conversion or allocation has been applied. An estimate can result from an indirect measurement. A planned value alone gives no measurement or performed use. A meter reference or invoice establishes neither measurement Work nor a Work-part relation.

Use `PortionOf` only for a resource portion with its A.14 measure and additivity basis. Use `PhaseOf` only for a proper temporal restriction of one unchanged non-Work carrier after its identity rule and interval conditions hold. For Work, use A.15.1 `TemporalPartOf_work`, `EpisodeOf_work`, `OperationalPartOf_work`, or another admitted Work-part relation only between independently admitted Work participants after its predicate passes. Route interval overlap through C.27.TA. Use retry or resumption only through a locally declared species with the needed participant meanings, predicate, identity, cardinality, and applicability; otherwise keep separately identified occurrences. Belonging to a collection, common timestamps, shared identifiers, a phase label, or co-listing in the ledger establishes none of those relations.

### B.1.6:5 - Aggregation Rules

**Typed resource basis.** Aggregate only values whose resource Characteristic, Scale, applicable Unit, subject and accounting boundary are compatible under the operative rule. Joules, hours, kilograms, currency, bytes and attention do not become one scalar by co-location.

**Measurement before aggregation.** Use an accepted measurement result to the extent that its subject, scope and the accounting rule warrant its inclusion. Raw meter output, indication, stock, attributed value, aggregation input and later efficiency verdict remain distinct.

**What is shared?** For an additive total over two groups, subtract the value of their common contributions from the sum of the two totals. They entered the sum twice. With nonnegative contributions on the same basis, the union lies between the larger total and the sum. A ceiling at or above the sum holds even if the overlap is unknown. For shares, apply the assignment rule and reconcile the result to the amount distributed. If you must design that rule, first separate any use traceable to individual jobs. For the rest, check whether the agreement sets the shares. Where you can choose, trace how each job draws on the shared process. If use is proportional to a measurable quantity, multiply the shared amount by each job’s share of the total of that quantity, provided the total is positive. For a fixed shared cost, seek an agreed split or give the joint amount pending a choice. A total alone leaves that split open. Distinct uses of one person, tool or meter can each contribute.

**What remains available?** For an interchangeable stock, start with the opening quantity. Add usable receipts and deduct withdrawals and losses as they occur. How much of the stock on hand could you commit now? If the only restriction is a set of exclusive reservations, subtract the total still reserved from the usable quantity. A negative balance shows a shortfall. When a withdrawal fulfils a reservation, reduce both quantities by the amount used against it. Their difference stays the same. Charge any excess against the unreserved balance. For a promise, check all uses due together, including earlier commitments without reservations. Track what has to remain available over the whole period. Check whenever the balance or the protected amount can change, including losses between withdrawals. How much extra stock could you give away now? Suppose the later receipts, commitments, losses and required reserves are fixed, with finitely many changes and no other constraints. After allowing for each change in the prescribed order, how much stock would be free? Include the present balance. The smallest free amount over the period limits the extra withdrawal. If negative, it shows an existing shortfall. Otherwise you can withdraw that amount, since doing so lowers each balance by just that amount. Count a reservation and its fulfilment only once ([A.15.5 §4.2](../07-cluster-a-v---constitutional-principles-of-the-kernel/20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15542---readiness-criterion-and-full-kit-inputs)). Release unused stock only when the applicable terms allow it. A forecast of a receipt can support a conditional plan. To count on that receipt, establish what secures it by the time of use.

For capacity that becomes available again after use, compare simultaneous demands with usable capacity in each relevant interval. For fixed demands on freely divisible capacity with no other constraints, the comparison suffices. In each interval allocate each use its demand. The sum fits, and capacity is available again in the next interval. When the uses can move, a conflict in one schedule can disappear in another. If each request needs one eligible slot to itself, look for a group whose requests outnumber the distinct slots open to them (C.39.SA §4.2). Any such shortage survives rescheduling. If assignment must start before demand is known, check what the allocator can still guarantee with the information then available (C.43 §4.3).

**What would we pay for again?** For a decision now, start from what is still usable. Which preparation, execution, assessment, transition and recovery work remains under each option? Count a common setup once if it actually serves the selected trials together. Include any repeat a change of version, state or timing requires. To compare creating the alternatives from a common start, put back their respective preparation costs (C.31.ASAP §4.3, C.42 §§4.5 and 5.1).

For a repeat, establish which preparation remains usable and whether another job can share it (§6).

**Return to the choice.** For additive costs, include a shared setup once if the chosen tests still require it. Count unavoidable future commitments under both options, even with no tests. Equal charges cancel in the difference but still count against each option’s limit. Compare with the cost of recovering earlier observations and establishing what they still warrant (B.1.5.CM §4.1). When choosing a combination of methods, C.40 §4.11.2 counts each new trial once even when several changes call for it.

**Apply the agreed rule.** Give the resulting value and qualifications (§5.1). A claim about who performed the aggregation needs its own grounds.

**Uncertainty and provenance.** Propagate measurement, model and conversion uncertainty under the rule where it affects the result or use. Use jointly possible inputs. A bound covering even more combinations can establish compliance. Its excess alone cannot establish a violation. For a common calibration error, vary the same error across all affected readings in each calculation. An equal additive error can cancel in a difference and accumulate in a sum. Keep the necessary sources and derivations recoverable (§5.1). A planned amount retains its planning basis. Keep resource readiness under A.15.5.

**Efficiency and yield.** Establish the quantities, direction of comparison and scope of the ratio. For total output per unit of resource, combine the outputs and the inputs separately on their respective bases. Divide only for a positive input total. For disjoint activities with additive quantities and positive inputs, each output equals its input times its own yield. Hence the combined yield weights each yield by its share of the input. If several activities serve the same output or share inputs, establish their joint totals first. A change in the mix alone can move the combined yield. Use B.2 for a remaining question of whole identity.

#### B.1.6:5.1 - Aggregation obligations

| Obligation | What must be named |
| --- | --- |
| Resource input | Characteristic, Scale, applicable Unit, subject, time basis, attribution grounds, calibration and uncertainty relevant to the use. A claimed performed measurement retains its C.16 Work/result; an estimate or derived value retains its sources, model and conditions. |
| Included subjects | Grounded coverage of the accounting subjects, and the identity of every individual occurrence whose attribution the conclusion uses or supplies; every Work-part, temporal-overlap, resource-use or stock relation used by this aggregation; and the identity and `PhaseOf` grounds for any included non-Work carrier phase. |
| Policy | State inclusion and output kind. Include the relevant conversion, normalization, imputation, weighting, missing-value, allocation, uncertainty, overlap and deduplication rules. Identify the edition if it affects the result or use. |
| Dated aggregation Work, when asserted or required | Performer identified through A.13; dated `U.Work` independently admitted through A.15.1; a separate F.6 check when assignment-bound attribution is needed; separate grounds for Method, resources, temporal extent and direct/A.6.1 bindings. |
| Aggregation result | For an application, the typed result, included subjects, rule, boundary, time basis and qualifications. For a design, the input selection and rule that will supply the required output under the stated conditions. When the receiving claim or use needs a result episteme, identify it through C.2.1 by claim content, EntityOfConcern and effective ReferenceScheme. |
| Source basis and currentness | Recoverable sources, operative rules and derivations; A.10 when source-to-use reliance must be replayable, G.6 when that chain needs a stable address for citation, replay, audit or refresh, and G.11 when currentness affects use. |
| Later use | The receiving claim, action or judgement and any premise, reference, argument or decision-use relation it requires. State what the result warrants and when to stop relying on it or reassess it. |

### B.1.6:6 - Archetypal Grounding

**Ordinary operator-time total.** Two existing records, with their value-attribution grounds, attribute one hour each to two admitted Work occurrences by the same operator. Because the participant and time records identify the two hours as distinct, disjoint resource contributions within this accounting period, the operator-time total is two hours. The existing table can state this result and its basis. This answer need not assert a separate dated occurrence of aggregation Work. If both entries instead copy the same one-hour contribution, adding them would double-count it: recover the common contribution and count it once, or leave the affected total unresolved until that identity is established.

If the two one-hour entries may be copies or distinct contributions, and the records exhaust the stated scope, total operator time lies between one and two hours. This settles a two-hour upper limit, even while exact utilization remains open. A roster showing two planned hours would answer a scheduling question. Establishing how much time the operator actually spent uses the resource records for the period.

**Engine test programme.** C.16 measurement Work attributes fuel mass, electrical energy, operator time, and emissions values to subjects under their Scales, models, calibration bases, windows, and uncertainties. Each has its result episteme. Test-run occurrences and obtaining A.15.1 Work-part relations define the included Work set; independently declared C.27.TA overlap facts state shared timing. A test-cell or engine phase enters only through the carrier's identity rule and proper phase relation. Shared warm-up energy is recorded under the temporal and resource-use facts.

Dated aggregation Work applies `ProgrammeResourcePolicy-v3`, which allocates warm-up energy once and propagates input uncertainty. The B.1.6 result is a typed resource vector plus qualifications; a C.2.1 episteme states it. A later emissions verdict remains separate evaluation Work and result.

**Manufacturing cell.** Welding and painting are two dated Work occurrences. Electricity, gas, consumables and labor time are separate resource Characteristics with measurement-result epistemes. Recover what each component includes: the same fan-energy contribution or operator-time contribution must not be counted twice. For a combined cell total, count a shared contribution once; if the question allocates it to individual jobs, apply a justified allocation rule. Distinct, disjoint uses of the same fan or operator remain separately countable. The resource ledger represents those facts. Establish any separately claimed Work-part relation or frame transformation through its pattern.

**Reuse and repetition.** Selection and acceptance each use the same trial. The test consumes six machine-hours, including two for setup. The two reviews use no further machine time. Count six machine-hours. A required repeat with the same setup adds four, or six if the rig must be reset. Allocating some of that charge to acceptance leaves the total unchanged.

**Model training.** An epoch label alone does not establish a work part. Recover the training runs and their actual parts. Match the energy, storage traffic and operator time measurements to those runs and intervals before applying the selected aggregation policy (§§4–5). The training method and its description can stay the same across runs. The resource totals alone do not decide whether the trained model is suitable for deployment.

### B.1.6:6.1 - Bias-Annotation

| Bias risk | Failure | Mitigation |
| --- | --- | --- |
| Plan becomes evidence of actual use | Expected resource use is presented as evidence of performed resource use. | Keep the plan, any claimed dated Work, the value-attribution basis and the B.1.6 result distinct. |
| Boundary or phase word carries accounting | A port, interface, team, device, epoch or phase label is used as Work parthood, overlap or accounting boundary. | Establish the accounting scope, time basis and operative rule, together with any delimitation, Work relation, carrier identity/PhaseOf, crossing or stock relation on which the account depends. |
| Untyped total hides conversion | Hours, energy, material, money, and data are added as one number. | Keep resource vectors typed until a conversion relation or model is declared admissible under the applicable measurement or mathematical-lens pattern. |
| A resource contribution is double-counted | The same resource use, stock portion or attributed contribution is counted more than once. | For an exact total, account for the repeated contribution. For a threshold decision, use a sufficient bound valid for all overlaps still possible. Use the applicable allocation rule if shares are requested. |
| Efficiency becomes proof of a new whole | Reduced resource use is treated as proof of a new whole. | Use measurement and evidence-use patterns for the gain; use `B.2` when whole identity remains the question and `B.2.P` for unresolved emergence-family wording. |

### B.1.6:7 - Conformance Checklist

| ID | Requirement |
| --- | --- |
| CC-B1.6-1 | Every resource component names its Characteristic, Scale, applicable Unit, subject, time stance and attribution basis, with uncertainty relevant to use. A claimed performed measurement retains its C.16 Work and result; an estimated or derived value retains its sources, model and conditions. |
| CC-B1.6-2 | Included accounting subjects and each relation used by the aggregation are independently grounded. A class or boundary rule may establish coverage. Each individual occurrence attribution or A.15.1 Work-part relation used has its basis; temporal overlap follows C.27.TA, resource-use or stock overlap follows its rule, and an included non-Work phase satisfies its carrier's identity and PhaseOf conditions. |
| CC-B1.6-3 | The operative policy names inclusion and output kind, every additional rule needed to interpret or justify the result, and an edition when the result or use depends on it. |
| CC-B1.6-4 | For dated aggregation Work, A.13 identifies the performer and A.15.1 independently admits the occurrence. F.6 is present only when the result must also identify the assignment under which that Work was performed. The Method, direct/A.6.1 bindings, resources, and temporal extent remain separate. |
| CC-B1.6-5 | A design explains input selection and the warranted output for the requested class. A claimed application supplies its typed aggregation result and grounds. When a claim-bearing result episteme is needed, its claim content, EntityOfConcern and effective ReferenceScheme are identified through C.2.1. The resource value, claim content, episteme and expression remain distinct. |
| CC-B1.6-6 | Sources and derivations needed for the result are recoverable. Any required A.10/G.6 provenance account or G.11 currentness result remains separate from the measurement and aggregation results. |
| CC-B1.6-7 | For a claim about available resources, account for the timing of use, effective reservations, fulfilment and release. Distinguish planned values, A.15.5 readiness and measured use. |
| CC-B1.6-9 | Any yield, efficiency, comparison, assurance, transformation, whole-reidentification or decision claim requires the applicable rule and grounds. Keep the further claim open where these are missing. |

### B.1.6:8 - Common Anti-Patterns and How to Avoid Them

| Overread | Repair |
| --- | --- |
| A method or algorithm is treated as the work-resource roll-up. | Recover the resource claim and its grounds through `B.1.6`. Use `A.3.1` for a separate Method question, or `A.3.2` for a MethodDescription membership or description-use question. |
| A work plan is treated as measured work. | Use `A.15.2` for the plan and `A.15.1` for performed work evidence. |
| A phase label or timeline is treated as a resource ledger or as proof of a Work relation. | Recover the subject first: A.15.1 for Work temporal parts or occurrences, the carrier's identity pattern plus A.14 for proper non-Work `PhaseOf`, and B.1.4 only for bounded aggregation of already recovered temporal relations. Add B.1.6 only when typed resource values are being aggregated. |
| A resource gain is treated as emergence. | Use measurement and evidence-use patterns first; use `B.2` when whole identity remains the question; use `B.2.P` for unresolved emergence-family wording. |
| A ledger, dashboard or report total is relied on without the grounds its use requires. | Identify what establishes the value for the required boundary and period. A warranted whole-boundary reading can settle a total. Recover component records, relations and combining rules where the result or its required explanation depends on them. Preserve an adequate account; obtain only missing grounds under §§4–5. To establish that someone actually combined the values, trace the calculation to their work on that occasion. To enable a replay, retain the inputs and their origins, the rule applied and the choices that affected the result. |

### B.1.6:9 - Consequences

The cost is establishing the accounting basis. A comparison can then use totals whose attribution, boundaries and aggregation rules are compatible, within the limits of their evidence.

### B.1.6:9.1 - Rationale

A convenient total can hide different subjects, repeated contributions or incompatible value bases. A sufficient bound may answer a decision at much lower cost than resolving each attribution. A request for the actual allocation still requires its own grounds.

### B.1.6:9.2 - SoTA-Echoing

The following contributions are adapted from the cited editions for work-resource aggregation.

| Source | Contribution to the method | Use boundary |
| --- | --- | --- |
| [ISO 14040:2006 with Amendment 1:2020](https://www.iso.org/standard/37456.html) and [ISO 14044:2006 with Amendments 1:2017 and 2:2020](https://www.iso.org/standard/38498.html) | Adapt goal/scope, system-boundary, inventory, allocation, reporting and intended-use discipline. Recover the boundary, included subjects, output kind, intended use and any allocation or overlap rules required by the account before relying on the total. | An LCA boundary or reported total does not establish FPF Work parthood, measurement, aggregation Work, result identity or admissibility for every later use. |
| [GHG Protocol, *Product Life Cycle Accounting and Reporting Standard* (2011)](https://ghgprotocol.org/product-standard) | Adapt process subdivision or system expansion before allocation, physical or other justified allocation, and double-count control for shared processes and stocks. Recover which resource contributions overlap and apply justified allocation or deduplication where needed. | A common meter or convenient allocation key does not establish disjointness, Work structure or a universal resource share. |
| [JCGM GUM-6:2020, *Developing and using measurement models*](https://doi.org/10.59161/JCGMGUM-6-2020) | Adapt input-quantity, model-adequacy, covariance, and uncertainty-propagation discipline. Retain input uncertainties, correlations and conversions, the propagation method, and qualified output uncertainty separately from provenance. | Source references and point totals do not propagate uncertainty; aggregation does not make incompatible models or quantities commensurable. |
| [ISO 80000-1:2022, *Quantities and units — Part 1: General*](https://www.iso.org/standard/76921.html) | Adapt the distinctions among quantity kind, unit, quantity value, and dimension, and the use of coherent units, for typed inputs and outputs. Keep resource quantities distinct unless a conversion or normalization and output kind are justified. | A shared numeral, unit label, normalized score, or vector position does not justify cross-kind addition, scalarization, efficiency, or comparability. |

### B.1.6:10 - Relations

- For claims about dated measurement or aggregation Work, A.13 identifies performers and A.15.1 independently admits the occurrences. F.6 applies when assignment-bound attribution is needed; A.6.1 governs declarations and bindings when used. C.2.1 governs the measurement-result and aggregation-result epistemes.
- Coordinates with `A.3.1`, `A.3.2`, and `A.15.2` for method, method description, and work plan.
- Coordinates with `A.15.5` for work-entry readiness, full-kit condition, and resource readiness before work entry; B.1.6 may cite those refs but does not decide readiness.
- Coordinates with `A.15.1` for Work temporal parts, episodes, operational parts, overlaps, retries, resumptions, and later occurrences; with `B.1.4` only for bounded aggregation of already recovered temporal relations; and with `C.27` for temporal-claim adequacy.
- Coordinates with `A.1`, `B.1`, `A.14`, and `C.13` for holon delimitation, part-whole, proper temporal restriction and `PhaseOf` for a non-Work carrier, and constructive grounding.
- Coordinates with `A.3.4` for transformation. Use `B.2` for a remaining whole-identity question and `B.2.P` for unresolved emergence-family wording; the relevant B.2-family pattern defines or constrains the recovered claim.
- Coordinates with `C.16` for resource Characteristics and measurement results; `A.10` and `G.6` for provenance; `G.11` for currentness; `C.29` for representation or mathematical-lens claims; A.15.1 for Work relations; A.14 and B.1.4 for non-Work part or phase relations and their bounded aggregation; E.17 for presenting an accepted account in one or more forms, E.24.PUB for publication and availability; and the applicable comparison, assurance, transformation, reidentification, or decision pattern when those uses are current.

### B.1.6:End
