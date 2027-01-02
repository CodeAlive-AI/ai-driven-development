## D.3 - Describe the Claims and Grounds of an Ethical Conflict

> **Type:** D-family ethical conflict-description pattern
> **Status:** Stable


**Use this when.** You need to explain why meeting one ethical claim could put another at risk or why their priority remains unsettled. The claims can concern different constituents, overlapping populations or different uses of the same arrangement. State each concern in ordinary language.

**Not this pattern when.** If only the ethical value frame is missing, use `D.1`. If only entry recognition is needed, use `D.2`. If D.3 has already described the conflict and the question is mediation or decision use, use `D.4`. If the question is bias, fairness, impact audit, causal-fairness audit consumption, or ethical assurance, use `D.5`. To decide which aim and arrangement to support before any conflict has been identified, use `D.6`.

**What goes wrong if missed.** The team debates values or decisions before it can say who or what is affected, under which value frame and scope, over what horizon, and why the claims are in tension.

**What this buys.** A reader can see each side, what it affects, and how the sides are in tension before deciding what to do.

### D.3:1 - Problem Frame

Ethical conflicts can cross part–whole relations or overlapping scopes. A decision may improve an organization's performance while harming affected people; an episteme may shape decisions that benefit some users and disadvantage others. Declare the relations and scopes present in the case; identify the grounds for any priority given to one claim.

The practical problem is connecting each claim to what it affects. An inventory of affected entities and values does not explain which claim concerns which entity or why those concerns are in tension for the present question. Describe each side as one connected statement and explain their tension.

The reusable result is a description episteme, not the conflict in the situation and not the form used to show it. The phrase *conflict structure* remains useful ordinary shorthand for the connected claim content inside that description.

### D.3:1.0 - Problem

An ethical conflict is often argued before it is described. The affected objects, scopes, value frames, claimed benefits and harms, evidence limits, and consequence horizons remain implicit, so mediation begins from slogans rather than from inspectable claims.

### D.3:1.1 - Forces

| Force | Tension |
| --- | --- |
| Conflict description vs. decision use | Make the sides and their tension inspectable for mediation or decision use under D.4. |
| Different grounds for a consequence | Recover the relevant relations and scopes from the case; give grounds for any priority assigned to a claim. |
| Conflict vs. description | A narrative, table, graph, or formal expression can describe the conflict but is not the situation, claims, harms, or relations it describes. |
| First result vs. reusable precision | The first result needs connected sides and a tension statement; later reuse may need an identified episteme and typed supporting relations. |
| Agency evidence vs. responsibility | Evidence may support an agency characteristic or threshold. To hold someone responsible, say for what and on what grounds. A score, label, collection name or assignment alone cannot establish that claim. |
| Architecture residual vs. ethical conflict | A cross-scope structure can be architectural, ethical, or both. `C.30.ILC` triages the architecture residual; D.3 describes the ethical conflict. |

### D.3:2 - Solution

#### D.3:2.1 - First result

Start from a concern or an apparent clash. Take one claim. If nobody has suggested a way to meet it, trace the result it calls for back to what someone could provide. Follow what this would require, rule out or expose, even for the party it would help. Include others reached through each contribution. To find a claim nobody has voiced, look for a reason to protect one of those affected (D.1 §2, D.2). Try meeting that claim in turn. A difficulty with one proposal can bring a tension to light even if a different proposal would meet both claims. At least two claims are involved; include more when the tension depends on their combination. For each side, write:

1. the ethical claim that states the concern in ordinary language;
2. the affected entity;
3. how the proposed action reaches that entity. Where one capability can produce both benefit and harm, trace how each could come about. If the harm requires a step the benefit does not, try leaving it out. If both depend on the same step, trace what it supplies for the beneficiary and try supplying that another way (D.4 §2.1.1). Check both the help still available and any remaining way for the harm to occur. Identify the whole and constituent if composition matters, which parties or work are covered if their extent matters, and the conditions on which this side’s claim relies;
4. the value premise under which the consequence matters, with a frame-edition reference when the reasoning uses one;
5. the expected benefit, harm, or constraint and its consequence horizon; and
6. the evidence use or uncertainty only when the side relies on it.

**When the conflict crosses scales.** How does the achievement of a part impair something worth protecting in the whole, or the reverse? Give the connection, including what happens when others follow suit and how the changed conditions affect the parts in turn (D.6:4.2). The same fact can support a local claim of improvement and a wider objection. State the grounds for both, even when one side has no spokesperson. A shortfall in a required contribution establishes a practical difficulty. To call it an ethical conflict, show what justifies the competing claims. A clash under this arrangement may disappear under another.

An analyst can describe a concern under an explicit value premise. Report a representative’s act with its mandate and its effect for the represented party. To attribute words, personal endorsement or an act reserved to the affected party, establish that party’s own contribution. Explain which claims can hold together and what makes them incompatible or leaves the answer open. When several arrangements meet the constraints, compare what the affected parties could do, receive or lose under each. Explain how each value premise bears on those differences and where their priority remains unsettled. Three claims can be jointly incompatible although each pair can be met. For one agreed combination, a feasible arrangement can establish compatibility. Does anyone have a claim to decide for themselves? Try leaving the outcome unchanged and moving that decision to someone else. If this would defeat a claim, describe whose choice the arrangement must leave open, over what and until when. If the parties retain choices about future work, identify who decides, what each can know in time and which combinations the arrangement must accommodate. Where the arrangement must work before the parties reveal their choices, seek a first step that still permits completion for every combination they may choose. Test each later choice the same way, grouping the situations the chooser still cannot distinguish, including any in which a party need never answer. Separate plans that assume advance notice can fail this test (C.43 §§4.2–4.3). A plan for one combination establishes that combination. A constraint covering every permitted arrangement can establish impossibility. Give the conclusion this supports for the original decision and the alternatives that still matter.

A short working note can be sufficient. Develop a more elaborate description only when its intended use requires the additional content.

#### D.3:2.2 - Reusable conflict description

Identify the account of the conflict when another reader needs to cite, compare, revise or publish that account. A short note can serve. The account is one C.2.1 `U.Episteme`, here called an `EthicalConflictDescription`. If a publication reports one observation, identify the source for that observation.

Apply the C.2.1 identity test:

- **EntityOfConcern:** one exact entity already recovered for the case, such as the plan, proposed system change, or decision situation whose ethical tension is being described. Do not use a loose bundle of several possible subjects.
- **ClaimGraph:** the claims about the affected entities, the conflicting sides and their tension, and the question for the next use. Where the description limits the cases to which those claims apply, identify its ClaimScope.
- **effective ReferenceScheme:** the designation, interpretation, measurement, comparison, and evaluation rules needed to read those claims.

Changed claim content, EntityOfConcern, or effective ReferenceScheme identifies another episteme. Use `EpistemeEditionRelation` (C.2.1 §4.5) to establish that a later description continues the earlier one as an edition. To establish which description now governs a particular use, check the applicable rule or decision. A changed narrative, table layout, publication form, carrier, or publication occurrence does not by itself change the episteme.

Use this content shape when a reusable record helps:

```text
EthicalConflictDescription — C.2.1 identity:
  entityOfConcernRef
  claimGraph:
    descriptionClaimScopeRef?
    conflictSides: at least two rows
      - sideId
        ethicalClaim: plain statement that identifies the claim; add a ClaimAddress only when reusing an existing claim
        affectedEntityRef
        effectBearingRelationRef?
        sideClaimScopeRef?
        affectedWorkExtentRef?
        valuePremise
        valueFrameEditionRef?
        expectedConsequence: what changes and why it counts, for example, as a benefit, harm, or constraint under that value premise
        consequenceHorizon
        evidenceUseRef?
        uncertaintyStatement?
    tension:
      sideIds
      plainStatement
      directRelationDefinitionRef?
      obtainingRelationOccurrenceRef?
      missingGovernorRef?
    nextUse: plain statement; cite a question episteme only when another use needs that identity
  effectiveReferenceSchemeRef
```

When a restriction on the whole description matters, `descriptionClaimScopeRef` identifies the conditions under which its claims apply. Identify what each side says is affected. A claim about one constituent, population or use can help explain a conflict over a broader decision. To tell which is the subject of the account, ask what the conflicting claims together are meant to explain (§2.2). Each side can also have its own ClaimScope or refer to a particular Work and its extent. Give the whole description its own scope when that further restriction matters.

For another setting, carry over the reasoning that connects the action to a consequence under a value premise. Check whether the same dependency, value premise and relevant constraints apply there. One affected party may belong to several groups. Count distinct people once for a headcount. For a claim about burdens, establish whether the same party bears one burden reported twice or several distinct burdens. State what can be concluded about the whole under the relevant counting or composition rule.

The `plainStatement` must name the incompatibility, trade-off, parity, or other tension claimed among the sides. If you claim two options are on a par, explain what gives sufficient reason for each, why they bear comparison on the matter at hand and why neither superiority nor equal worth describes their relation. Missing information alone leaves the comparison open. In an ordinary case the description carries the claim. If the present account or a later use depends on a relation actually holding, such as one party being entitled to speak for another, establish it for that use and period. Cite the definition of that relation and identify the occurrence, its participants and the circumstances in which it holds. If no adequate governor exists, record the `A.6.RCD` missing-governor result. Merely filling a reference field never makes a direct relation obtain.

#### D.3:2.3 - Add detail only when it changes the conflict or its next use

| Open this branch when... | Add... | Keep separate... |
| --- | --- | --- |
| A Method is part of a side's claim. | the exact `U.Method` under A.3.1 and, when cited, its MethodDescription under A.3.2 | Method identity from any dated performance |
| The account relies on a particular performance. | For a dated `U.Work`, establish the acting System or Systems at the scale claimed under A.13 and admit the occurrence under A.15.1 from its history, Method, extent and containing System. Use F.6 for an expressly claimed assignment-bound attribution. | A result relevant to the affected parties can already be established while an individual contribution remains unknown. An intention, permission or capability can also precede the Work. |
| Assignment matters. | the exact assignment species and the claim with its case basis under A.2.1; cite an obtaining occurrence when the account relies on one | assignment from performance, responsibility, permission, or authority |
| Role wording or classification needs clarification. | use E.10.ROLE to recover the meaning; when System classification is claimed, identify the local kind and the separate C.2.1 classification assertion under C.3.2 with its candidate-admissibility basis | ordinary wording, classification, assignment, and the acting System from one another |
| Evidence changes a side or its uncertainty. | identify the supporting content and the grounds for this use; apply A.10 when the source-to-use relation is implicit or must be replayable | available or stored evidence from what it warrants for this side |
| A change affects who may benefit or be harmed. | identify the proposed change and its supported possible consequences; when an actual transformation is claimed, identify its occurrence and affected participants under A.3.4 | a possible or described change from an obtaining transformation |
| Membership or part-whole structure matters. | say which member belongs to which collection or which whole includes which part. Give grounds for the claim, including actual membership or inclusion when asserted, or say what is still unknown | a plural name from an acting or responsible System |
| Agency is disputed. | identify the agency claim and its supporting basis; use A.13 for an FPF agency claim, adding a Characteristic, Scale or threshold only when the claim or criterion requires it | an agency claim from responsibility |
| Responsibility, permission, authority, commitment, or participation is claimed. | say which relation you claim, between whom, for what act and when. Distinguish who could act, who was entitled or bound to act, who actually took part and who would answer for the result. Give grounds for that specific claim, its denial or what remains open. Show what established an actual right, duty or participation when claimed. Cite the particular occurrence separately if the next use needs to identify it | the relation family from an occurrence; the occurrence from evidence for it |
| A calculation or formal comparison changes the tension. | show how to get each quantity or comparison from this case, what counts as the same affected party, burden or event where that matters, which operation to perform and how its result supports the claim under its assumptions. Use C.29 if the choice, transfer or use of the representation still needs justification | a formula or score from the ethical conflict or decision |
| Publication or audience use changes the ethical claim. | recover the claims made available, audience and bounded use under E.24.PUB, including the expression, carrier, form or occurrence identity that changes this judgement; use E.17 when a readable face of an accepted account must be produced | the published episteme from its expression, form, carrier, publishing Work, and availability relation |
| A harm or benefit depends on causality, assurance, or architecture. | only the affected C.28, B.3, D.5, or C.30.ILC return | the conflict description from causal proof, assurance, or architecture selection |

Open no branch merely because the field exists. The detail must change a side, the tension, or the next receiving use.

### D.3:3 - Collection and Episteme Cases

When an ethical claim concerns a collection, establish how the collection matters to the judgement. It may have a relevant characteristic as a whole, its membership may determine who is affected, or effects may reach its members through their environment or depend on how their consequences combine. Use `A.14` for part-whole and membership relations and `C.13` for constructive grounding. A plural or institutional name does not make the collection an acting or responsible System.

For a claim involving an episteme, trace how its claims, its use of sources, its publication, the entity it describes or its use as a model makes a difference to the affected systems or decisions. Use C.2.1 for episteme identity and exact edition claims, and E.24.PUB for the publication relation; use E.17 when producing a readable face of an accepted account. The D.3 conflict description is a separate episteme about the selected case; it does not become identical to the policy, model, standard, or architecture description involved in one of its sides.

### D.3:4 - Boundaries

| Do this in D.3 | Do not do this in D.3 |
| --- | --- |
| Identify each affected party and trace how the proposed action reaches it. | Impose a fixed moral ladder. |
| Connect every side's claim, affected entity, scope, value frame, consequence, and horizon. | Present flat bags of entities, values, evidence, and relations as if their connections were obvious. |
| Keep the conflict description, the situation it describes, and its narrative, table, graph, form, carrier, and publication separate. | Treat a file or diagram as the conflict, or treat description content as proof that a direct relation obtains. |
| Add Method, Work, assignment, classification, evidence use, agency, responsibility, publication, assurance, causal, or architecture detail only when current. | Require assurance-like apparatus before the first map exists. |
| Stop at an inspectable tension and next-use question. | Choose the compromise, refusal, override, or accepted residual; those are D.4 uses. |
| Use `C.30.ILC` when an architecture residual is also current. | Route every cross-scope architecture problem to ethics. |

### D.3:5 - Archetypal Grounding (Worked Slices)

**First engineering description.** A consultant is asked to improve a surveillance project's effectiveness. Suppose the client has undertaken to reach people who request help.

```text
Case: whether to accept the named consulting plan
Scope: the proposed consulting work and the intended deployment it would enable
Side A: locating more of those who requested help could enable the client to serve them.
        value premise (client delivery edition 3): each requester has a claim to the help the client undertook to deliver.
        consequence and horizon: greater reach during operation under the proposed design.
Side B: the same capability risks disclosing the whereabouts of people who need protection
        value premise (project ethics edition 2): people at risk have a claim against revealing their location to those who could harm them.
        consequence and horizon: risk to rights and safety over the service life.
Tension: the capability that helps the client reach more requesters could also reveal protected locations. Trace who would receive each location or could infer it from the request or records. Try limiting disclosure to the responder on the call. Compare the people still reachable with those the client undertook to reach. Check who could still learn a location. If that disclosure itself poses the risk, could the responder reach the requester another way?
Use D.4 to compare declining the work with limiting whom the service locates or who learns each location. Use C.28 first if the harm claim needs causal support.
```

This description lets the parties begin mediation under D.4. If another reader must cite or revise the note, identify the `EthicalConflictDescription` and the decision it concerns, whether to undertake the proposed work in this setting. Cite the proposal for the terms it supplies. The proposal itself becomes the EntityOfConcern when the question is what work it offers or what its terms would require if accepted. For a claim about an existing obligation, establish which terms took effect.

If the account relies on a particular consulting Work, use A.13 and A.15.1 to establish that occurrence and its performer at the claimed scale. Evidence of a change affecting residents can already support the conflict description when its individual author is unknown. Add F.6 only if the note must also identify the assignment under which that Work was performed. Add agency or relation detail only when that claim changes the account, using its pattern and preserving its affirmative, negative, conditional or unresolved result.

If the consulting agreement explicitly excludes deployment decisions, it grants no authority for those decisions. If the agreement's scope is unavailable, leave that authority claim unresolved and identify the missing agreement. D.4 can use either result: a justified denial concerns this agreement, while an unavailable premise leaves a question to settle.

**Joint incompatibility.** Three neighborhoods each have a claim to a separate hour-long visit from the same mobile clinic at their own site, under a stated equal-access rule. One crew has 150 minutes, including travel and setup. Each two-site itinerary needs at most 30 minutes for travel and setup, so the crew can serve any pair. The three visits alone require 180 minutes. No itinerary can provide them all within the window. Choosing which visit to defer needs an ethical and decision basis. If a common session is proposed, establish whether it would count under the rule and whether residents from the affected sites could use it.

**Conditional collection record.** A fleet-wide maintenance change lowers cost but may raise failure risk for a small subfleet operating in harsh conditions. The description has a fleet-cost side and a harsh-service safety side, each with its affected entity, scope, value premise and any frame edition used, consequence, and horizon. Identify which vehicles belong to the fleet and which operate under those conditions during the period in question. For a proposed deployment, state what use you assume. Identify the reliability evidence and its grounds for this safety claim; use A.10 if the source-to-use relation is implicit or needs a replayable account. Return the causal question to C.28 if the risk claim depends on the proposed change.



**Episteme record.** A published architecture description normalizes an interface assumption that excludes an alternative implementation. The EntityOfConcern of the D.3 description is the exact supplier-selection situation, not the architecture-description file. Suppose the buyer must conserve a limited integration budget and give qualified suppliers a fair opportunity in this tender. A single interface could save integration work but exclude suppliers whose alternatives meet the stated need. To examine the claimed saving, separate the operations that must work together from the details of the single implementation. Compare integration work with and without the restriction, holding the intended operations and the other tender terms fixed. Include adaptation and tests for the buyer and suppliers. Check which suppliers could qualify and whose costs count against the budget. Check separately whether any feasible alternative would save as much as the restricted design. Even a costlier alternative within budget can refute the need for the restriction to meet the budget. Identify any value-frame edition used. Cite the architecture-description episteme and its publication or use only because that use carries the assumption into the decision. Use C.30.AD for description adequacy and E.24.PUB for the publication relation; D.3 records the ethical tension that remains.

### D.3:5.1 - Bias-Annotation

| Bias risk | Failure | Mitigation |
| --- | --- | --- |
| Debate replaces a connected account | The team argues about values before connecting each claim to an affected entity, scope, frame, consequence, and horizon. | Write the side rows and tension statement before mediation. |
| Description becomes conflict | A diagram, matrix, or narrative is treated as the ethical conflict. | Identify the description as a C.2.1 episteme and keep its EntityOfConcern and presentation form separate. |
| Collection name becomes responsibility | Organization, society, public, market, or AI is treated as responsible by label. | Find out whose action or duty is at issue and what could make that party answerable for it. Establish the grounds in this case or say what remains unsettled. Add membership, participation, assignment and agency claims only when that inference needs them. |
| Formal completeness displaces use | A large record is filled even though two sides and one tension already answer the question. | Stop at the first adequate description and add only detail consumed by the next use. |
| Architecture absorbs ethics | Cross-scope residual wording hides value, harm, responsibility, or admissible sacrifice. | Use the applicable architecture pattern for the residual and use D.3 with D.4 for the ethical conflict and its use. |

### D.3:6 - Conformance Checklist

| ID | Requirement | Purpose |
| --- | --- | --- |
| CC-D3-1 | A reusable result is one C.2.1 episteme with one exact EntityOfConcern, ClaimGraph, and effective ReferenceScheme. Edition, form, carrier, and publication remain separate. | Makes the reference used by D.4 reidentifiable. |
| CC-D3-2 | Describe every side needed to explain the tension, at least two. Connect its ethical claim to the party affected, the way the effect reaches them, any relevant limits, the value premise and the consequence over the period concerned. Identify a value-frame edition when used; add evidence use and uncertainty when current. | Shows what each claim affects rather than presenting a flat inventory. |
| CC-D3-3 | Any ClaimScope on the whole description remains separate from side-specific ClaimScopes and Work extents. | Prevents the description's coverage from replacing the scope of a side. |
| CC-D3-4 | The tension names the sides and explains the incompatibility, trade-off, parity or unresolved tension relevant to the next use. For a direct relation, state the predicate in the terms of the case, for instance ‘represents’ in ‘A represents B in this negotiation’. Identify the participants and say whether it holds, does not hold, might hold or is required, and under what circumstances. Give its grounds, including what made it hold if asserted as a fact, or the condition still in doubt. Cite the particular occurrence separately only when the receiving use needs it. | Prevents a reference field from manufacturing a fact in the situation. |
| CC-D3-5 | Classification assertion, Method, Work, relation definition, relation occurrence, evidence episteme, evidence use, publication, form, and carrier remain separately typed when used. | Prevents the conflict description from absorbing neighboring objects. |
| CC-D3-6 | The first result is readable without the optional enriched branches, and every added branch changes the conflict or its next use. | Keeps D.3 affordable in ordinary project work. |
| CC-D3-7 | The next-use statement names D.4, D.5, C.28, C.30.ILC, evidence, assurance, or another receiving pattern by value. | Keeps mapping separate from mediation, decision, proof, and assurance. |

### D.3:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What goes wrong | Repair |
| --- | --- | --- |
| Political label as structure | The conflict is named by a slogan such as society versus innovation. | Try meeting one claim. Trace its effects to those who could gain or lose, state what each has reason to protect and over what period, then try meeting the other claims (§2.1). |
| Flat inventory | The map lists values, entities, evidence, and relations without showing which belong together. | For each side connect its claim to whom it concerns, how they could be affected and why that matters. Explain which claims might not be met together or whose priority remains unsettled (§2.1). |
| Actor by plural noun | A collection is made responsible because its name is plural or institutional. | Trace the act to its performers and the duty to its bearers. State what would make the named party responsible and what supports, rules out or leaves open that attribution. |
| Description-only conflict | The case becomes only a wording problem about a report, model, or standard. | Keep episteme identity and publication with their patterns while D.3 describes the affected systems, decisions, and ethical tension. |
| Mediation inside map | The description chooses the compromise. | Stop at the tension and next-use question; use D.4 for mediation or decision use. |
| Ontology as prose tax | Every simple concern is expanded into specialist relation language. | State the ordinary side first; add a formal identity only when another use relies on the distinction. |

### D.3:7 - Consequences

A connected conflict description lets mediation or decision work start from the claims and their tension. For later reliance, keep its subject, claims, interpretation and supporting relations identifiable.

### D.3:9 - Rationale

When a later judgement must cite or revise the description, C.2.1 identifies the claim-bearing episteme: the claims say what the sides are, its EntityOfConcern identifies the case, and its effective ReferenceScheme says how to read them.

Side rows make the conflict inspectable because they preserve which claim affects which entity and scope. Add supporting detail where it changes that account or its intended use.

### D.3:10 - SoTA-Echoing

The comparison below selects contributions from the named sources and editions for making value conflict inspectable before deciding it.

**How can design work expose affected parties, values, and long-horizon effects before choosing a solution?**

**Source and status.** Batya Friedman and David G. Hendry, *Value Sensitive Design: Shaping Technology with Moral Imagination* (MIT Press, 2019), established method account (`https://doi.org/10.7551/mitpress/7585.001.0001`).

**Selected contribution and limit.** Stakeholder analysis, value scenarios, and multilifespan timelines support explicit affected parties, values, and horizons. VSD does not supply FPF episteme identity, direct-relation identity, or a complete method for resolving value conflicts.

**Decision, receiving locus, and reopen.** **Adapt** affected-entity, value-frame, and horizon prompts into D.3:2 and the worked cases; **reject** VSD as a conflict ontology or decision authority. Reopen if a later method connects conflict sides to affected entities more clearly at comparable effort.

**How should ethical concerns remain traceable through system design?**

**Source and status.** ISO/IEC/IEEE 24748-7000:2022, Edition 1, published 2022-11, *Standard model process for addressing ethical concerns during system design* (`https://www.iso.org/standard/84893.html`; IEEE 7000-2021 remains the earlier lineage edition).

**Selected contribution and limit.** The standard traces elicited values through operational concepts, value propositions, requirements, and ethical risk-based design. For a single conflict, an existing link between a value and the design choice it affects can suffice. Establish separately which processes the project must follow.

**Decision, receiving locus, and reopen.** **Adapt** traceability from each value-frame claim to the affected design move and receiving decision in D.3:2.2-2.3; **reject** compulsory transfer of the full process. Reopen on a new edition or evidence that a lighter method gives better traceability.

**Must every value conflict be settled by a trade-off or optimization on a single measure?**

**Source and status.** Atay Kozlovski, “Parity and the Resolution of Value Conflicts in Design,” *Science and Engineering Ethics* 28, 22 (2022), DOI `10.1007/s11948-022-00375-4`.

**Selected contribution and limit.** The paper compares three VSD approaches to conflict and considers how qualitatively different designs favoured on different grounds can be on a par. Treat this as a proposal whose applicability needs an argument in the case at hand.

**Decision, receiving locus, and reopen.** **Adapt** the explicit tension branch and the rule against forcing all values onto one scale of evaluation in D.3:2.1-2.2; send mediation to D.4. Reopen when stronger applied evidence changes how parity helps design decisions.

**How can cross-scope benefits, harms, and uncertainty be mapped in a living technical programme?**

**Source and status.** NIST, *Artificial Intelligence Risk Management Framework 1.0* (NIST AI 100-1, 2023-01-26) and its live Core, checked 2026-08-20 (`https://doi.org/10.6028/NIST.AI.100-1`; `https://airc.nist.gov/airmf-resources/airmf/5-sec-core/`). NIST states that a revised version is in progress.

**Selected contribution and limit.** MAP 1 and MAP 5 connect intended uses with positive and negative impacts across individuals, groups, communities, organizations, society, and the planet, while keeping uncertainty and changing conditions visible. The framework is AI-specific and its actor, governance, and responsibility language does not establish FPF systemhood or direct responsibility relations.

**Decision, receiving locus, and reopen.** **Adapt** the multi-scope affected-entity, consequence, uncertainty, and horizon prompts into D.3:2 and the collection case; **reject** the AI taxonomy, full governance apparatus, and any responsibility inference. Reopen when the announced revision is published or another domain method outperforms it for this use.

### D.3:11 - Relations

- Builds on `D.1` and `D.2` for value-frame boundary and identification of affected parties.
- Uses `C.2.1` to identify the reusable conflict-description episteme and any classification assertion episteme.
- Uses `E.10.ROLE` once when role-shaped wording must be recovered before kind, assertion, assignment, agency, or responsibility claims are made.
- Uses `A.6.RCD` when a needed direct relation has no adequate governor.
- Builds on `A.1`, `A.14`, `B.1`, and `C.13` when systemhood, part-whole, membership, collections, or constructive grounding are current.
- Coordinates with `D.4` for mediation and decision use and with `D.5` for bias, fairness, impact audit, causal-fairness audit consumption, and ethical assurance.
- Coordinates with `E.17` and `E.24.PUB` for publication, form, carrier, audience, and availability claims.
- Coordinates with `C.30.ILC`, `A.10`, `B.3`, `C.28`, and `C.29` when architecture residual, evidence, assurance, causal, or mathematical-lens claims are current.

### D.3:End
