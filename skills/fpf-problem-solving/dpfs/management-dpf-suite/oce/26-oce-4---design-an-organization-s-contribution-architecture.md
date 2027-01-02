## OCE.4 - Design an Organization's Contribution Architecture

> **Type:** Method pattern
> **Status:** Stable
>
> **Primary working result:** an **inspectable contribution-architecture design**: a supported description or proposal and, when a choice is authorized, the design decision. The result states the relevant specialization boundaries, contribution-relation specifications, acceptance and exception conditions, affected burdens, receiving decisions, and the evidence needed to establish which direct relations later obtain.

### OCE.4:0 - Use This When

Use this pattern when an organization concept has been selected or narrowed, but its chart, topology, or operating-model label still does not say how contributions reach their receivers. For a new service, [find the roles needed](25-oce-3---generate-and-compare-organization-concepts.md#oce3411---derive-an-organizational-combination) and compare ways of organizing them in §4.1, step 4. Enter when specialization boundaries, supplied results, information use, decisions, services, resource access, or coordination must be designed before positions or assignments can be settled. A provider can deliver every reported case on time while the receiver loses the ability to detect an omission. Use [§4.0](26-oce-4---design-an-organization-s-contribution-architecture.md#oce440---one-bounded-first-design) to decide what to transfer and what to keep.

Begin with the intended contribution (OCE.1), evidence for the work and relations you rely on today (OCE.2) and the proposed way of organizing the work (OCE.3). Equivalent accounts can serve. Use an adequate existing design directly. State any gap that limits the design and what you can decide on the available grounds.

An organization concept specifies which results each participant must obtain, from whom and under which conditions the contributions will fit together. Its necessary reach follows from the service, capability or explanation commissioned. A question about one handover can be settled by its supplier, receiver and enabling conditions. A design spanning several units also has to show how those contributions can be available to the recipients that depend on them.

Use `C.30` directly when the question is only whether one actual or candidate structure is architecture-relevant. Use `OCE.5` for position identity, `OCE.6` for holder assignments and enabling relations, `OCE.7` for paired product-or-service and organization architecture decisions, and `OCE.9` for realization and organization-capability evidence.

#### OCE.4:0.1 - Working Distinctions

| Name used here | Meaning |
| --- | --- |
| specialization boundary | A selected boundary between domains of organization contribution or Work for the current design use. Decide separately which organization units, positions, assignments, and authority relations are needed at that boundary. |
| contribution-relation specification | A proposal stating who is to supply what to whom or keep which condition in force for them. Name the particular action or relationship, the work or other subject it concerns, when and where it applies, how the recipient can use or accept the contribution, how to return an exception and what evidence will be needed. Check the actual arrangements separately. |
| contribution relation occurrence | An instance of a specific relationship whose meaning and criteria are established for this use. Apply those criteria to determine what actually held between which participants, under what conditions and for how long, on evidence beyond the design itself. |
| contribution structure | An actual `A.22` structure selecting obtaining contribution relation occurrences and their participants for one declared use. Describe a candidate contribution structure as possible-future content until the selected occurrences obtain. Information-use, decision, access, service, coordination, legal-entity, and Work structures can remain separate. |
| contribution architecture | The way selected structures organize the named organization for its intended contribution, qualified under `C.30`. Actual architecture requires the applicable subject relations and architecture relation to obtain; candidate or desired architecture remains claim or description content. |
| position-design need | A need to decide whether one or more expected contributions warrant a stable organization position. Use `OCE.5` to assess that need and define a proposed or established position. The applicable rule determines who may establish it. |
| acceptance condition | What must hold for a receiver to accept a contribution for a named purpose. Check what the applicable rule or agreement calls for and who may accept the contribution. Where a criterion is still to be proposed, trace what could prevent the recipient’s next step and say how to detect it in time (§4.0). Apply the criterion to the evidence for the contribution to determine whether it is met. For a claim of usability, trace what the receiver needs to do with the result and check whether that is possible. The two tests can differ. |
| exception and escalation relation | An obtaining direct relation for returning an unusable result, resolving a conflict, or issuing a decision when ordinary contribution cannot continue. Specify that relation explicitly when designing a possible future. |
| contribution-architecture decision | A decision selecting possible-future organization structures, relation specifications, constraints, and open refinements for later change Work. Use evidence of realization to establish which selected relations obtain. |

### OCE.4:1 - Problem Frame

Organization design often begins with grouping: functions, products, customers, regions, programmes, professions, or platforms. Grouping helps attention, yet the organization contributes through relations that cross those groups. Evidence is supplied and used, decisions are issued and accepted, materials move, services are provided, resources are accessed, and exceptions return.

A contribution-architecture description makes intended relation specifications, any obtaining occurrences, and their receiving decisions visible while distinguishing proposed from actual relations. It may use several structures because activity grouping, decision representation, legal entities, information use, and service provision answer different questions. The design can then state which boundaries should change and which cross-boundary contributions must remain.

### OCE.4:2 - Problem

A target chart can move boxes while preserving the failed contribution path. A topology can give every group a familiar label while leaving the result, receiver, acceptance condition, or exception owner unknown. A generic “interface” can hide that one boundary carries evidence supply, a separate release decision, resource access, provider service, and field information.

The design then cannot guide position definition or realization. Teams infer authority from placement, capability from staffing, and acceptance from handoff. When problems appear, nobody can tell whether the missing element is Work, an assignment, access, an authority relation, a contribution predicate, or evidence that the relation obtains.

### OCE.4:3 - Forces

| Force | Tension |
| --- | --- |
| Specialization | Concentrated knowledge and equipment can improve contribution, while coordination and exception handling can add cost where a contribution crosses the boundary. |
| Stable ownership | Receivers need reliable contribution, while fixed boxes can preserve obsolete Work and authority assumptions. |
| Several structures | One picture is easy to communicate, while contribution, decision, access, service, legal, and Work structures need not coincide. |
| Participant knowledge | Those who perform Work or use its results can expose hidden relations, while participation does not transfer design authority. |
| Provider boundaries | External provision can add capability and scale, while contracts, access, recovery, evidence, and decision authority remain separate. |
| Realization | Designers need a usable possible-future account now; later Work may realize the relations, and observations can support claims that they obtain. |

### OCE.4:4 - Solution

Design from the intended contribution and the relations needed to produce, use, accept, and return results. Select the structures needed to explain or decide the design. Specify proposed crossings and identify the boundaries and conditions that implementation would require. Return the supported description or proposal to its intended recipient. When a choice is requested, make it within your authority or refer it to the decision holder.

A selected concept with an unsettled path from supplier to receiver is enough to start. For a claim that the arrangement operates, each actual contribution, information-use, decision, service, access, material-transfer, or coordination claim needs its own predicate, participants, scope, window, and evidence.

First inspect an existing coordination model, if one is available. A transaction account may already explain who requests a result, who commits to supply it, what is produced and declared ready, and how the receiver accepts or returns it. Reuse what it establishes. For a new exchange, what might keep the recipient from using the result? For an existing one, where does it first fail? Ask which change would secure it with the same specialization boundaries. Could the participants make that change with their present assignments, information, incentives, authority and means? Compare changing the conditions of participation with moving the boundary. Trace each alternative to the decisions it affects for this receiver and for everyone else who relies on the same contribution. Use available evidence and consult the participants where their knowledge could settle a consequential assumption. Carry forward the compatible policy and participant results from `OCE.3`. Section 11 relates this choice to transaction modeling and organization design.

#### OCE.4:4.0 - One bounded first design

*Who needs what, and by when? → What can each participant already count on? → What might keep the contribution from reaching the recipient in usable form or prevent any acceptance that is due? → Can we repair the exchange while keeping the division of work? → What would show that the new arrangement works, including when someone objects?*

Keep the selected concept and established constraints fixed. Take one step in the receiving work. Try it without a delivery or with a break in support. Where it would fail, establish what must reach whom by when, or what must keep working and for how long. Allow for preparation before any request. Work back from the recipient’s use to the checks required, who can perform them and when a defect could still be corrected. Does completion exactly at the limit count? Determine what an objection requires. The parties might need to stop, seek new terms or repair the result under the existing commitment. Where timely repair is promised, allow time for the return, correction and renewed decision. If the required opportunity is missing, reconsider the time or form of supply or find who can authorize a change in the promise.

State who will provide the result on those terms, what each party can decide and which conditions need someone else's agreement. Which other work could lose the same means? If that loss would defeat the proposal, bring the affected work into the comparison. A short agreement or design note can carry the result (§5). Reuse the existing grounds for it. State which decision or work a missing authority or protection condition limits. If the exchange works on those terms, go straight to the evidence needed for use. Develop another division only where the choice still matters.

**Find the change that would restore the exchange.** Trace the first missing act back to its conditions. Could the proposed supplier decline the request? Did someone promise work for which the performer lacks authority, information or time? Could the receiver judge it but lose credit for returning it? Hold specialization fixed. Try securing the missing commitment, shifting an interval, supplying grounds earlier, recognizing the work or preparing a performer. Follow the same case through a refusal or objection. A better reason to act has little effect if the participant still lacks the means.

**Where else could the boundary go?** Take two decisions that need repeated adjustment. Put the work that informs both with one contributor and ask what adjustment this saves. Then try moving only the preparation, leaving a scarce skill shared or a judgement independent. For each division follow the same job to its end. Who now has the grounds to notice an omitted case, including when the supplier reports no exception? Who can contest the result, arrange a correction and obtain a fresh decision before time runs out? Who still owes what on work already accepted? Check what the next job will require if the old contributors cease to practise.

For a consequential transfer, use [C.32.MWA.TR §§4.2–5](../../../sections/09-part-c---kernel-extension-specifications/90-c-32-mwa-tr---choose-what-to-hand-over-and-keep-the-means-to.md#c32mwatr42---what-could-we-notice-without-a-referral) to find which parts can move together. Test the proposed moves together against each required intervention. Where a return of work is promised, include access to current material and the time, rights and capacity to resume a job in progress. Bring back the means to keep, replace or obtain. Specify who will supply them and how to test them in use. If they are unavailable, change the division or return the affected promise to its holder.

Specify what would show that supply, use and any required correction actually occurred. Successful use without a challenge can leave the return untested. Reopen the part of the design that relied on an unsupported condition. Add a structure, alternative or specialist result where it could change that decision.

#### OCE.4:4.1 - Pattern-Use Unfolding

1. **Bind the design question.** Name the organization, intended outside contribution, selected concept, decision subject, authority, horizon, affected Systems, and first receiving use of the result.
2. **Recover the present conditions.** Use OCE.2 for evidence of current Work and relations. Bring the constraints, participants, assumptions and burdens from OCE.3. Which services would have to be created? Which existing arrangements could support them? Identify unavailable or incompatible inputs.
3. **Select structures by question.** Choose contribution, Work, decision, information-use, material-transfer, service, access, coordination, legal-entity, or other structures when they help establish or change the design. Select process, project or case viewpoints for the Method, coordination, state and authority questions they can answer. State each view's subject and whether the views concern the same Work. Keep what is established about the existing arrangement unless new evidence warrants revision. In the proposed arrangement, what would each unit have to supply, decide or keep available for the others, and on what terms? Preserve differences among the selected structures when those differences matter to the decision.
4. **Which units should supply the work?** Take the roles for a way of providing the service (OCE.3 §4.1.1). First try grouping by what practitioners need to share to do their work well. Then group by the decisions they need to adjust together for a product, customer or locality. Where do the groupings differ? Compare direct cooperation across existing units, creating a unit with the necessary means and obtaining a service from outside. Try the divisions in §4.0 on the same use. What burden would move with each boundary?

   Which services could each proposed unit provide together? Who can organize the joint work, commit the unit and direct the use of its people, equipment and funds? Trace each service back through all the units it would need. Who would combine their results, and which decisions must remain independent? If one grouping obstructs the work, try keeping a specialist group intact and sharing only the preparation or the decision that needs adjustment. When membership itself matters, [establish what would make the unit part of this organization](../../../sections/08-part-b---trans-disciplinary-reasoning-cluster/13-b-2-2---test-the-proposed-new-whole-as-a-system.md#b2241---reuse-the-b2-candidate-and-complete-system-recognition). Buying a service can leave control of its provision with the supplier.
5. **Write contribution-relation specifications.** For each dependency across a boundary that affects the decision, state what one system must supply to the other or keep working for it, on what terms and when. For continuing cover, trace the recipient’s work through a delay or handover. Use the first threatened step and the service terms to determine who has to be ready, how early and for how long. Include any action due without a request. Specify what would allow use, acceptance or both as the work calls for. Give the route for exceptions and the evidence required for each claim. Use “interface” only as an orientation label after this content is visible. To say that the arrangement is already in force, check which acts and conditions would make it so under the parties’ terms and what establishes them. To report a delivery, trace what actually reached the recipient. Where participants must negotiate a contribution, distinguish a request, the accepted commitment, production of the result, its declaration and receiving acceptance. Identify who may bind each party now. If the terms allow a later grant of authority to the performer, what secures that grant by the time of action? Check that it has taken effect and still covers the work when used. Use `LDR.2` for the cooperation that obtains agreed terms and `OPS.13` when a promise must be established or changed. If someone seeks to withdraw a request, promise, declaration or acceptance, establish whether the terms permit it, whose assent is needed and what each party may rely on afterwards. When could each party learn that a withdrawal had taken effect? Trace work already due or under way and any further work that could start in reliance on the earlier act. For work already done, check when each party actually learnt of the withdrawal. For each undertaking, check what the withdrawal releases, what must still be supplied or returned and who may dispose of any freed capacity. Check later requests against those answers before promising the same means again. A changed request or lost support alone leaves the question of existing obligations to be settled under the agreed terms.
6. **Use participant knowledge.** Check assumptions about work, burden, accessibility, safety, provider support and service continuity against available evidence. Where further input matters, use a view the relevant participants can examine. State what their contribution supports or changes and any material gap that remains.
7. **Compare whole structures.** Compare how each candidate handles intended contribution, coordination load, decision latency, evidence, scarce capability, resilience, provider dependence, affected Systems, reversibility, and change burden. Keep unlike characteristics separate unless a justified aggregation Method exists. Include retaining the present specialization, with any coordination repair it needs, where that is a credible option. Compare total effort: recovering the existing model, participant inquiry, making the decision, establishing changed relations, maintaining descriptions and handling exceptions. A more detailed model earns its cost only through a decision or receiving use that needs it.
8. **Return the design or make the requested choice.** Return a description or proposal with its scope and conditions to the intended recipient. For a requested selection, use `C.32.PAD`, `C.11` or the applicable domain method. Identify the competent decision holder, the choice and its constraints, any accepted losses or open refinements, and grounds for rejecting alternatives or reopening the decision. Distinguish proposed relations from those in effect.
9. **Return position and paired-architecture questions.** Use `OCE.5` when continuity or eligibility warrants a position question and `OCE.7` when a product or service decision interacts with the organizational boundary. Keep holder, authority, capability, and realization questions with their owners.
10. **Specify realization evidence.** Name which later Work and observations can show that each specified relation obtains, fails, or remains unresolved. Supply design constraints to `OCE.9` without reporting organization capability.
11. **Test the contribution path against the commission.** For an organization concept, follow the promised result through the participating units and establish that the contributions fit together in time, authority and usable form. Check the alternatives the participants can still choose and the conditions that would reopen the design. An explanation of current operation needs grounds for which of those connections actually sustained it. An order to introduce the arrangement continues through the changes and their use in Work.

The steps are a reasoning aid. Existing structures may be repaired, new boundaries may be tried, and participant evidence may reopen an earlier decision at any time.

#### OCE.4:4.2 - Record the Result

| Result position | Required content |
| --- | --- |
| design boundary | Organization, contribution, concept, authority, horizon, first receiver, and affected Systems. |
| selected structures | Structure kind, constituents, occurrence refs when actual, modal structure or relation claims when proposed, declared use, and known losses. |
| specialization decisions | Roles, units and services affected, boundary, reason, expected gain, any transferred burden, retained cross-boundary contribution and any open refinement. |
| contribution-relation specifications | Who would supply what to whom or keep which condition in force for which work, on what terms and over what interval. Include the applicable tests of use and acceptance, how to handle failures and the evidence needed. Refer to an actual instance only on independent grounds. |
| participant knowledge | Relevant evidence or participant contribution, what it supports or changes, and any material missing voice, burden or protection condition. |
| architecture decision | Design proposal or authorized selection, fixed constraints, any accepted losses or rejected alternatives, and the grounds for its stated status. |
| downstream returns | Any position, paired product/service, realization or specialist questions that remain, and the source or holder needed for each. |
| continuation | Realization observations, evidence windows, and what would reopen the decision. |

#### OCE.4:4.3 - What Changes in Practice

Practitioners design the contribution path before finalizing boxes. For each boundary they can explain why it is there and what each side could count on under the design. They can say which commitments have taken effect, which deliveries they have evidence for and which connections they are still proposing. Position, assignment, capability, authority, and provider questions remain available for their own decisions instead of being hidden in the chart.

### OCE.4:5 - Archetypal Grounding -- PumpWorks Contribution Architecture

PumpWorks takes the revised `OC-PW-STREAM-ENABLING` option from OCE.3 into detailed design. It needs weekly evidenced AI-inspection releases alongside protected field service. `PumpWorks-EngineeringOrg` is the organization. Its first proposed Electrical interval is already occupied by service diagnostics. A different qualified interval, recognition of the specialist's cross-group contribution and an available exception route are conditions of this design. The owners can work out its interfaces now.

For that option, specify how each result reaches its intended user, who may accept safety evidence, who may authorize release, who has access to the test rig and model artifacts, and how field observations and provider support reach the group.

| Proposed crossing | Contribution-relation specification | Acceptance, exception, and evidence need |
| --- | --- | --- |
| Electrical → Release Integration | supply compatibility-evidence package for the named configuration | Integration can trace every claimed interface and test; unresolved mismatch returns to Electrical before evidence closure |
| Platform → Release Integration | provide qualified test environment and deployment service | Configuration and availability window match the release candidate; outage opens the fallback environment decision |
| AI provider → PumpWorks Integration | supply versioned model artifact and remote support under named access conditions | Provenance, compatibility, recovery, and access are present; provider supplies neither safety acceptance nor release authority |
| Release Integration → Safety | supply assembled evidence package and unresolved assumptions | Safety can evaluate the named release claim; rejection returns the exact missing or contradicted evidence |
| Safety → Release director | issue an evidence-acceptance result | Acceptance concerns the evidence question; the release director separately issues the release decision |
| Field Service → product and integration teams | provide incident and use-condition information | The report identifies product configuration and service episode; privacy and customer-use gaps return to their owners |

**Try the small design first (§4.0).** PumpWorks first considers a transaction-based repair of the Electrical–Integration exchange. Integration requests evidence for C7; Electrical can accept that request, produce the package and declare it ready; Integration checks the specified receiving conditions and accepts or returns it. This can fix an unclear handoff while keeping the two specializations. A team with an adequate existing model can reuse it without creating another account.

Suppose the parties can agree on a review time. They keep the following terms in a short design note.

> Electrical supplies a configuration-C7 compatibility-evidence package to Integration for Friday's review. Each claimed interface must have a traceable source and test. Integration returns an unsupported claim early enough for Electrical to correct it and Integration to check the correction before evidence closes. The parties must still secure the specialist and rig time for that work. The design decision keeps electrical expertise with Electrical and package assembly with Integration, with the agreed review time. Safety acceptance and release remain separate decisions. A missing source or an unworkable review burden reopens this design. Check supply on the first package. A package without an exception can leave the return path untested.

Would the parties use the return in time? Suppose they report that a prompt mismatch return counts against the reviewer's completion target. Compare revising the recognition policy with moving assembly. The policy owner would have to authorize the revision. Observe the next challenged package to see whether the return, correction and fresh review actually happen in time (§4.1).

For the wider weekly-release decision, however, moving package assembly into Electrical would also change who challenges its claims and who needs the rig and provider support. PumpWorks therefore retains that transaction account and adds the separate decision, access and service questions represented above. It accepts the inquiry and maintenance cost of those additional views because the assembly-location choice cannot be settled from the evidence exchange alone. A competent transaction model extended with the same policy and resource answers would also be sufficient; redrawing its information in an OCE-specific format would add no gain. The design preserves independent Safety acceptance and compares the coordination burden of keeping Integration separate with the burden and conflicts a merger would introduce.

Try moving assembly while leaving the challenge with Integration. Every claim in a package can be traceable even when a newly required interface is missing. Give Integration access to the current configuration and expected interfaces independently of Electrical's list. Suppose review must finish by 16:00, with completion at 16:00 allowed. Returning a discrepancy takes 15 minutes, correction 45 and renewed review 30. With these intervals secured in sequence and no other delay, Integration must identify the omission by 14:30. If the only independent list arrives at 15:00, extra credit for objections cannot save the review. Secure earlier access or move the review. Compare keeping assembly with Integration if that gives it the needed information sooner. If neither design works, refer the deadline or scope to its owner. Check whether Integration can compare the package with the complete list for C7 and flag every missing interface by 14:30. If the same information could reach Integration by then with or without a required interface omitted, repair the information supply first. If timely detection in practice still matters and existing work leaves it uncertain, include an unreported omission in the protected trial without signalling which package to challenge.

Now suppose the product team asks for C8 after Electrical has committed to C7. Under the agreed terms, switching configurations requires fresh approval from both Electrical and Integration. Electrical’s declaration that C7 is ready does not satisfy the C8 request. Integration checks what evidence it would need for C8 beyond what it can reuse from C7, and the affected participants can negotiate a different package and review time through `LDR.2`. Use `OPS.13` to check who can bind each party, whether both have approved the change and when it takes effect. Until then the C7 terms still apply. Check what remains due, allowing for fulfilment or expiry. Keep the evidence that still applies to C7. A proposed new interval still needs rig access and the appropriate safety acceptance. Reconsider other boundaries where the revised burden would affect them.

The proposed arrangement groups recurring release integration while retaining Electrical, Safety, platform, provider and field-service specialization. Send the design of the integration position to `OCE.5`, its holder and access conditions to `OCE.6`, and the product-module and organization boundary question to `OCE.7`. Before promising weekly releases, obtain the replacement specialist interval, protected service coverage, recognized cross-group work and fallback from their owners. If these cannot be supplied, the smaller repair to the Electrical–Integration handoff remains available for comparison. A narrower service promise requires its owner's decision.

The table describes proposed relations. In later realization, use `OCE.9` to compare actual Work and independently evidenced relation occurrences with the design and determine whether a bounded organization-capability increment is supported.

#### OCE.4:5.1 - Transfer Probes

**Which revision can the members adopt?** In a distributed standards association, design how the exact revision reaches each member entitled to vote. If a member acts through a delegate, what is that delegate authorised to decide? Suppose the bylaws reserve adoption to the members’ ballot. The volunteer editor sends the text and its revision to the ballot secretary, who puts that revision to the members. Even if an employer frees the editor’s time, confirm the volunteer’s availability and acceptance. For each decision, check who may make it and which professional rulings the receiving work requires. Where a specialist must decide, establish whether that decision can reach the recipient in time (§4). This proposed exchange would identify the text put to the members. To report actual adoption, establish which revision the ballot approved under the bylaws. Check what reached each member where the rule or the question requires it. A certified result may establish adoption without disclosing individual votes. The benefit of the revision needs further evidence.

### OCE.4:6 - Bias-Annotation

| Recurring bias | Likely drift | Repair |
| --- | --- | --- |
| chart completion | Every required contribution receives a box, so the design appears complete. | Trace direct results to receiving decisions and exception returns. |
| interface bundling | Several unlike relations become one line. | Separate who supplies evidence, who uses it and who may decide. Name each other relevant relationship before using one short label for the whole exchange. |
| symmetry preference | Similar product or customer groups receive identical organization units. | Preserve differences in Work, authority, evidence, capability, provider, and service conditions. |
| informal-relation erasure | Useful observed coordination disappears because policy does not name it. | Preserve the observed relation and decide whether to formalize, support, replace, or stop relying on it. |
| participation-as-approval | A workshop is treated as design authority or adoption. | Record the knowledge contribution and keep authority and realization separate. |
| future-as-current | The selected picture is called the new organization. | Keep possible relations in claim and decision content until direct evidence shows they obtain. |

### OCE.4:7 - Conformance Checklist

- [ ] The organization, contribution, concept, authority, horizon, and first receiving use are explicit.
- [ ] Each selected structure answers a declared question and states its losses.
- [ ] For each proposed boundary, the design explains who would provide each service, which roles and services each unit could support together, what the boundary gains and where the burden moves.
- [ ] The design covers the required response to refusal, an unnoticed omission and a challenge. Transfers preserve the means of each required intervention, including taking work back where promised.
- [ ] Every decision-bearing crossing has a contribution-relation specification stating who must do what for whom, what has to be delivered or maintained on which subject, for how long and on what terms, how to accept or use it, where to return exceptions and what evidence to obtain.
- [ ] A relied-on interface identifies its participants, contribution and receiving use.
- [ ] The design identifies relevant participant knowledge and what it supports, changes or leaves uncertain.
- [ ] Contribution-relation specifications, modal architecture claims, and obtaining relation occurrences remain distinguishable.
- [ ] Position, holder, assignment, capability, authority, product/service, and realization questions are referred to the appropriate source or decision holder where their answers are needed.
- [ ] The description or proposal identifies the relevant boundaries and conditions. Where a decision has been made, its authority, fixed constraints, any accepted losses or open refinements, and grounds for reopening are clear.

### OCE.4:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| “Create product teams and define interfaces.” | Name the contribution and Work basis for each boundary, then specify each proposed relationship the design relies on, including how to accept or use a contribution and return an exception (§4.1, steps 3–5). |
| “One owner per deliverable.” | Recover the result, receiver, acceptance decision, contributing Systems, authority, and exception path; choose an ownership predicate only when it is actually governed. |
| “Put everyone involved in one team.” | Compare the cost of coordinating across boundaries with that of transferring work and preserve scarce capability homes, independent acceptance, providers, and continuing service where they change the decision. |
| “The matrix has two reporting lines.” | State which contribution, decision, authority, access, or coordination relation each line is intended to represent. |
| “The architecture is now implemented.” | Compare actual Work and obtaining relations after change; retain the current item as decision and possible-future description until then. |

### OCE.4:9 - Consequences

The contribution-architecture design becomes inspectable before a chart is finalized. Position design can start from expected contributions, and realization can test independently obtaining relation occurrences against explicit specifications instead of visual conformity.

Examining and maintaining several structures can take time, and an attractive topology can remain undecided when a provider, authority, access, safety, or service condition is missing.

### OCE.4:10 - Rationale

An organization contributes through actual Systems, Work, and direct relation occurrences. Design-time specifications preserve why a proposed boundary exists without asserting that the relation already obtains, so later evidence can show whether the intended architecture was realized.

Several structures are expected. The activity arrangement, decision representation, legal entities, information use, access, and service provision can overlap without becoming one structure. For example, whoever gets the evidence may have no right to decide and no way to reach those who do. Comparing who receives evidence with who holds authority can reveal this risk even when both accounts are accurate.

### OCE.4:11 - SoTA-Echoing

#### OCE.4:11.1 - Current-Line Selection for Contribution Design

Can the parties repair the exchange under the present division of work, or must they change who does what? Compare the methods for the same receiving use and period. In §5 the question is how to get usable evidence to Integration in time for release. Compare the full costs, including investigation, participant time, implementation, exceptions and upkeep of the account.

| Competent answer | What it supplies and when it is sufficient | Choice made here |
| --- | --- | --- |
| A bounded DEMO transaction model, including its BPMN expression | The initiator/executor exchange distinguishes coordination from production and includes rejection and allowable revocation. It can repair the evidence exchange while leaving existing boundaries intact. | **Adopt** the request-to-receiving-result distinctions in step 5, including what each party still owes when a request changes (§5). Reuse an adequate model. **Adapt** its questions into ordinary contribution specifications; a DEMO model and its full transaction semantics are not prerequisites for every OCE design. |
| An organization design using Galbraith's interacting policies | Strategy, structure, information/decision processes, rewards and people policies allow a designer to examine why a boundary and its coordination are or are not supported. A competent use includes lateral relations, rather than stopping at the chart. | **Adopt** the need to examine policy fit in steps 4, 6 and 7. If the problem is an unrewarded or unsupported exchange, changing the relevant policy may be sufficient; another specialization boundary is not automatically the answer. |
| The scoped combination used by OCE.4 | Start with the roles the work requires. Keep a sufficient exchange account where available, then connect only the decision, access, service or other structures that can change the specialization choice. Preserve each result's acceptance and realization conditions. | **Construct** the boundary decision from these answers in steps 4–10, the PumpWorks case and OCE.Application §3. Accept additional inquiry when it prevents a boundary choice from hiding a consequential burden or independent decision. |

The combination is selected for the multi-relation PumpWorks choice, not ranked above the other methods for every use. It costs more than fixing one adequately modeled exchange and does not supply DEMO's formal protocol analysis. That is an accepted trade-off when a small, inspectable decision across unlike relations is needed and a complete formal model would have no receiving use. If an established transaction or policy-design practice already supplies those answers, use its result and stop.

A transaction may complete on time under either division, even when one leaves only the supplier able to detect an omission. In that case add the comparison of retained means in §4.0. [C.32.MWA.TR §4](../../../sections/09-part-c---kernel-extension-specifications/90-c-32-mwa-tr---choose-what-to-hand-over-and-keep-the-means-to.md#c32mwatr4---solution) supplies the test for moving work together. Independent access, spare capacity and practice can cost more than leaving some work with the receiver. Charge them to the alternatives that need them. A mandatory independent judgement still needs its own grounds.

To design a service from the outset, **adapt** the distinction in Anatoly Levenchuk's *Systems Management*, chapter 7, on the concept and design of an organization. OCE.3 §4.1.1 develops the practices and roles. Step 4 here works out their possible realization in units and services. [Worren and Cammelli's grouping experiment](https://link.springer.com/article/10.1007/s41469-025-00189-1) compares grouping by specialization with grouping by interdependence for supplied roles. **Adopt** the comparison. Its coordination cost criterion alone cannot settle which roles we need, who may commit resources or which judgements have to remain independent.

Reopen the choice when the extra structures add no useful grounds, another grouping exposes a missed role or a loss of independence, maintaining separate views produces conflicting commitments, or a simpler account settles the same questions about the boundary and its effects.


#### OCE.4:11.2 - Source Contributions and Boundaries

| Source line | Retained contribution | Use boundary |
| --- | --- | --- |
| Guerreiro and Dietz, [DEMO enhanced BPMN](https://arxiv.org/abs/2410.08215) (2024), §§2 and 4–6 | Serious constructive alternative for coordination: transaction roles, production and receiving acceptance, exceptions and conditional revocation. | The paper develops a modeling construction and illustration. It does not establish comparative effectiveness for PumpWorks; OCE does not import the whole DEMO ontology or claim its protocol guarantees for plain specifications. |
| Galbraith, [Star Model](https://jaygalbraith.com/services/star-model/) and [organization-design practice](https://jaygalbraith.com/services/organization-design/) | Serious policy-design alternative: compare organization options through interacting structure, processes, rewards and people policies for the strategy. | These practitioner explanations support the policy questions, not an empirical ranking or a rule that every design needs all five policies changed. |
| Current FPF `A.22`, `C.30`, `C.30.AD`, `C.32`, and `C.32.PAD` | Selected structures, actual versus modal architecture, candidate synthesis, descriptions, and decisions remain separate. | Use these distinctions to qualify the local design; derive specialization boundaries and contribution content from the organization’s working problem. |
| Joseph and Sengul, [current organization-design review](https://doi.org/10.1177/01492063241271242) | Contemporary organization design uses complementary configuration, control, channelization, and coordination approaches; one representation or feature does not cover the field. | The review organizes research rather than selecting a local organization, relation predicate, or architecture decision. |
| Albert, [organization-structure perspectives](https://doi.org/10.1007/s41469-023-00152-y) | Activity arrangement, decision representation, and legal-entity perspectives can expose different design consequences. | Select the local organization and any additional perspective needed for its design question. |
| Grote et al., [contribution-based engineering role modeling](https://doi.org/10.1109/ISSE65546.2025.11370103) | **Adapt** the comparison of generic role profiles with local processes and participant knowledge. Check the resulting bundles for a missing contribution in the intended use. | The authors report three industrial cases with one clustering method. Test transfer beyond those cases; decide local positions and assignments separately. |
| Fraccaroli, Zaniboni, and Truxillo, [work-design review](https://doi.org/10.1146/annurev-orgpsych-081722-053704) | Work characteristics, technology, diversity, and affected-person outcomes belong in design. | Supply the target organization and authority basis locally, and select a Method suited to its design problem. |
| Schulze-Meeßen and Hamborg, [participatory work-design representations](https://doi.org/10.1016/j.apergo.2023.104012) | Participant-facing representations can improve recognition and design knowledge. | Use representations to elicit design knowledge; test actual relations, authority, capability, and effects with the evidence appropriate to each claim. |

Reopen when representative use exposes a recurring contribution crossing the result cannot express, a serious alternative produces the same decision with less modeling burden, or a direct source changes the specialization or participant action.

### OCE.4:12 - Relations

- `OCE.1` supplies the organization, contribution, authority boundary, and affected-System scope. `OCE.2` supplies current Work and direct-relation evidence. `OCE.3` supplies candidate relation structures, assumptions, participants, and burdens.
- `A.22` governs actual selected structures; `C.30` governs possible-future structure and relation content; `A.6.REL` and the applicable domain predicates govern obtaining direct relation occurrences; `C.32.PAD` governs an architecture decision when that use is current.
- `OCE.5` consumes stable position-design needs. Use `OCE.6` to establish which assignments and enabling relations hold and which require action from their responsible parties. `OCE.7` consumes organization-side structure for paired product-or-service decisions.
- `OCE.9` consumes design constraints and later returns realization evidence. `LDR.1` may consume contribution architecture for leadership-contribution distribution. Use `LDR.2` to negotiate contributions where agreement is needed, and `OPS.13` to establish the status, terms and authority of an operating promise or its proposed change. Their results can refine a crossing while other architecture decisions remain in force.
- Strategy, Corporate Governance, Operations, Administration, Systems Engineering, finance, legal, labor, safety, privacy, and other specialists supply only their available compatible results or qualified direct sources.

### OCE.4:End
