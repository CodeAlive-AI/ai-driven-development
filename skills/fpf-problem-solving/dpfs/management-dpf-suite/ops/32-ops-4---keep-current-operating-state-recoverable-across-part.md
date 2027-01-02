## OPS.4 - Keep Current Operating State Recoverable Across Participants

> **Status:** Stable


### OPS.4:0 - Use This When

Use this pattern when participants must coordinate continuing Work but act from stale, partial, conflicting, differently authorized, or differently grained accounts of the same operating subjects. Typical cues are “we need one source of truth”, a control room with no claim provenance, a board that hides field state, a case handoff that loses the next decision, or a dashboard whose users cannot tell what they may change.

Take one decision a participant must make. Establish which jobs and commitments it concerns and which claims they can rely on, for what period and on what evidence (§4.1). Preserve any consequential disagreement. Identify what is missing, who can check or decide, what may proceed and what would require an update (§5.1).

Participants can coordinate from different screens and can retain a material disagreement. Each needs the subjects, claims, evidence, permissions and next decisions relevant to its Work.

Recognition is cheap: enter when a participant cannot resume, decide, or explain a material disagreement from the maintained account. Assurance is claim-specific: world state, evidence, authority, permission, Work, safety, stability, causal effect, and release or acceptance decisions keep their own governing patterns.

Do not use OPS.4 to build a generic dashboard, mandate transparency, create one shared mental model, replace specialist records, or declare state true because it is visible. If the current problem is a Work-performance configuration or recovery dependency after interruption or support loss, use `A.15.8` for that general question and keep the operation-specific state and commitments here.

#### OPS.4:0.1 - Working Distinctions

| Name used here | Meaning |
| --- | --- |
| current operating account | A participant-usable set of qualified claims tied to exact operating subjects, commitments, evidence, permissions, decisions, and refresh conditions. It is neither the operating System nor a universal database. |
| subject-state claim | A claim about one subject or relation at a stated time or horizon, with the scheme, conditions, provenance and uncertainty needed to use it; authority is a separate condition where the claim or action depends on it. |
| currentness | The condition under which a claim remains usable for a named decision and horizon. Recent timestamps alone do not establish it. |
| provenance | The source, observation, transformation, record, and responsibility facts needed to judge the claim's receiving use. Provenance does not make the claim true by itself. |
| uncertainty | Missing, estimated, conflicting, stale, or bounded information that could change a decision, a claim the participants need to support or the conditions for relying on it. |
| disagreement | Two or more recoverable claims, interpretations, or decisions that cannot yet be used as one result. Visibility of disagreement is compatible with aligned attention. |
| permission and change authority | Separately supported relations governing who may read, write, approve, hold, release, or otherwise use account content. Visibility, responsibility, assignment, and capability imply none of one another. |
| next decision or permissible Work | The decision or Work option currently enabled, blocked, or awaiting a named condition. The account does not perform or authorize it by display. |
| participant view | A use-bounded representation of selected account claims for one participant action. Several views may coexist when subject and claim correspondence remain recoverable. |
| control representation | A view, loop diagram, dashboard, or control-room display representing selected control structures, relations, rates, or account claims. It establishes none of those facts by appearance. |
| attention-maintenance result | A usable current account and the views its participants need, with material gaps, update conditions and next decisions identified where applicable. |

### OPS.4:1 - Problem Frame

Continuing operation needs a present account because the operation outlives one meeting, screen, shift, or model session. Claims arrive at different rates from field observations, cases, tests, providers, plans, queues, and specialist decisions. Different participants need different slices and hold different authority.

Participants can coordinate when they can relate claims, evidence and permissions to the same subjects and recover what each decision requires. Preserve a material disagreement and its grounds wherever the participants’ accounts differ.

### OPS.4:2 - Problem

Visibility without claim discipline amplifies error. A fresh dashboard can repeat stale field state, a green board can hide an unresolved service commitment, and an integrated twin can merge observations with predictions and planned states. Participants appear aligned until a decision exposes different referents, time horizons, or authority.

The opposite failure stores every record and overwhelms users. Important gaps, conflicts, and expiry conditions disappear in detail, so participants may have to reconstruct the state from memory or information unavailable to the next shift.

### OPS.4:3 - Forces

| Force | Tension |
| --- | --- |
| Speed | Participants need a quick current view, while rushed aggregation can erase provenance and uncertainty. |
| Planning ahead and revising | A long booking may need immediate revision. A fresh observation can arrive too late to change even the next assignment. |
| Several participants | Participants need different views and permissions, while divergence can hide conflicting claims. |
| Continuing Work | Handoffs and interruptions require recoverability, while an account cannot guarantee capability or performance. |
| Disagreement | Teams want one answer, while preserving a qualified conflict can be safer than premature consensus. |
| Representation | Dashboards and control rooms improve attention, while appearance can be mistaken for state, authority, or proof. |

### OPS.4:4 - Solution

Maintain the account each participant needs for the decision at hand. Identify what each claim is about, its scope and the grounds for acting on it. Recover individual commitments, permissions, uncertainties, disagreements and refresh conditions wherever these affect the work. Several views can serve different participants when the correspondences required between them are clear.

#### OPS.4:4.1 - Pattern-Use Unfolding

1. **Name participants and decisions.** State who must resume, coordinate, hold, release, escalate, or perform next Work; name the horizon and useful stop for each action.
2. **Identify the operating subjects the decision concerns.** Use OPS.3 to establish what a row, file, queue position or diagram represents. For a decision about the whole, check which population the summary covers and how it was formed. For a decision about one member, check whether the relevant identity and position are recoverable. Equip each participant for the work assigned to them.
3. **Select claims that matter to the receiving work.** For each subject or commitment, state the claim, its effective scheme, conditions, time or horizon, and what decision or conclusion depends on it.
4. **Attach evidence and provenance.** Preserve the source and support needed for the claim and receiving use, including the observation or result, carrier, transformation, version, reach and uncertainty where they affect reliance. Reuse that basis from the current account. Keep prediction, plan, observation and decision claims distinct.
5. **Show material disagreements and gaps.** Where claims conflict, preserve their grounds and what they mean for each affected decision or conclusion. Identify any missing observation or specialist result, stale evidence or uncertainty about authority that limits what participants can do or substantiate.
6. **Recover applicable permissions and authority.** For a restricted access, account change or operating decision, establish who may act, on what and under which conditions. Preserve the existing basis when current. Keep assignment, capability, responsibility, permission and authority separate. A factual observation can support a state claim without itself granting permission to alter that state or a commitment.
7. **State next decisions and permissible Work.** Name what is enabled, blocked, awaiting evidence, or returned to a specialist; include the condition and participant that can advance it.
8. **Use a suitable view for each participant.** Combine the display with what else the participant can obtain and use in time. Can they recover the conclusion and grounds they need? When one response must cover all the cases still possible, find a permitted one that works throughout. Consider a justified hold if allowed (OPS.23 §4). If a required distinction is lost, trace it to a usable source or change the arrangement. Keep an adequate view. Preserve subject identity and the correspondence between claims. Show omissions and conflicts and provide a way back to the owning account. Several views can serve together.
9. **Qualify a selected control view.** Relate its depicted observation and intervention to the actual participants, evidence and authority. Obtain stronger control claims, such as stability or rate adequacy, from their direct analysis; the picture cannot supply them.
10. **Assess interruption and handoff when they matter to the work.** Use `A.15.8` for the general Work or WorkPlan performance-configuration question. Work back from the question the successor must answer and the next permitted action or stop. Trace each required claim, its evidence, any conflict, permission and update to a source the successor can reach in time. Then reconstruct the decision from those sources and the rules the successor can use, without the previous shift’s private knowledge. If the successor cannot reach a required finding or find a permitted response that works throughout the cases still possible, what could the earlier shift have supplied? Try the decision with that information. Repair a loss in the handoff. If the obstacle persists even with the full account, locate the missing observation, authority, time or means in the operation itself. For actual performance, use existing evidence first. Arrange a representative handoff if it could settle a remaining question about performance or the handoff itself is due.
11. **Keep the account current for its use.** Identify the source or event that changes a relied-on claim and how affected participants will receive the update. Specify cadence, expiry, supersession or conflict handling where the claim or its use requires them. Reopen only the affected claim, view or decision.

#### OPS.4:4.2 - Maintain the Usable Account

Reuse existing specialist records and participant views. Keep the content below to the extent needed for the selected decisions, access conditions and continuing use.

| Result position | Content for the receiving use |
| --- | --- |
| use boundary | Participants, actions or decisions, horizons, first useful result, and truthful stops. |
| subjects and commitments | Exact OPS.3 subjects and direct relations; commitment parties, content, conditions, status, and authority. |
| current claims | Claim content, effective scheme, time/horizon, conditions, uncertainty, and receiving action. |
| evidence and provenance | Sources, observations/results, carriers, transformations, versions, reach and any missing evidence. |
| permissions and authority | Applicable access, account-change and operating-decision relations, with their scope and basis. |
| disagreement and gaps | Any conflicting or missing claims, the decisions or conclusions they limit, and the specialist results or separate interpretations needed. |
| next decisions and Work | Enabled, blocked, awaiting, or returned actions; required condition and responsible participant. |
| participant views | Selected claims, subject correspondence, explicit scope of omitted material, conflict cues, return route, and access limits. |
| refresh and recovery | Update or expiry conditions, handoff/recovery observation when current, and smallest reopen rule. |

#### OPS.4:4.3 - What Changes in Practice

Each participant can recover the subjects, claims, evidence, permissions and next action needed for its decision. If participants disagree or a fact is missing, the account shows which action or conclusion that limits. A change to a record can then be distinguished from a change to the state it describes.

### OPS.4:5 - Archetypal Grounding — PumpWorks Current Operating Account

The weekly release decision uses a small account rather than one status board:

| Account claim | Evidence, uncertainty, and authority | Next decision or Work |
| --- | --- | --- |
| `FieldIncident-I73` may affect controller behavior at `FieldPumpInstallation-P4`. | Field-engineer report and telemetry record are current to different times; lab reproduction is absent; service-impact extent is disputed. Field service may update observations but cannot accept product safety. | Continue bounded diagnosis, obtain lab evidence, and keep release effect unresolved. |
| `ReleaseCandidate-R42` passed tests `T1–T8`; `T9` remains blocked by rig access. | Signed test results identify candidate and fixture versions; the test-rig booking is current but does not prove a completed test. Release authority remains separate. | Await exact rig access and `T9`; no release from card status. |
| `SafetyQuestion-S19` has no current specialist decision. | The issue record contains a question and evidence request, not a safety verdict. Only the named safety authority can return the needed result. | Hold the affected release use or narrow its scope under the current authority rule. |
| `ProviderChange-P8` changes model-artifact access after the current window. | Contract and technical-access records disagree on effective date. | Resolve the access relation or choose the supported incumbent route. |
| Weekly evidenced-release commitment is at risk. | Incident, test, provider, and release claims have different horizons and authority. The account displays the relation without collapsing them into one status. | Release, hold, rollback, narrow, or renegotiate only through the corresponding authority and evidence. |

The product-side control view separately represents `FieldTelemetryObserver-O4`, `DeployedController-C17`, plant `FieldPumpInstallation-P4`, `FieldModeSupervisor-S1`, and their direct relations where supported. The operating-supervision view represents reports from `PumpWorks-ControlServiceOps` and constraints returned by `ReleaseSupervisorTeam-S2`. For a change of shift, which rig hours are already promised, which instructions can still be acted on and when can the new decision take effect? Give the next dispatcher the basis and timing of each claim. An unreported booking and a planned booking that never took effect call for different actions.

For a shift or model-session handoff, identify which decisions the next participant inherits. For each, recover the question, the claims it depends on, evidence versions, unresolved conflicts, permissions, next permissible Work, and stop. If recovery requires private memory or an unrecorded chat, `A.15.8` returns the exact missing carrier, update/use relation, cue, or support condition. OPS.4 then repairs the operation-specific account claim or view.

Under a rule based on queue length, the opening count can settle whether to open a desk. The clerk calling the next person needs the order and identity as well (§4.1).

Reopen only the affected claim when new telemetry arrives, `T9` completes, safety authority returns a decision, provider access changes, a commitment is renegotiated, or a participant view can no longer support its action.

#### OPS.4:5.1 - Recover after a late observation

At 10:10 a participant receives a field report observed at 09:00. Its stated currentness window ended at 10:00. It cannot displace a 10:05 observation by arriving later. Suppose that observation covers the installation but omits the required operating mode. The incident lead keeps the report as evidence about 09:00, marks the present field condition unknown where no current observation exists, and asks the field owner for a refresh. T1–T8's laboratory evidence remains valid for its separate tested configuration and claim.

The next coordinator cannot open the raw field source. The handoff therefore includes the qualified claim, observation and receipt times, the source owner's reachable confirmation route and the unverified present condition. The receiver acknowledges that the live-field decision is blocked; read access to the shared document does not resolve it. If the maintained incident document already carries these facts and this handoff, it is the OPS.4 account—no parallel register is required.

### OPS.4:6 - Bias-Annotation

| Recurring bias | Likely drift | Repair |
| --- | --- | --- |
| single-source-of-truth bias | One database or screen is treated as the world and final authority. | Preserve exact claims, provenance, conflicts, permissions, and receiving decisions. |
| visibility-as-alignment bias | Everyone can see the board, so coordination is assumed. | Use each participant’s sources and permissions to derive the next action or stop. Could a disagreement that changes it disappear from that account (§4.1, steps 8–10)? |
| consensus bias | Conflicting qualified claims are forced into one status. | Keep disagreement explicit with evidence reach and resolution condition. |
| freshness bias | The newest timestamp is assumed current for every horizon. | State claim-specific currentness and expiry for the receiving use. |
| access-authority bias | The ability to edit or view is treated as authority to decide. | Recover permission and decision authority separately. |
| representation-as-control bias | A loop or control room is treated as feedback closure or operating Method. | Recover actual relations and keep view, account, rates, and stronger claims distinct. |
| memory-repair bias | People or models are told to remember more after handoff failure. | Use A.15.8 to recover the missing state, carrier, update/use relation, cue, or support condition. |

### OPS.4:7 - Conformance Checklist

- [ ] The account begins from named participants, decisions/actions, horizons, and useful stops.
- [ ] Each relied-on view identifies the subject and meaning of its claims. For a claim about a whole, its population, time and construction support the conclusion. Individual subjects, commitments and relations are recoverable by those whose decisions depend on them.
- [ ] Each current claim states content, scheme, time/horizon, conditions, evidence/provenance, uncertainty, and receiving action.
- [ ] Observation, prediction, plan, record, decision, and world-state claims remain distinct.
- [ ] Disagreements, missing observations, stale evidence, and specialist returns remain visible with the decisions or conclusions they limit.
- [ ] Read, write, annotate, accept, hold, release, responsibility, capability, and authority relations are not inferred from one another.
- [ ] Next decisions and permissible Work name their enabling or blocking conditions.
- [ ] Participant views preserve subject and claim correspondence, make omitted scope and claim conflicts visible, and provide a return to the owning account.
- [ ] Any selected control view returns to the actual observation/intervention relations and to the direct support for its stronger claims.
- [ ] Participants can recover updates that affect their use; applicable expiry, supersession, conflict and recovery conditions are retained.

### OPS.4:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| “Build one dashboard for everyone.” | Start from participant actions and select claims and views for each, with correspondence and return. |
| “Green means done.” | Recover the subject state, commitment, evidence, acceptance or fulfilment result, and authority. |
| “Latest update wins.” | Apply claim-specific currentness, source reach, conflict, and supersession rules. |
| “Make everyone agree.” | Preserve qualified disagreement and name the evidence or authority needed for resolution. |
| “If it is editable, the team owns it.” | Separate access, permission, responsibility, assignment, and decision authority. |
| “The control room closes the loop.” | Trace a report to the decision it informed and the instruction back to the work. Check how often each can change. The display shows only what it was set up to report. |
| “The handoff failed because attention was low.” | Reconstruct the next decision from what the recipient could obtain and use in time at that handoff (§4.1, step 10). Check what changed, where the update went, what would alert the recipient and whether they could act or know when to stop. |

### OPS.4:9 - Consequences

An accessible, current account lets the next participant recover the state of the work and the conditions for proceeding across shifts, tools, teams or interruptions. A participant can identify a permitted next action or report the specific condition that still blocks it. Different views can preserve the same subject identity and any material disagreement.

The cost is explicit provenance, permission, conflict, and refresh maintenance. Some attractive dashboards become secondary because they cannot preserve the claim and authority distinctions needed by the decision.

### OPS.4:10 - Rationale

Shared attention is an operating achievement when participants can coordinate from qualified claims about the same subjects and commitments. Seeing the same display is insufficient if the next participant cannot recover the meaning of a claim or its authority. Where claims disagree, both can still be available for the decision. A small decision-specific account preserves the distinction, while FPF continues to govern epistemes, evidence, Work-performance recovery, structures, and control claims.

### OPS.4:11 - SoTA-Echoing

The question is whether the next participant can act from a current, qualified operating account. A competent incumbent is SRE incident practice with separated responsibilities, a maintained live incident document, communications and an acknowledged handoff. [Google SRE, “Managing Incidents”](https://sre.google/sre-book/managing-incidents/) develops those mechanisms, including a usable document when the affected service cannot host it. OPS adopts this arrangement.

Try recovering the next decision, its grounds and the authority to act with the access the next participant will actually have (§4.1, step 10). At PumpWorks (§5.1), a good incident document can already identify I73, its commander, current actions and next handoff. To support this handoff it must also distinguish field-observation time from receipt time, laboratory evidence from current installation state, and release authority from document access. Sections 4.1–4.3 ask for those distinctions where a recipient’s action or what the recipient can justify depends on them. The residual in section 5.1 is concrete: an expired field claim cannot supply the current evidence required for a live intervention, yet the laboratory results remain usable. A receiver lacking raw-source access needs an effective confirmation or an explicit blocker, not a second copy labelled current.

The extra work is qualifying the claims the recipient needs, maintaining their different expiry conditions, and checking how each recipient could recover them in time (§4.1, step 10). Frequent rechecking can itself consume scarce attention and delay response. Keep the account current and pass on what each participant needs to act and justify the result. Preserve required handoffs and checks. Among adequate arrangements prefer one that costs participants less. State what remains unknown and reuse existing documents and roles where they suffice. If those provisions already exist, adding an OPS template would be pure maintenance burden.

FPF `C.2.1`, `A.15.8`, `A.10` and `C.27.TA` supply account, recovery, evidence and temporal distinctions. [OCEL](https://www.ocel-standard.org/specification/overview/) and object-centric methods help retain different event-object histories, but the use of a log for a current-state claim depends on its meaning, coverage and time. Control relations matter only for an actual observation-and-intervention question. DORA and agent-runtime sources remain bounded software-use comparisons, not a general theory of attention. Reopen this selection when a stronger existing account gives the same recoverable decisions more cheaply, or a failed handoff exposes an omitted claim, permission or source-access condition.

### OPS.4:12 - Relations

- `OPS.3` can supply identified subjects, relations, records, state claims and provenance, with any relevant conflicts, permissions or gaps. `OPS.2` supplies selected participant and control views plus correspondence obligations.
- `C.2.1` governs the claim-bearing account episteme; `A.10` governs evidence reliance; `A.15.8` governs the general Work/WorkPlan performance-configuration and recovery question.
- `C.30.LCA`, `B.2.5`, `C.27.TA`, `C.27`, and `A.3.3` govern the conditional control structure, relation, and rate/dynamics claims. OPS.4 retains operation-specific commitments, state, intervention, authority/evidence, and consequences.
- `OPS.5` later consumes current eligible demand, commitments, and uncertainty for admission. `OPS.6` consumes case state and permissible next Work. `OPS.15` and `OPS.18` remain separate inspectability and operating quality/reliability decisions.
- Security, privacy, law, safety, medicine, product engineering, finance, governance, and other specialists retain their evidence, permission, authority, and decision results.

### OPS.4:End
