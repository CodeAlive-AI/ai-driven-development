## OPS.3 - Distinguish Operating Subjects, Cases, Queues, Resources, and Records

> **Status:** Stable


### OPS.3:0 - Use This When

Use this pattern when one card, ticket, order, object identifier, case file, event row, or status label is being asked to stand for several different things. Enter when the subject of a measure or the item waiting in a queue is unclear, an incident record is treated as the incident, a resource is treated as its availability, or two views cannot agree because they identify their subjects differently.

Take one claim you would rely on. Identify what it concerns, how to recognise that subject again, when the claim applies and what supports it (§4.1). Use an existing account or a short explanation. Check which event each recorded time dates. Include the applicable kind, view, rule or missing condition where it matters to the decision (§5).

Repeat for distinctions that can change the decision or the grounds for a conclusion the user needs. Stop with an account of the relevant subjects and their relations.

Use the method when a record label, metric denominator, queue item, or “work object” has several plausible referents. Assurance is claim-specific: entity kinds, Work, relations, commitments, state, evidence, event occurrence, control participation, resource availability, and representation each retain their FPF or specialist tests.

Use an existing subject pattern or an adequate subject account when it answers the identity or relation question. Add the Operations correspondence needed to answer the question. For example, a ticket number may identify the record while the field installation and the incident have separate identities.

#### OPS.3:0.1 - Working Distinctions

| Name used here | Meaning |
| --- | --- |
| operating subject | The entity or relation the operating question concerns. It may be, for example, a case subject, material, a service or an account whose identity or state matters to the decision. |
| case | One bounded continuing Work situation organized around a named subject, commitments, current facts, evidence, authority, permissible next Work, and closure conditions. The case is neither its file nor every Work item within it. |
| Work occurrence | The performance of identified work under the applicable conditions. A signed execution record can establish that the work occurred when its origin, subject and contents support that conclusion. A plan records what was intended. |
| Work item | A bounded item admitted to a selected workflow or coordination account with stated start, finish, subject/result relation, and receiving use. |
| queue membership | An obtaining relation placing one eligible item in one named waiting or service order under a policy and time window. A column or list is a representation. |
| buffer membership | An obtaining relation to a bounded protective or coordination reserve with purpose, policy, extent, and receiving use. It is not inferred from spare inventory or a board column. |
| resource relation | A relation that matters to the provision or use of a resource. For planned work, identify what is available, accessible or allocated under the stated conditions. For a claim about performed Work, identify the support it received or the resource it consumed. |
| event | An occurrence or change under its subject rule and time boundary. An event record or timestamp is evidence about it, not the event by identity. |
| record or trace | A claim-bearing episteme about subjects, Work, events, relations, or decisions, recorded on an identified carrier. Its claims have stated sources and scope limits. |
| state claim | A qualified claim about one subject at a stated time or horizon with provenance, uncertainty and conditions; include authority where the claimed state or receiving action depends on it. A status label is one possible representation. |
| control participant meaning | Observer, controller, plant or supervisor as the participant meaning in an actual control relation. Qualify a selected control structure when that claim is needed. The label does not establish that the relation obtains. |
| operating-subject account | The identities, direct relations, records, state claims and limits needed to answer the operating question. |

### OPS.3:1 - Problem Frame

Operational tools summarize subjects, events and states so participants can coordinate their work. That compression is useful until one row is read as the customer, order, case, Work, queue position, resource claim, event history, and current state at once. Object-centric and case-responsive approaches repair parts of this problem, but their own records and identifiers still need receiving-use limits.

Before counting or applying a rule, trace each entry to the work or obligation it describes. Several records can concern the same job. One can report a booking while another shows who used the equipment and when.

### OPS.3:2 - Problem

When identities collapse, flow measures acquire false denominators, cases close while the conditions they were meant to resolve persist, queue policies compare unlike items, resources are double-counted, and events are reconstructed into Work that may never have occurred. A record update can then masquerade as an operational change.

An unnecessarily broad modeling effort can delay the current decision while still omitting the few direct relations it needs. Tool categories require the same check against the subjects and relations they claim to represent.

### OPS.3:3 - Forces

| Force | Tension |
| --- | --- |
| Coordination shorthand | One ticket or identifier is affordable, while it can hide several subjects and relations. |
| Measurement | Stable units enable comparison, while identity changes and joins can silently change the measured population. |
| Several records | Logs, trackers, files, and physical observations can complement one another, while their claims may conflict. |
| Runtime change | Cases and subjects evolve, while records arrive late or use stale identity rules. |
| Resource scarcity | Capacity decisions need resource relations, while people and machines must not be reduced to scalar capacity. |
| Minimality | The operation needs decisive distinctions now, while a complete domain model is expensive and brittle. |

### OPS.3:4 - Solution

Use or develop a small operating-subject account that preserves the identities, relations, times and evidence the operating question or decision needs. Identify how each relevant record or view represents its subject. Start from the subjects and views already selected through OPS.1 or OPS.2.

#### OPS.3:4.1 - Pattern-Use Unfolding

1. **Name the operating question or decision and suspected compression.** Pick an entry you would rely on. Try changing the job, performer or timing without changing what the entry says. Identify what the entry may leave open, the measure, queue, case continuation, commitment, control question, or account use that depends on that identity assumption, and what fails if the assumption is false.
2. **Select the primary subject.** Identify the entity or relation the action or conclusion depends on, and how to recognize it across time. Use its subject pattern when the answer depends on its kind.
3. **Separate case, Work, and Work item.** Name the case subject and closure conditions; establish which Work occurred from evidence that identifies the performance; define each coordination Work item by start, finish, subject/result relation, and receiving use.
4. **Recover queue and buffer relations.** Use the rule for entering and leaving the queue or reserve. Match the item to the service or resource. Distinguish when it qualified from when it actually entered and how long it remained. For a reserve, check what was available and when it could be called on. Establish its place under the queue rule or the purpose it protects from the records and actual work. If the decision uses a position shown in a view, establish which of those relations it represents.
5. **Recover resources through exact relations.** Distinguish the System, capability, material, information, access condition, or time from availability, access, allocation, support, consumption, or other obtaining relation. Preserve authority and human-condition questions.
6. **Separate events, records, and state claims.** Identify the occurrence or changed subject and the records supporting it. For a consequential time, distinguish occurrence, observation, receipt and later correction; find the step that writes the time, the event that triggers it and the clock it reads. For a manual entry check the instructions and what the recorder actually did. A later upload does not move the occurrence or reset its waiting time. State the supported claim and its uncertainty. Event order alone does not establish performed Work.
7. **Recover commitments and direct relations.** Use `A.6.REL` or the direct governor for each relied-on relation. Keep promise, obligation, fulfilment, responsibility, authority, assignment, and evidence distinct.
8. **Distinguish proposed supervision from supervision in use.** If the choice depends on supervision, identify the participants, what the supervisor can learn from the work and how its decision can influence that work (`B.2.5`). In an account of actual work, establish the observation or report and the returned influence or constraint for the same arrangement. Establish which observation informed the returned choice. A standing constraint can govern several decisions. To establish its use, trace its effect on the permitted or chosen action. A question confined to who received the report can be settled from sufficient evidence of receipt.
9. **Reconcile records by subject and claim, not by row.** When a relation or timestamp is disputed, identify the source that can settle that particular meaning and who or what is authorized to correct the account. Preserve the original observation and explain the correction. Recompute only the state, elapsed time, queue membership or other decision that used the defective relation. Keep an unresolved association unusable for that inference; do not guess a replacement. Retain independently supported claims and ongoing work. Check what the authorised entry does under the rule. A correction may report a permission that already held, or the act of making it may alter what the next performer may do. It cannot undo work already performed (OPS.6 §4.6).
10. **Stop when the account suffices.** Return the subjects, relations, state claims and support needed for that answer, with any unresolved condition. Use OPS.4 when participants need to maintain or share the current account; otherwise the resolved identity or relation can finish this use. Identify revision conditions when the result will be reused. Leave unrelated objects outside.

#### OPS.3:4.2 - Carry the Result

Preserve the content needed by the selected question. Use the existing record or explain the result directly; create or maintain a record only when coordination, later reliance or another governing requirement needs it.

| Result position | Content when relevant to the receiving use |
| --- | --- |
| use boundary | User, question or decision, horizon, suspected compression, and useful stop. |
| subjects and identity | Identified primary and related subjects, relevant kinds or predicates, identity conditions and any unresolved referents. |
| cases and Work | Case subject and closure; actual Work basis; Work-item start/finish, subject/result relation, and receiving use. |
| queue, buffer, and resource relations | Participants, membership or access interval, purpose/policy, order or extent, direct relation, and evidence. |
| events and records | Occurrences, claim-bearing records and carriers, source, scope, time, uncertainty, and any inference limits that affect the answer or the decision. |
| state and commitments | Qualified state claims, commitment relations, provenance, any applicable authority, conflicts that matter, and the conditions under which the claims remain current. |
| control relations, when the control branch is selected | The actual participants and decision-bearing observation, actuation, reference or supervision relations. Omit this row for an account that makes no control claim. |
| continuation | Any unresolved condition or needed account maintenance; revision conditions for a result that will be reused. |

#### OPS.3:4.3 - What Changes in Practice

Measures, queues, and dashboards acquire named subjects and relation semantics. A card move updates the record. Separately establish any change in the subject or relation that the updated record represents. Teams can keep several tools while knowing which claim each can support and where a missing identity or relation blocks action.

### OPS.3:5 - Archetypal Grounding — PumpWorks Subject Account

The weekly release decision initially sees four cards and a rig calendar. To decide what can be relied on, distinguish the cards and calendar from the following subjects and relations:

| Visible item | Recovered subject or relation | Record boundary |
| --- | --- | --- |
| `ReleaseCandidate-R42` card | A release-candidate subject and its candidate contents, required evidence results, release Work items, and receiving release decision. | The card and commit identifiers are records; moving the card does not change deployed field state or satisfy the release commitment. |
| `FieldIncident-I73` ticket | A case organized around `FieldPumpInstallation-P4`, reported symptoms, service commitments, evidence, authority, permissible next Work, and closure conditions. | Ticket closure does not establish restored field condition or fulfilled service. |
| `SafetyQuestion-S19` issue | A question episteme, related evidence needs, specialist safety decision, and any Work items created to obtain that result. | A red label is neither a safety state nor authority to accept risk. |
| `ProviderChange-P8` epic | A time-bounded change subject with provider relations, access conditions, project WorkPlan content, affected release cases, and decisions. | The epic does not make the provider part of PumpWorks or prove performed migration Work. |
| test-rig booking row | Queue membership of an exact eligible request for resource relation to `TestRig-2`, with interval, order/policy, access condition, and status evidence. | The booking row records planned access. Establish request eligibility, allocation authority, performed test Work, and test completion separately. |

For this decision, identify the claim each ticket, trace, build or test result, service log, engineer’s report and release decision supports. One execution record can connect several subjects to the same event. Establish what the evidence says was done to each identified subject. An association based only on a shared folder leaves that question open.

Consider a later, constructed PumpWorks reconciliation. An imported test event L17 has been associated with both R41 and R42 because their records share a release folder. The board consequently removes R42's test request from the ready queue and reports “tested at 10:20.” That conclusion assumes that L17 tested R42, and that 10:20 is test completion rather than receipt of the message.

The lab's signed execution record identifies the tested build as R41 and completion at 09:50; the intake trace identifies 10:20 as message receipt. The lab engineer confirms those meanings, and the authorized record maintainer replaces the false R42 association with the supported R41 association while retaining the original import and the correction's basis. R42's completion claim is withdrawn. After confirming that R42's independently established inputs and permission still hold, the scheduler restores its waiting eligibility and the priority justified by the current queue rule and original waiting history. Correction time does not restart its age or revoke work already permitted or performed on other requests. L17 supports the stated R41 test result, not R41's wider release or field condition.

S19's unresolved safety question, I73's field observations and the independently permitted work on them remain as they were. The correction reaches OPS.4's R42 state and OPS.8's test population because those uses consumed the bad link; it does not invalidate the entire operating account. If the execution record cannot identify the tested build, neither R41 nor R42 acquires test completion from L17. Ask the lab which build the record covers, or identify that missing fact in the result. Other work can proceed where its independent conditions and permissions hold. This small reconciliation is sufficient when those are the only affected uses; a full data-model migration would add cost without changing the decision.

For the product-side control view, `FieldPumpInstallation-P4`, `FieldTelemetryObserver-O4`, `DeployedController-C17`, and `FieldModeSupervisor-S1` retain their relation-specific meanings. For operating supervision, `ReleaseSupervisorTeam-S2` is an admitted acting System only where supported and the two-sided report/constraint relation to `PumpWorks-ControlServiceOps` is recorded only if both sides obtain. The diagram, participants, relations, state claims, and operating account remain distinct.

When participants need a shared or maintained account, use these subjects, records, current claims and any relevant conflicts, permissions or update conditions in OPS.4. Reopen only the affected identity or relation when a release candidate is superseded, an incident splits or merges under an explicit rule, a queue membership changes, a record source becomes stale, or a claimed control relation loses one side.

### OPS.3:6 - Bias-Annotation

| Recurring bias | Likely drift | Repair |
| --- | --- | --- |
| card-identity bias | Card, case, Work item, and subject become one thing. | State separate identities and direct relations. |
| case-file bias | The file becomes the continuing case. | Name the subject, commitments, current facts, permissible Work, and closure conditions. |
| queue-container bias | A column or list is treated as an obtaining queue. | Recover membership, order/service relation, policy, interval, and evidence. |
| resource-scalar bias | A person, machine, or capability is reduced to available hours. | Preserve the subject and access, support, allocation or use relation on which the decision relies. |
| event-log realism | A log is treated as complete performed Work. | Use each entry for the occurrence it establishes and check what the log covers before reconstructing a complete performance. |
| object-centric collapse | Multi-object linkage is read as one universal case or process. | Keep subjects, event relations, records, views, and receiving uses distinct. |
| control-role reification | Observer, controller, plant, or supervisor labels become permanent kinds. | For actual control, trace what was observed, how it informed the decision and what action or continuing constraint reached the work. Assign roles from those relations (§4.1, step 8). |

### OPS.3:7 - Conformance Checklist

- [ ] The account begins from an operating question or decision and a named suspected compression.
- [ ] Each decision-bearing subject has an identity condition and direct subject governor when needed.
- [ ] Case, actual Work, Work item, queue membership, buffer membership, resource, event, record, and state claim remain distinct.
- [ ] Work items state start, finish, subject/result relation, and receiving use.
- [ ] Queue, buffer, and resource claims name exact participants, purpose or policy, interval, and obtaining relation.
- [ ] A relied-on record preserves its source, subject, claim scope, time and uncertainty, and any inference limit material to the receiving use.
- [ ] Establish each relation under its governing rule. If making an entry has an effect, identify what gives it that effect. Co-occurrence alone establishes no such relation.
- [ ] The decision distinguishes designed and operating relations. A claim of actual supervision identifies what the supervisor observed, the influence it returned and how they were coupled.
- [ ] The result identifies what supports the finding or decision, with any unresolved condition and the revision conditions needed for reuse.

### OPS.3:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| “One issue equals one unit of value.” | Name the represented subject, Work item, result relation, identity rule, and receiving decision. |
| “The customer is in the queue.” | State whether the queued participant is a request, case, Work item, physical subject, or another identified entity. |
| “The resource is 80% utilized.” | Identify the resource subject, availability/allocation/use relation, time window, Work, and decision. |
| “The event log shows the process.” | State the logged events, object relations, source coverage, reconstruction rule, and any evidence still needed for the requested account of the work. |
| “Status Done means fulfilled.” | Recover the commitment, supplied result, acceptance or fulfilment evidence, and authority separately. |
| “The dashboard closes the feedback loop.” | Trace what reached the decision maker and what action or constraint reached the work in response. Check update and response times separately. A display alone proves neither link. |

### OPS.3:9 - Consequences

Identifying the units and their evidence gives practitioners a basis for measurement, policy and reconciliation across views. It also localizes repairs: a stale record source, changed identity rule, missing relation, or uncertain state claim can reopen without rebuilding the whole operating account.

The cost is refusing convenient conflations. Some metrics and historical analyses become unusable because their unit identity or source coverage cannot be recovered. That loss is explicit rather than hidden in a precise-looking chart.

### OPS.3:10 - Rationale

Identify the subjects and relations on which the operating decision or required conclusion depends. Use the available observations, confirmations and records to establish them. A small account can suffice when it shows which conclusion is supported, how any cited record represents its subject, and what limit still matters.

### OPS.3:11 - SoTA-Echoing

The question is which subjects, relations and times must be recovered before the responsible practitioner can rely on the records for an operating decision. A capable object-centric account already relates events to several objects, retains histories and distinguishes relation meanings. OPS adapts that contribution.

[OCEL](https://www.ocel-standard.org/specification/overview/) supplies an exchange model for that account. The [2026 object-centric process management manifesto](https://publications.rwth-aachen.de/record/1036372/files/1036372.pdf), particularly §2.3 and §3, distinguishes execution data from their representations and identifies changing relations as a limitation of OCEL 2.0. The [2026 object-centric data-quality study](https://link.springer.com/article/10.1007/s44311-026-00043-x), “Relationship-based quality issues” and its practitioner cases, shows why a well-formed multi-object log can still have wrong or insufficiently qualified links and changing timestamp meanings. These findings motivate checking object links and timestamp meanings in steps 6 and 9 of OPS.3:4.1 and in OPS.3:5. Apply the operating rule to the original and corrected accounts of the same work. Which decisions now have grounds? To establish what decision was actually made on the correction and what it achieved, trace its use there.

Trace the corrected link or time to every operating claim that relied on it (§4.1, step 9). Reuse a data-quality procedure that already checks the subject, the event dated, the grounds for correction and what the affected users can still rely on. If it stops at the log, withdraw unsupported conclusions and reassess only their dependent uses. Keep independently supported work. In §5 this means revising queue membership and waiting time after withdrawing the claim that R42 was tested. The extra cost is consulting the responsible source and following the faulty relation into the decisions that relied on it. Recreating every object or copying all histories into a second account is unnecessary. An unresolved relation can block one inference without blocking the rest of the operation.

Current FPF `A.6.REL` governs the direct relations relied on; distinguish relation occurrences only when the receiving use must tell repeated occurrences apart. `C.2.1` governs claim-bearing accounts and `B.2.5` the selected two-sided supervision relation. Subject-specific identity and specialist evidence remain with their direct governors. [CMMN 1.1](https://www.omg.org/spec/CMMN/1.1/PDF), [DCR](https://doi.org/10.4204/EPTCS.69.5) and DEMO's bounded commitment/coordination account retain their case-planning and relation contributions; none makes record closure proof of physical completion. Integrated network descriptions can retain unlike coupled relations without identifying their subjects.

Reopen this choice when the record's meaning, relation history, clock, consumer or correction authority changes, or when the incumbent supplies the same bounded correction and operating return at lower effort. For a larger data migration, use the appropriate data-engineering method.

### OPS.3:12 - Relations

- `OPS.1` supplies operating scope, subject candidates, commitments, units, and evidence questions. `OPS.2` supplies selected views, grains, correspondences, and conditional control questions.
- `A.6.REL` and direct subject patterns govern obtaining relations and identities; `C.2.1` governs claim-bearing accounts; `B.2.5` and `C.30.LCA` govern the conditional control relation/view boundary.
- For ongoing coordination through `OPS.4`, use the identified subjects, relations, records, state claims and provenance, together with any conflicts, permission conditions or material gaps.
- `OPS.8`, `OPS.9`, `OPS.10`, `OPS.11`, `OPS.12`, and `OPS.18` later consume the exact subjects and relations whose queue, constraint, capacity, interaction, human-condition, or quality claim is current.
- Data engineering, process mining, product engineering, safety, finance, law, medicine, and other specialists retain their schemas, inference Methods, evidence, and authority.

### OPS.3:End
