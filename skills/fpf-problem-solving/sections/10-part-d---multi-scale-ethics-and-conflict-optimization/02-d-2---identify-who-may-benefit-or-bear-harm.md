## D.2 - Identify Who May Benefit or Bear Harm

> **Type:** D-family ethical entry pattern
> **Status:** Stable


**Use this when.** You need to find out who could benefit, face a new cost or risk, lose access, take on work or become responsible because of a change. Include people who never use the service. The parties can be parts of one system, members of overlapping groups or users affected through a shared service.

**Not this pattern when.** If only the value frame is missing, use `D.1`. If `D.3` has already described the conflict, use that result. If the conflict has to be mediated or used in a decision, use `D.4`. If the concern is bias, fairness, impact audit, causal-fairness audit consumption, or ethical assurance, use `D.5`. To reconsider the undertaking itself and the terms of taking part, use `D.6`.

**What goes wrong if missed.** A team sees the improvement it sought and recommends the change while somebody else loses access, takes on work or bears a new risk.

**What this buys.** Identify who or what may bear a consequence, explain how the action could reach them and identify any ethical question still open.

### D.2:1 - Problem Frame

A gain for the party making a change raises a further question: who bears its other effects, and through what connection? An organization can save work by moving it to its members. A project can meet its target while people outside the project lose access to a service. A standard can improve coordination for some users while excluding a device on which others rely. To identify the affected parties in each case, follow the transfer of work, the change in access or the new compatibility requirement.

Identify the scale of composition when the concern depends on what a constituent does within an identified whole. Two groups can share members, or rely on the same service, without either group being a constituent of the other. Identify the relation that carries the effect. Someone can bear a consequence without taking part in the decision.

### D.2:1.0 - Problem

A change can benefit one affected entity while imposing harm, exclusion or risk elsewhere, or change who is responsible for its consequences. The failure is to infer ethical sufficiency from the local gain without examining consequences for others. When responsibility matters, state its basis; a kind or assignment does not by itself establish that responsibility. Use `E.10.ROLE` when role wording leaves the relevant object or relation unclear.

### D.2:1.1 - Forces

| Force | Tension |
| --- | --- |
| A local benefit can impose costs elsewhere | A change can improve one declared scope while imposing cost, risk, or exclusion elsewhere. |
| Finding the affected parties | Identify the relevant composition, membership or exposure in the situation and the conditions assumed in the claim. |
| Affected entities and their descriptions | Identify the affected entity, whether a system or an episteme such as a standard, and explain whose use or interests make the change an ethical concern. |
| Early recognition vs. premature mediation | Trace the possible effects first. If claims conflict, use D.3 to describe the tension and D.4 to compare responses. |
| Ethical concern vs. architecture residual | Cross-scope residuals can be architectural, ethical, or both; choose the method for the question that needs answering. |

### D.2:2 - Solution

What would change, and for whom? Start from the action or arrangement and any benefit it promises. Use an existing account if it identifies the affected parties and explains the consequences that matter here. Otherwise trace the changes in work, use or dependency to the entities that may experience their effects. Say which connections already exist, which the proposal would create, and which effects are observed or predicted. If you cannot tell who might experience an effect or how it would reach them, use `A.1.CSD` to investigate and state what remains unknown.

**Whose loss might look like success?** Start with what improved for one constituent. Follow what it now takes from, contributes to or stops others contributing to the whole. Find what the whole makes possible or easier for that constituent. Trace the help to its providers and other users. Compare what they could supply and receive if the same choice were repeated or made by others. Start also from an improvement for the whole. Find who would have to sustain it. Who might have to leave or lose an option even if the workload stayed the same? For a service, compare who could use it before and after the change, including those who can no longer get in or no longer have a way to report a problem (A.1.CSD §4.1). Their absence can make the reported result look better. Identify a possible loss as such until its occurrence is supported.

Connect each material consequence to the party or entity affected, the value premise that makes it matter and the conditions under which the change could produce it. If the claim concerns a whole, establish how the effects on its constituents bear on the property in question. A saving for one office may be extra work for another. For a claim about a constituent, trace the change back to its own circumstances. The aggregate alone can conceal a redistribution. If the claim concerns other settings, establish which conditions of that explanation hold there. State any question that remains. Use D.3 when the sides and their tension need describing. When an adequate account of the conflict already exists, it can go directly into the D.4 comparison.

Use `EthicalConcernEntry@Context` when the practitioner or a recipient needs to recover these connections for comparison or revision. Keep its content in the existing answer or working note when that suffices. If an existing note says only “level or scope”, recover which relation, affected population or applicability condition the note identified. Retain a reference to a `U.WorkScope` with the capability it qualifies, or to a `U.PublicationScope` with the publication view or form it qualifies. If the meaning of the old label is still unclear, keep the original wording and identify that uncertainty. Add the evidence, value-frame editions and supporting relations on which the stated concern relies.

```text
EthicalConcernEntry@Context:
  ethicalConcernRef
  affectedEntityOfConcernRef
  valueFrameEditionRefs?
  claimScopeRef?: U.ClaimScope
  qualificationWindowRef?
  compositionRelationRefs?  // identified whole and constituent, when their relation matters
  affectedPopulationOrAreaRefs?  // who is included or where exposure occurs
  affectedHolonRefs?
  affectedEpistemeRefs?
  roleWordRecoveryRefs?: E.10.ROLE results when the relevant role meaning needed clarification
  localSystemRoleKindRefs?: FinSet(U.KindRef)
  systemRoleClassificationAssertionRefs?: FinSet(U.EpistemeRef)
  systemRoleAssignmentRows?: FinSet({
    assignmentSpeciesRef: U.RelationKindRef constrained under U.SystemRoleAssignment
    assignmentOccurrenceRef: U.RelationRef constrained to an obtaining occurrence of assignmentSpeciesRef, with participants, holder, applicability, and extent recoverable
  })
  participationOrAffectedPartyRelationRefs?: direct relation refs
  participationOrAffectedPartyMissingGovernorRefs?: A.6.RCD results
  responsibilityRelationRefs?: direct relation refs
  responsibilityMissingGovernorRefs?: A.6.RCD results
  commitmentRelationRefs?: direct relation refs
  commitmentMissingGovernorRefs?: A.6.RCD results
  permissionRelationRefs?: direct relation refs
  permissionMissingGovernorRefs?: A.6.RCD results
  authorityRelationRefs?: direct relation refs
  authorityMissingGovernorRefs?: A.6.RCD results
  interestOrConcernRefs
  capabilityOrFunctioningConcernRefs?
  methodRefs?
  workRefs?
  transformationRefs?
  expectedConsequenceRefs
  evidenceRefs?
  uncertaintyOrCurrentnessCondition?
  nextSubjectPatternLocator?  // when the next question calls for another pattern
```

Identify who might benefit or bear harm. This can answer the question. Where more is needed, say how to use that finding. It does not require a separate dossier or new inquiry before the concern can be discussed. A proposed inquiry goes through `C.11.DUA` when its receiving contribution or feasibility is unresolved; conflict description and decision use remain with `D.3` and `D.4`.

Material systems and epistemes can be affected EntitiesOfConcern. For an episteme such as a standard, state which uses and interests make its change ethically relevant.

### D.2:3 - Recognition Matrix

| Working situation | What to recover | Where to go if more is needed (D.3 only for claims in tension) |
| --- | --- | --- |
| A Method helps one team meet its target while increasing risk for another team or for users. | Affected holons, any independently current assignment, Method, actual Work when present, expected consequences, evidence, and each responsibility, commitment, permission, authority, or participation relation that the concern relies on. | `D.3` conflict description |
| A city service gains capacity while access for night-shift workers in one district may worsen. | Identify the service, who can use it at the relevant hours, how the proposed change affects access, and whose responsibilities or value claims it engages. | `D.3` conflict description |
| A technical standard improves interoperability but excludes a minority device, language, publication form, or data source. | Locate the clause in the edition in use. Trace who adopts or relies on it, which systems it affects and whose choices, access or costs could change. Follow the effects over time, including those that could outlast the standard. | `D.3`, with `C.2.1` and `E.17` as needed |
| An overall result meets its target while the outcome for a particular group is unknown. | Recover who entered the count, which outcome was measured, and whether the result supports the claim about that group. | `D.5`, with `C.28` when a causal claim matters |
| An architecture move reduces residual at one composition scale while creating cross-scope residual elsewhere. | Architecture structure, selected scopes, residual, affected value concerns. | `C.30.ILC`; use `D.3` if ethical conflict is live |

### D.2:4 - Boundaries

D.2 identifies who may benefit or bear harm and how the change could reach them. Use the corresponding subject method to judge a conflict, mediate it or conduct an audit.

An affected population identifies who may experience a change. A composition relation identifies a whole and its constituent. A claim’s scope identifies the conditions under which the assertion applies (`A.2.6`). A proposed use can fall within the stated scope while evidence for its predicted effect is still missing. The same fact can matter to more than one of these questions. A change to a service can affect an entire organization on one occasion. To use that explanation for future decisions, identify what would carry the effect again. `B.5.MR` compares what models fix or leave open. Use `C.29` when a mathematical representation is needed to examine scale, a trade-off or an allocation.

### D.2:5 - Archetypal Grounding (Worked Slice)

A product team wants to reduce service cost by making a medical device harder to service outside authorized centers. The team expects better manufacturer quality control and lower liability risk. To find who may bear the cost, follow the proposed restriction through the service arrangement: some regions have local repair services but no authorized center. Patients who rely on those services are among the affected parties because losing that repair route may keep their devices out of use for longer.

This is a possible consequence of the restriction, with its likelihood and extent still to be established. The next question is which service restriction, if any, addresses the hazard without imposing avoidable access harm. That question and the connected sides complete the present `D.2` recognition; `D.3` can describe their tension from this account.

If a decision on the restriction follows, compare its expected protective contribution with the possible harm to people who rely on local repair. Trace the hazard the team wants to reduce to the repair steps that could cause it or catch it. Take one such operation that the proposed restriction would change. Investigate whether a local provider could qualify for it or whether only that part of the service would have to move. Check what each arrangement would require of those who rely on the service. If the claims conflict, use `D.4` to compare responses and identify who may change the restriction or accept any remaining harm. Use `C.11.DUA` if the contribution, feasibility or burden of a proposed inquiry or a measure to protect those at risk remains in question. If asked only who could be affected, the team can already report the parties and the uncertainty about delayed access.

### D.2:5.1 - Bias-Annotation

| Bias risk | Failure | Mitigation |
| --- | --- | --- |
| Local improvement treated as sufficient | A proposal benefits one party while imposing costs elsewhere. | Trace where the work, risk or loss goes and why it matters to those affected. |
| Fixed ladder bias | A hierarchy such as individual, team and society is imposed on an affected population. | Identify actual composition, membership, use or exposure. Establish responsibility where the judgement relies on it. |
| System-only bias | Ethical inquiry is limited to material systems and misses epistemes, standards, publications, or descriptions. | Trace a change in what the episteme says or makes available to those whose work or access depends on it. Explain why the difference matters under the relevant value premise. If composition matters, locate the affected part in the whole, as with a clause in a standard (§3). |
| Architecture absorbs ethics | A cross-scope residual is treated only as architecture because it has a structural shape. | Use `C.30.ILC` for the architectural residual. Trace who might bear the loss and why it matters. If ethical claims conflict, use `D.3` to describe the tension and `D.4` to compare responses. |

### D.2:6 - Conformance Checklist

| ID | Requirement | Purpose |
| --- | --- | --- |
| CC-D2-1 | Identify the whole and constituent when composition matters, the membership or exposure that locates the affected parties, and the conditions on which the consequence claim depends. Keep the distinctions that matter to the finding or decision. | Makes clear whose gain or loss is at issue and where the explanation applies. |
| CC-D2-2 | Name the affected entities, Methods, actual Work and consequences needed for the concern. Clarify unclear role wording with `E.10.ROLE`; keep any local kind and C.2.1 classification assertion distinct. For an assignment, use its declared species and support the claim; an asserted occurrence needs its participants and applicability. Establish participation, responsibility, commitment, permission and authority separately when relied on, retaining a supported negative or conditional result, or the missing fact or rule. | Keeps the entry usable without making assignment imply participation or responsibility. |
| CC-D2-3 | State what the finding does and does not establish. Identify the next question and the relevant pattern when further work is needed. The entry record is used only when its recoverable content contributes to that use. | Keeps D.2 as entry recognition, not conflict solver. |
| CC-D2-4 | Mathematical reasoning retains its subject, interpretation and applicable conditions. Use `C.29` when representation choice, transfer or supported use remains unresolved, and the measurement pattern when a measurement claim is current. | Keeps mathematical support distinct from ethical priority. |

### D.2:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What goes wrong | Repair |
| --- | --- | --- |
| Considering one beneficiary | The case is treated as good because it benefits one party. | Trace the change in work or use to whoever may bear the consequence in question. A supported observation of the whole can establish its outcome. To infer the outcome from separate effects, establish how they combine. |
| Ladder import | A fixed hierarchy is assumed before the relationships are known. | Follow the membership, exposure, use or part–whole relation through which this consequence could arise. |
| Entry as solution | D.2 is used to decide the conflict. | Name the concern. For an unresolved conflict, describe the tension with D.3 or take an adequate description to D.4. |
| Hidden episteme harm | A standard, model, policy, or architecture description is treated only as a document, not as an affected episteme with use consequences. | Separate the episteme, its publication relation, use relation, and affected systems or people. |

### D.2:7 - Consequences

Making cross-scope concerns explicit lets the practitioner choose the next question, such as an ethical conflict, an architectural consequence or a need for audit.

### D.2:9 - Rationale

A change can look technically local while shifting costs, risks or responsibilities across affected entities. Recovering those relations lets the practitioner formulate the ethical question before choosing mediation, an audit or an architectural response.

### D.2:10 - SoTA-Echoing

Fung’s account of public participation distinguishes who takes part, how participants receive or exchange information or reach a decision, and how their participation influences or authorizes public action. These distinctions help trace a proposal from the people consulted to those affected by its use. Establish the applicable mandate and protections in the practice at hand. [Varieties of Participation in Complex Governance](https://doi.org/10.1111/j.1540-6210.2006.00667.x)

For recognizing a transferred consequence, **adopt** A.1.CSD's tracing of a proposed change through actual relations and supported possible effects, when the affected account is incomplete. Follow what enables one party’s gain to the other parties whose work or options could change (§2). A local gain or membership in a whole gives no priority by itself. In §5 this brings the possible loss of access into view alongside the claimed quality benefit. Use D.1 to clarify the value premise. If claims conflict, use D.3 to describe the tension and D.4 to compare responses and state what remains unresolved.

This construction makes the traced concern available for the next question without a preset hierarchy or a full impact study. Its conclusion covers the bearers and effect paths recovered. Reuse an adequate existing account; reconsider it when a new relation, consequence or value premise changes the affected concern.

### D.2:11 - Relations

- Builds on `D.1` for ethical value frame boundary.
- Use `A.1`, `B.1` and `C.13` to recover holons and composition, and `A.2.6` to establish where a claim applies.
- Coordinates with `D.3` for the ethical conflict description and with `D.4` for mediation or decision use.
- Coordinates with `D.5` for bias, fairness, impact audit, causal-fairness audit consumption, and ethical assurance.
- Coordinates with `C.11.DUA` to assess what a proposed inquiry or disputed safeguard could achieve, whether it is feasible and who bears its cost. Check separately whether a rule or agreement already obliges anyone to provide that protection.
- Coordinates with `A.15`, `A.3.4`, `C.16`, `C.29`, and `C.30.ILC` when method, work, transformation, measurement, mathematical lens, or architecture residual claims are current.

### D.2:End
