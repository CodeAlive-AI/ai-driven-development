## OPS.5 - Admit Work and Limit Starts

> **Status:** Stable


### OPS.5:0 - Use This When

Use this pattern when you must decide which eligible demand to admit now under the authority and start limits in force. An item can look ready before the conditions for its start are met. Typical cues are “pull the next item”, “approve this case”, “the card is top priority”, “the agent is free”, “the rig has an opening”, or “we already selected it” without a current admission decision, start permission, or explicit start limit.

The first useful result is one bounded admission account:

> For each item we may consider, identify the response at issue, even when no one requested it. Check what we owe, who may admit the work, which limits bind us and what we can weigh when choosing. Check the proposed starts against the limit for this setup and period, counting ongoing work as the rule requires (§4.3). Report which items you admitted, deferred, rejected or returned for a missing decision or fact. For those admitted, state what must be ready before the start and who may start, identifying any points still open. Show which items remain and when or to whom to bring them back.

Recognition asks whether this demand may enter now. Assurance establishes its admission criteria, start permission and effective bound; any later performance or fulfilment claim needs its own evidence.

Do not use OPS.5 to design a queue or buffer policy, identify or exploit the current constraint, size capacity under variability, coordinate interacting structures, or make a whole-service commitment credible. Use a relevant result from `OPS.8`–`OPS.13` or a qualified direct source. When that result is missing, identify the question for its provider. If the current problem is continuing an already admitted case after facts changed, use `OPS.6`. If age, dependency, risk, or consequence may revise priority or an existing commitment, use `OPS.7`.

#### OPS.5:0.1 - Working Distinctions

| Name used here | Meaning |
| --- | --- |
| eligible demand | An identified call for service or other contribution that may be considered for current admission. For an incident or continuing situation, identify the response or readiness at issue (OPS.1 §4.1). Identify the demand claim and the subject it concerns separately. Eligibility makes it a candidate for this decision, not a permitted start. |
| option or request | A possible demand item presented for consideration. Its presence in a list or account creates no right to admission. |
| admission decision | A bounded decision about whether an identified demand item may enter the selected current coordination account under stated criteria, limits, horizon, and authority. |
| admitted item | Eligible demand that has entered under an effective admission rule or decision for the stated configuration and horizon. Admission permits a further start decision under its conditions; it does not establish start or result. |
| deferred item | Demand not admitted now, with the observation, condition, horizon, or changed fact that would make reconsideration useful. |
| rejected item | Demand declined for this operating use, with its reason and any receiving return that another owner can answer. |
| returned item | Demand for which a named missing, stale, unsupported, or externally owned condition prevents this admission decision. |
| start permission | An obtaining permission or authorization for the admitted matter under effective conditions. A comparison or selected answer is not permission unless the deciding System also has and exercises the required authority. |
| explicit-start limit | A stated bound on what may be started now for this operating use. Identify the unit, period and counting rule for this limit. |
| commitment | A promise or obligation with parties, content, conditions, horizon, authority, and status. Admission can rely on or create a bounded commitment only where the relevant authority is present. |
| authorized starter | The System permitted to initiate the admitted Work under the effective conditions. Responsibility, capability, availability, and permission remain separate. |
| Work occurrence | Dated Work whose occurrence is established from performance evidence, independently of the demand-admission decision. Use a card change, approval, plan, invocation or artifact as evidence only for the Work it actually records. |
| residual demand | Every considered or still-relevant demand item not in the admitted set, with enough identity and disposition to avoid hidden starts or silent loss. |
| admission result | The dispositions, reasons, conditions, authority, horizon, starter relations, residual demand, and next review or return that make the admission decision usable. |

### OPS.5:1 - Problem Frame

Continuing operation may receive more apparent demand than it can start under its commitments and operating limits. Requests arrive through customers, incidents, clinical cases, release candidates, providers, planned changes, automated agents, and internal commitments. Each item may be valuable, urgent, visible, or technically ready while still lacking the identity, evidence, permission, access, authority, or explicit-start condition required now.

Decide which demand can enter current operating coordination. Keep the remaining demand visible and distinguish admission from evidence that Work started.

### OPS.5:2 - Problem

Boards and intake systems compress unlike truth states. “Ready”, “selected”, “approved”, “assigned”, and “in progress” become interchangeable labels. A high priority is treated as permission; an available performer as authority; a scheduled slot as capacity; a generated change as started Work; and an admission decision as a fulfilled commitment.

The opposite failure keeps every item nominally open. Nothing is explicitly rejected, deferred, or returned, so the operation accumulates hidden commitments and starts. Practitioners cannot recover which demand was considered, why it did not enter, or what would justify another look.

### OPS.5:3 - Forces

| Force | Tension |
| --- | --- |
| responsiveness versus truthful starts | Delay can harm service, but premature starts create hidden Work, interruption, or unsafe continuation. |
| common intake versus unlike subjects | A shared account aids coordination, but incidents, patients, release candidates, provider changes, and rig requests retain different identities and conditions. |
| comparison versus direct rule | Several live alternatives may need choice, while mandatory or recognition-based conditions should not be converted into an artificial option contest. |
| local limit versus wider policy | One explicit-start bound can close the current decision without claiming a complete queue, capacity, or constraint Method. |
| visibility versus authority | Making demand and evidence visible helps, but neither visibility nor rank grants permission or commitment authority. |
| fast admission versus adequate evidence | A short-horizon answer is useful only if evidence currentness, conditions, and reopen triggers remain explicit. |
| focus versus residual demand | A bounded admitted set reduces active burden, but deferred, rejected, and returned demand must not disappear. |

### OPS.5:4 - Solution

#### OPS.5:4.1 - Recover the inputs needed for admission

Name the deciding operating System, receiving result or commitment, configuration, and horizon. Reuse matching current `OPS.2`, `OPS.3`, and `OPS.4` results when their account of the coordination form, subjects, relations, evidence, permissions, commitments or gaps bears on admission or its grounds. If a needed input is stale, mismatched or missing, use a qualified replacement or say how the gap limits this decision. Other admissions can proceed on independent grounds.

#### OPS.5:4.2 - Name each exact demand item and its proposed use

For every item under consideration, state the demand subject, claimant or source, proposed operating result, relevant commitment, and why admission is current. Keep a request, option, candidate Work item, admitted item, commitment, start permission, and performed Work separate even when one record represents several of them.

#### OPS.5:4.3 - State criteria, non-negotiable conditions, and the explicit-start limit

Record the conditions on which admission depends. Identify the item and what the proposed start must supply. Check its readiness, evidence, permissions, performer and access against that use. Which starts could follow from admitting these items? Apply the specialist conditions, commitments, capacity, resource access and concurrency or start limits to work in progress together with each combination of starts you would leave open. Two jobs admitted now may have to start in turn. If so, what keeps the second from starting too soon, even automatically? Secure the capacity against competing starts and recheck the limits when a start takes effect.

Judge readiness for the proposed consuming operation, not for every eventual use. `OPS.8:4.2` supplies receiver-ready work; `OPS.13:4.2` connects preparation to a promised result. Recover the applicable prerequisites and the evidence or authorized source that can confirm them. Name the start bound's unit, interval and counting rule, including how safe stops and suspended work count. A supplied justified bound can be applied here; deriving its value is a capacity or policy question.

Use the applicable rules and commitments to identify what you cannot trade away. Compare the remaining options on the criteria relevant to the work. Where you lack a necessary finding or authority, identify who can supply it.

#### OPS.5:4.4 - Choose only where a real choice exists

When a direct domain rule, mandatory condition, or recognition branch gives the answer, apply it and record the basis. When several live admissible alternatives genuinely require comparison, form a stable current OptionSet and comparison basis and use `C.11`. If no option works, which condition of admission or start fails (§4.3)? If the comparison is still open, try each start against the work already promised. Which result or deadline could it put at risk? What would settle that doubt? Find who can meet the condition or establish the fact. Can the answer reach the decision maker while the start is still possible? Compare what they could do or justify now and after each possible reply, including no reply. Make or request any required check. Pursue an optional inquiry only if its likely contribution warrants the effort, delay and displaced work (`C.11.DUA` §4.2). State what remains missing and which work it limits.

#### OPS.5:4.5 - Give every item a usable disposition

Return each considered item as:

- **admitted**, with reason, effective conditions and horizon, governing authority, authorized starter where established, and the next review if one is required;
- **deferred**, with the condition, observation, horizon, or changed fact that makes reconsideration useful;
- **rejected**, with the reason and receiving return where another owner can answer the need; or
- **returned**, with the exact missing or externally owned result, what it blocks, safe stop or fallback, and when reconsideration could be useful.

Keep the residual demand visible. Record no start merely because the item is admitted.

#### OPS.5:4.6 - Close the local decision and expose wider returns

State the admitted set and the current limit on starts. Identify any residual demand, its disposition and the conditions for a needed review. For questions of queue order, buffer design, constraints, capacity under variability, interacting structures, whole-service commitments or specialist judgements such as clinical triage, safety acceptance, release, law or finance, use a result qualified for this decision. If a required result is missing, return that question to its owner and identify what can still proceed.

### OPS.5:5 - Archetypal Grounding — Three Admission Replays

#### OPS.5:5.1 - PumpWorks controller service

The following observations and permissions are constructed case inputs. At 09:00, PumpWorks has an established limit of **two active engineering work packages** for the 09:00–11:00 window. The staffing owner has justified this bound from available performers and protected recovery work; OPS.5 applies it without deriving a universal WIP value. A package counts from actual start until completion or a documented safe stop. Waiting demand is not counted as active. T8 is already running with engineer E17 until its expected safe completion at 09:30, so one slot is free.

| Proposed work | Obtaining conditions at 09:00 | Disposition and next action |
| --- | --- | --- |
| I73-D: inspect the captured incident logs | Exact installation and log identity confirmed; engineer E18 available; incident lead authorizes read-only diagnosis until 11:00; local copies and diagnostic procedure ready. | Admit I73-D under the incident-order exception in OPS.2:5.2. E18 starts at 09:05. With T8, there are now two active packages. No live setting change or release is permitted. |
| R42-T9: final laboratory validation | Lab testing is permitted independently of field release, but the signed fixture check is missing and the rig is occupied by T8. | Defer until the fixture check and rig access obtain; recheck at 09:40. An empty active slot alone is insufficient. |
| S19: resolve the safety question | The operating coordinator is not the safety authority. | Return the exact question and supporting material to the safety owner. Release remains blocked pending the safety decision; unrelated permitted diagnosis may continue. |
| P8-P: provider preparation | Inputs and permission exist, but it competes for E18; the resource owner confirms an afternoon review can preserve its existing obligation. | Defer to 13:00 rather than silently remove it from demand. Reopen earlier if that obligation or E18's availability changes. |

At 09:25 E18 safely completes the bounded log inspection, as developed in OPS.6:5.1. One active slot is freed, but the incident case is not resolved. At 09:30 T8 completes. At 09:40 the fixture owner supplies the missing signed check; the rig owner and E17 confirm access, and the coordinator admits R42-T9. E17 starts its permitted laboratory procedure. This is a new bounded admission, not permission for field release.

At 09:50 the field contact becomes unavailable. The next live I73 verification is returned for restored access and matching permission rather than being counted as started. R42-T9's independent lab permission and fixture evidence still hold, so that Work continues. The admission return records the permitted starts separately from the supplied observations of actual starts, with the active count at each time, the still-open S19 and I73 returns, and P8-P's afternoon reconsideration. `OPS.7:5.1` shows the resulting promise decision.

#### OPS.5:5.2 - Public-hospital emergency-care operation

The clinical service has already set priority for a patient. A bed appears free on the board. Check whether it is available to this case for the work due now and who can allocate it. A decision about allocating it leaves clinical decisions with the clinical service.

If a required condition is missing, such as consent, clinical evidence, competence, a medical safety judgement, privacy protection or statutory permission, the result names that blocker and its owner. Operations neither supplies treatment authority nor overrides clinical judgement. Return the disposition the case warrants under the rule. An authorized admission, a deferral for lack of an available slot or a justified refusal can each settle the admission question. Request a missing specialist result when that result could change the disposition or is separately required.

#### OPS.5:5.3 - AI-assisted software operation

Two proposed checks need the same exclusive test environment. The service may admit both but permits only one to run at a time. Establish which check may start and what releases the environment for the other.

A model score, available agent, free context window, generated patch, or scheduled episode does not by itself establish admission, permission, performed Work, or release. The result admits only the exact bounded Work whose identity, conditions, evidence, access, authority, and start limit obtain; it identifies deferred and returned items with their conditions for reconsideration, and gives the grounds for any rejection. Security, software assurance, provider capability, agenthood, and release authorization remain direct specialist returns.

### OPS.5:6 - Bias-Annotation

| Bias or pressure | How it distorts admission | Countermeasure |
| --- | --- | --- |
| visibility and rank bias | The top visible item appears authorized and ready. | Test identity, evidence, permission, authority, and start conditions separately. |
| sunk-commitment pressure | Earlier planning or public promise is used to force admission. | Recover the actual commitment parties, conditions, authority, and current status. |
| utilization pressure | Every available person, rig, tool, or model is filled immediately. | State the bounded receiving result and explicit-start limit; preserve deliberate non-start. |
| automation bias | A model recommendation or generated artifact is treated as admission or Work. | Identify the admission decision and any authorized starter. For a claim of performed Work or a later result, check the evidence for that claim. |
| urgency leakage | Age or consequence language becomes automatic admission order. | Leave priority and commitment revision to `OPS.7`; use only the current admission criteria here. |
| silent-rejection pressure | Deferred or rejected demand disappears from the account. | Preserve identity, disposition, reason, retry or return, and residual demand. |
| source-school anchoring | A familiar board, backlog, buffer, or WIP rule supplies the whole Method. | Adopt only the bounded mechanism that helps establish the decision or its conditions and keep its limits explicit. |

### OPS.5:7 - Conformance Checklist

- [ ] The exact operating System, receiving result or commitment, configuration, and horizon are named.
- [ ] Every considered demand item has an identity and proposed receiving use.
- [ ] Matching `OPS.2`, `OPS.3`, and `OPS.4` inputs are reused when current and relevant to admission or its grounds.
- [ ] Admission criteria and non-negotiable conditions include relevant evidence, authority, permissions, access, specialist returns, and currentness.
- [ ] The explicit-start limit is bounded to this use and is not presented as a universal queue, capacity, or constraint policy.
- [ ] `C.11` is used only for several real live alternatives on a stable comparison basis.
- [ ] Every item is admitted, deferred, rejected, or returned with reason, conditions, horizon, and any review or return required by that disposition.
- [ ] The authorized starter is named only where that relation is established.
- [ ] Residual demand remains visible.
- [ ] Admission is not claimed as started or completed Work.
- [ ] Wider Operations and specialist questions return to their direct owners.

### OPS.5:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure | Repair |
| --- | --- | --- |
| top card means start | Rank substitutes for authority and permission. | Record admission, permission, starter, and start conditions separately. |
| everything is “in progress” | Hidden starts erase residual demand and overload the operation. | Apply an explicit-start limit and give every item a disposition. |
| availability implies capacity | A free slot, worker, rig, tool, or model is treated as a complete capability and access result. | Recover the exact performer, resource relation, capability, permission, and configuration. |
| choose-first option set | An artificial score replaces mandatory conditions or direct rules. | Use the direct branch; compare only genuine admissible alternatives. |
| admission by artifact | Ticket creation, assignment, plan, model output, or code generation becomes “Work started”. | Identify the Work in question. The accepted registration can be the commissioned act. To say a later operation started, establish that start and apply any independent check the undertaking requires. For a prospective start, establish the applicable admission and permission. |
| rejection without return | Demand silently disappears or repeatedly re-enters. | Keep the reason, residual identity, owner, and retry condition. |
| local rule claims the system | One start limit becomes a universal WIP, queue, capacity, or constraint Method. | Bound the result and return wider policy questions. |

### OPS.5:9 - Consequences

The operation gains a usable distinction between demand and current starts. Participants can see what entered, what did not, why, under whose authority, for which horizon, and what should be reviewed. Hidden starts and silent residual demand become easier to challenge.

The cost is explicit identity, evidence, conditions, authority, and disposition work. Some demand remains visibly deferred or returned rather than cosmetically “active”.

### OPS.5:10 - Rationale

Admission is valuable because it protects the boundary between possible demand and authorized current Work. Combining it with queue design, performed Work, or service assurance would make a locally usable decision depend on much wider results and would hide exactly where permission and evidence are needed.

The four dispositions prevent the false binary “start or lose”. Direct rules remain direct, genuine alternatives can be compared, and residual demand stays available for reconsideration or specialist return. The pattern therefore closes the smallest decision that lets a continuing operation limit starts while leaving unresolved queue, constraint, capacity, interacting-structure, and whole-service questions for their own decisions.

### OPS.5:11 - SoTA-Echoing

Which demand can we admit now, what else must hold before a start and what happens to the rest? The serious comparator is competent policy-governed pull. The [Kanban Guide 2025.5](https://kanbanguides.org/the-kanban-guide/2025.5/) already provides explicit workflow policies and active-work control; TameFlow's preparation account adds useful-package readiness and distinguishes optional from committed demand. OPS adopts these contributions.

Try the current policy where two proposed actions need different permissions, or several admitted jobs cannot start together. Can participants tell what each may start, which condition is missing and who can supply it (§§4.3–4.6)? Apply both approaches to §5.1. Using a capable pull policy, the coordinator can identify the free slot, preserve the WIP bound and admit I73-D under the authorized exception. E18 then starts the work. The possible residual is narrower: the fixture readiness required for R42-T9 differs from the safety decision required for release, and the operating coordinator cannot manufacture the latter. Sections 4.3–4.6 distinguish those consuming uses, apply the existing bound and return S19 to its owner while retaining permissible work. If the incumbent's policies and records already do this, they are the adequate admission arrangement.

The addition costs a check of current prerequisites and permission, an exact return for a missing condition, and follow-up on deferred demand. Where eligibility rarely changes and one authority already covers the operation, a separate per-item OPS form costs more without altering starts. Reuse the existing policy and item record; do not duplicate its queue history. Where multiple authorities or prerequisites differ by action, that bounded work can prevent a ready-looking item from acquiring a permission it lacks.

FPF `C.11` supplies comparison among genuine admissible alternatives; it neither sets the bound nor grants permission. Reinertsen's historical queue and economic mechanisms inform policy questions returned to OPS.8–OPS.10. No universal WIP value, service guarantee or proof of completed Work is imported. Reopen when the unit or counting rule, readiness, authority or protected capacity changes, or when the incumbent supplies the same dispositions with less total work.

### OPS.5:12 - Relations

- Use the coordination form selected through `OPS.2` when admission or its grounds depend on that form. `OPS.3` supplies exact operating subjects and direct relations. `OPS.4` supplies current claims, evidence, permissions, commitments, uncertainty, and gaps. None of those results admits demand by itself.
- `C.11` governs comparison only when several live admissible alternatives require choice. `A.10` governs evidence reliance; `A.15.8` governs performance-configuration and recovery questions when they become the actual blocker.
- `OPS.6` consumes the applicable admission and independently supported current permission for the same matter and conditions; an admission account may carry both results.
- `OPS.7` separately governs current priority or bounded commitment revision. `OPS.8`–`OPS.13` retain queue, buffer, constraint, capacity, interacting-structure, and wider commitment questions.
- Clinical, safety, legal, privacy, security, finance, product release, capability, and other specialist practices retain their subjects, evidence, permission, authority, and conclusions.
- Practitioners may enter OPS.5 directly when matching current inputs already exist, repeat it as demand changes, or stop after its result.

### OPS.5:End
