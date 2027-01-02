## C.3.A - Typed Guard Macros for Kinds + USM (Annex)

> **Use this when** a typed claim, candidate or piece of work needs an admission decision. Check the declaration without inventing a candidate. For an actual candidate establish whether you can judge it and on what grounds. If an earlier refusal is being reconsidered, which checks ran and which, if any, did the refusal prevent (§7)?

**Normativity:** Normative for macro obligations, evaluation order, three-valued/fail-closed discipline, and the conformance checklist; informative for decision trees, examples, and implementation-like skeletons.

> **Status:** Stable

**Audience:** engineering managers, editors, reviewers, assurance leads, and authors of regulatory, evidence, ESG, and Method–Work checks.

**Depends on.**

- **A.2.6 USM:** `U.ContextSlice`, Claim/Work scope, `Gamma_time`, scope bridges, and SpanUnion.
- **C.3/C.3.1:** local kinds and obtaining `U.SubkindOf` relations.
- **C.3.2:** `KindSignature`, admissibility and the four-input judgment.
- **C.3.3:** the directional `KindBridge`, its separate assertion and any justified `CL^k` consequence.
- **C.3.4:** for a local use, recover the `KindUseAdaptationDeclaration` and any required `KindUseAdaptationCorrespondenceDeclaration`. The judgement `J_kindUse` takes five inputs (§4.4).
- **C.3.5:** KindAT is a planning facet, never used in guards.
- **C.2.2/C.2.3 and Part B:** F–G–R, formality on the owning episteme, bridge consequences, and scope congruence.
- **A.15/A.15.1:** the separation of capability, plan, actual Work occurrence, and every episteme about it.

### C.3.A:1 - Purpose and audience

Use §4.1 for a claim about a whole kind, §4.2 for an application to one candidate, §4.3 for connecting producers and consumers, §4.4 for a tailored use, §4.5 for combining independent support (for coverage with shared premises see A.2.6 §7.3) and §4.6 for reuse across contexts. Annexes A–C apply these to regulation, evidence, state transitions and actual work.

When the receiving rule already makes the checks and disposition clear, apply it directly. No macro notation is required.

### C.3.A:2 - Problem

One “membership defined” bit hides two questions. Are the declared kinds compatible? Does this particular candidate meet the receiving criterion here? Refusal can follow from a known failure, inconclusive evidence, missing correspondence or uncovered scope. Recover the reason before choosing the repair. For work, even a valid entry decision and a log can leave actual performance unestablished.

### C.3.A:3 - Shared outcome model

All guards obey these invariants.

1. **Declarations.** Identify the exact `KindSignature` editions behind the kind names.
2. **Candidate.** A quantified claim can be checked without a wildcard candidate. To apply it, attach a test or rely on a capability input or output, identify the actual candidate.
3. **Admissibility.** Before classification check the candidate and slice under the pinned declarations (E-01). Outside applicability return `not-applicable`, without a judgment. If applicability itself is unsettled, withhold judgement. For admissible cases evaluate C.3.2 or C.3.4. Return `true` if the grounds establish the criterion, `false` if they exclude it and `unknown` if they leave it open. Even an unavailable dependency need not prevent a conclusion (§9, E3).
4. **Disposition.** Preserve the result used. When membership is required, refuse on unresolved admissibility or `not-applicable`, `false` or `unknown` (E-04). A refusal supplies no classification.
5. **Scope.** Check coverage of the exact slice under USM. This can neither classify the candidate nor repair kind compatibility. Translate scope when the local senses require it under A.2.6. A locality or scheme change alone is insufficient.

   The Scope Bridge shorthand below denotes the obtaining F.9 Bridge, while a separate affirmative C.2.1 claim states this translation's direction, rule, and permitted loss. Reliance uses the current A.10 disposition or, when a named assurance claim is current, a B.3 result supporting this same use.
6. **Kind correspondence.** Compare kind identity first. For the same kind select the receiving edition and, for a named candidate, use C.3.3 KB-04. For distinct kinds, recover any required `KindBridge` and assertion as in §4.1. Neither creates the target kind, signature or judgment.
7. **Consequences.** Justified scope and kind bridge effects concern R alone. They change neither F, G nor classification truth.

### C.3.A:4 - Normative guard macros

Names such as `Guard_TypedClaim` are editorial handles. A context may alias them only when the same objects, values, and refusal distinctions remain recoverable.

#### C.3.A:4.1 - Guard_TypedClaim — declaration-level admission

**Intent.** Decide whether claim `C`, quantified over local kind `k_claim`, may enter a receiving use restricted to kind `k_receive` in `TargetSlice`, without claiming anything yet about an unnamed candidate.

`Guard_TypedClaim(C, k_claim, claimSignatureEdition, k_receive, receiveSignatureEdition, TargetSlice, thresholds?)` SHALL:

1. recover both exact `KindSignature` editions with the respective kinds as `EntityOfConcern`. Their domains and effective schemes must cover the use. Record an identical declaration once.
2. For a universal claim, establish coverage by one of the following means. For other quantifiers justify the intended inference under their own rules. In particular, existence in a broader kind alone gives no witness in a narrower one.
   - Identity or `SubkindOfObtains(k_receive, k_claim; effectiveReferenceScheme)` under C.3.1. Identify `R_sub : U.SubkindOf` only when occurrence identity matters.
   - An obtaining directional KindBridge from `k_claim` to the independently identified distinct `k_receive` under the paired editions. Recover the current separate assertion with mapping, applicability, definedness, pinned editions, loss, evidence, admitted use and any `CL^k` the assurance or calibration account requires.
3. require `U.ClaimScope(C)` to cover the exact `TargetSlice`, preserve every declared slice selector, and name an explicit `Gamma_time` when membership depends on time under A.2.6;
4. apply only the justified bridge consequences to R;
5. check evidence freshness separately when the admission implies reliance; and
6. check the policy-required expression properties on the exact claim or declaration episteme under C.2.3; a threshold is meaningful only on its named, justified local scale.

The subkind direction above is contravariant only for restricting a universally quantified claim: a claim over `Vehicle` may enter a `PassengerCar`-restricted use when `PassengerCar` is a subkind of `Vehicle`. It is not a generic compatibility direction for producer outputs, operation arguments, mutable positions, or arbitrary typed slots; each such use states its own variance rule.

Cover the receiving candidates for which the claim will be used. Inclusion proved on a closed roster supports that roster. Check any addition. For distinct kinds using a correspondence, establish target coverage and preservation of the required premise and consequence over the intended domain. This guard MUST NOT invent a candidate or infer classification from compatibility.

#### C.3.A:4.2 - Guard_CandidateUse — apply a typed claim to an exact candidate

**Intent.** Decide whether claim `C`, quantified over `k_claim`, may be used for exact target-side candidate `candidate` in a receiving use restricted to `k_receive`.

`Guard_CandidateUse(C, candidate, k_claim, claimSignatureEdition, k_receive, receiveSignatureEdition, TargetSlice)` SHALL:

1. identify the candidate under its direct governor before classification;
2. perform the declaration, kind-compatibility, and Scope/time checks in `Guard_TypedClaim` steps 1–3 for the same editions and slice;
3. check receiving admissibility. Refuse on `not-applicable`. If admissibility is unresolved, withhold judgement and refuse use. Only on `admissible` evaluate `J(candidate, k_receive, receiveSignatureEdition, TargetSlice)`.
4. continue candidate-bearing use only on `true`. Establish the intended inference from `C` and the candidate facts. Then for a proper subkind, the already established `SubkindOfObtains(k_receive, k_claim; RS)` supplies the monotone consequence for a universal rule; for a bridged use, rely only through the obtaining KindBridge and its current assertion, without inventing a source-context candidate judgment;
5. refuse on known `false` while retaining that value;
6. refuse on `unknown` and retain what remains unsettled and why, including any missing dependency or support.
7. for a `true` receiving judgment, complete the R, freshness, and policy checks in `Guard_TypedClaim` steps 4–6 before allowing use.

When both roles use the same kind and declaration, evaluate once. A record can support a classification. Neither its presence, a bridge nor a guard invocation makes the criterion hold.

#### C.3.A:4.3 - Guard_TypedJoin — compose typed producers and consumers

**Intent.** Compose producer `A`, which declares output kind `k_A`, with consumer `B`, which expects input kind `k_B`.

`Guard_TypedJoin(A, k_A, edition_A; B, k_B, edition_B; TargetSlice)` SHALL:

1. Pin both declaration editions.
2. Establish output-to-input compatibility in the covariant direction. Use identity or `SubkindOfObtains(k_A, k_B; effectiveReferenceScheme)`. For a bridged flow, establish the §4.1 correspondence from `k_A` to a distinct receiving `k_A'` with its own declaration. Show that the correspondence covers the promised outputs and preserves what B requires of them. Require identity of `k_A'` with `k_B` or `SubkindOfObtains(k_A', k_B; targetReferenceScheme)`.
3. Require coverage of `TargetSlice`. Intersect essential conditions expressed on that same slice. For successive stages trace what A can deliver from it and check B's conditions on those outcomes ([A.2.6 §7.2](../05-part-a---kernel-architecture-cluster/14-a-2-6---unified-scope-mechanism-test-scope-membership-and-co.md#a2672---serial-composition--when-to-intersect-and-how-to-trace-successive-stages)).
4. For each actual output entering B check receiving admissibility. Only if admissible evaluate `J(candidate, k_B, edition_B, receivingSlice)`, using the slice reached at B. Continue only on `true`. Retain the exact refusal ground (§3).
5. Apply justified bridge consequences to R and check freshness and required policy conditions before allowing use.

**What is promised at the join?** To accept every permitted output, establish compatibility over the whole promised output domain. A proof for one batch covers that batch. Restricting a universal claim (§4.1) uses the other direction. Scope widening cannot fix a mismatch. Declaration compatibility alone classifies no actual output.

**Could the join lose a result?** A filter can make every forwarded output acceptable by [forwarding nothing](20-c-3-a---typed-guard-macros-for-kinds-usm.md#c3a9---worked-examples-informative) (E3). Start with what is due for each required input. Work back from that result through B to what A must supply and by when. Include rejection, delay and rework. For feasibility exhibit a permitted execution that gets there. For a guarantee, consider each possible outcome at each choice. Which responses can still secure delivery? Where the participant making that choice cannot yet distinguish the outcomes, retain a response available to them that works across those cases. Include the time, authority and means to use it. For several decision makers, check their rules together on the information each will have in time. For simultaneous results, check the joint use of resources ([C.43 §4.3](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions)). At the first unmet condition return to the choice that could still change it. For acceptance match what was due to what was actually produced (Annex C §C.2).

#### C.3.A:4.4 - Guard_KindUseAdaptation — check a local use of a kind

Use `Guard_KindUseAdaptation` to check a local use of a kind. Earlier accounts called this check `Guard_MaskedUse` and its declaration a `RoleMask`. Check `candidate` under the stated `KindUseAdaptationDeclaration` in `TargetSlice` (C.3.4 §8.4).

`Guard_KindUseAdaptation(artifact, candidate, kind, kindSignatureEdition, adaptationDeclarationEdition, TargetSlice)` SHALL:

1. recover the exact C.3.4 declaration for this use, its base kind, pinned base signature edition, intended use, candidate-feature constraints, bindings, dependencies, and definedness;
2. for cross-context use, compare base-kind identity and recover the target declarations. For distinct kinds establish any required KindBridge and assertion (C.3.3). In either case recover any required `KindUseAdaptationCorrespondenceDeclaration`;
3. check artifact scope separately through USM;
4. check receiving admissibility and refuse use without forming a judgement if outside applicability or if admissibility remains open. Distinguish `not-applicable` from unresolved admissibility. Only when admissible evaluate `J_kindUse(candidate, kind, kindSignatureEdition, adaptationDeclarationEdition, TargetSlice)`;
5. continue only on `true`, refuse while preserving known `false`, and fail closed while preserving `unknown`;
6. keep context predicates out of the candidate-feature criterion; and
7. apply any justified bridge consequence to R and complete required freshness and policy checks before allowing use.

Keep the declaration name distinct from the kind name. Repeated use of the declaration can trigger review for a separately identified local kind and independently obtaining `U.SubkindOf` relation; no guard or catalog action performs that admission.

#### C.3.A:4.5 - Guard_SpanUnion_Typed — parallel support lines

**Intent.** Publish SpanUnion for the same typed claim supported by independent lines.

For each line, the guard SHALL:

1. recover the same governed claim, quantified kind, and signature edition;
2. perform the declaration, kind-compatibility, and Scope/time checks in `Guard_TypedClaim` steps 1–3 for that line's slice;
3. for candidate-specific evidence bind each candidate, check admissibility and, if admissible, retain its membership judgement separately from the test of the claimed property (EA-3). Exclude defeated support from the union;
4. complete that line's R, freshness, and policy checks, preserving its bridge consequences;
5. provide the USM independence justification; and
6. include no slice outside the union of covered line scopes.

If lines quantify over different kinds, normalize through separately justified kind relations or publish distinct claims; do not hide the difference in SpanUnion.

#### C.3.A:4.6 - Guard_XContext_Typed — cross-context typed reuse

**Intent.** Reuse claim `C` from a source context in target `TargetSlice` while keeping scope translation, kind correspondence, and target classification separate.

`Guard_XContext_Typed(C, sourceKind, sourceSignatureEdition, targetKind, targetSignatureEdition, TargetSlice, candidate?)` SHALL:

1. compare kinds and apply §4.1 steps 1–2 from source to target, including any required KindBridge and assertion.
2. Retain the independently identified target declaration.
3. when the receiving claim requires Scope translation, recover the obtaining Scope Bridge, any required congruence assessment, the separate affirmative translation-use claim and its current reliance basis (A.2.6 §7.5);
4. require Claim scope, translated when needed, to cover the exact `TargetSlice` with all its declared selectors, including any `Gamma_time` required by A.2.6;
5. for a named candidate, apply §4.2 steps 3–6 with `targetKind` and `targetSignatureEdition`.
6. apply only justified scope- and kind-bridge consequences to R and complete required freshness and policy checks; and
7. make the separate allow/refuse decision.

To check whether a candidate kept a property across a transfer, establish which matches are possible without assuming the property was retained. Could swapping two candidates preserve the matching records yet change the answer? If so, trace the candidate independently of the disputed property (§9, E2). Use an earlier judgment for the target only when its conditions apply or its result entails the answer under the receiving criterion. Carry out any separately required assessment. For declaration-level use, omit step 5 and complete the use without forming a candidate judgment.

### C.3.A:5 - Evaluation semantics and order (normative)

**E-01 (Order).** Check declarations and compatibility, then Scope. For an actual candidate check admissibility and, only if admissible, evaluate the judgment. Apply R consequences, freshness and policy thresholds before allowing use. Reuse checks with unchanged inputs for the same use and apply each justified bridge consequence once on the receiving R path. A decisive refusal can stop further checks unless those checks are themselves required. Preserve which ones ran.

**E-02 (Determinism).** Fix the use, policy, available grounds, candidate if any, declaration and bridge assertion editions, dependencies, slices and time selectors. Judgments and guard predicates MUST be reproducible on those inputs. Never assume “latest”.

**E-03 (Admissibility and three values).** Retain the §3 result for every classification consumed. Keep `not-applicable` outside the three values. Missing support or an unavailable dependency does not itself mean `false`.

**E-04 (Refusal).** Refuse if a required check returns `false`, `unknown` or `not-applicable`, if a required admissibility check remains open, or if any required declaration, obtaining relation, bridge assertion or Scope coverage is lacking. Refusal alone cannot establish how the candidate classifies or whether a relation obtains.

**E-05 (Composition).** For a chain apply C.3.3 KB-10. Establish joint definedness and preservation of the needed distinctions across the intermediate interpretations. A minimum of comparable ranks summarizes only the links. On the receiving R path record each bridge and assertion used and apply §3 item 7.

**E-06 (Separation).** Keep declaration compatibility, admissibility, classification, Scope, freshness, bridge applicability, capability fit and disposition separately inspectable.

### C.3.A:6 - Conformance checklist (normative)

| ID | Requirement |
| --- | --- |
| **GC-01** | Pin both kind declarations. For a universal claim establish coverage and preservation of the inference (§4.1). For outputs check towards the consumer over the claimed domain (§4.3). Neither declaration check needs an invented candidate. |
| **GC-02** | For each application to a candidate recover candidate, claim and receiving kinds, signature editions, slice and the §4.2 result. |
| **GC-03** | Keep unresolved applicability distinct from `not-applicable`. Neither yields a judgement. Preserve any admissible judgement, including `unknown` or `false`, and the separate disposition. |
| **GC-04** | Recover the local use declaration and any required correspondence between declarations. For candidate use apply §4.4. |
| **GC-05** | For cross-context use apply §4.6, with each required bridge and the target declaration. Route justified effects only to R. |
| **GC-06** | Keep E-06 distinctions and check `Gamma_time` separately from freshness. |
| **GC-07** | Preserve one claim, independent lines and per-candidate results in SpanUnion. |
| **GC-08** | Exclude KindAT from guards. A plan, row, card, log or slice may itself be a candidate under an appropriate criterion. It cannot stand in for the subject it describes or for actual Work. |

#### C.3.A:6.1 - Proven-equivalent aliases

A context-specific guard alias is equivalent only when all required objects, inputs, classification values, bridge distinctions, and disposition boundaries can be recovered. Similar wording or the same final allow/refuse bit is insufficient.

#### C.3.A:6.2 - Bridge consequences

When a receiving R model uses penalties `Phi(CL_scope)` and `Psi(CL_kind)`, each penalty is monotone non-increasing in its own governing congruence scale. The model must justify that numerical consequence for the receiving use. This Annex prescribes no numeric form and performs no arithmetic on F or G.

### C.3.A:7 - Decision trees (informative)

**D1 — Admit a quantified claim.**

For a universal rule, establish that every receiving case falls under it. For other quantifiers establish the needed inference (§4.1). Check Scope, time, R, freshness and policy. For individual use take D2.

**D2 — Apply the claim to a candidate.**

Identify the candidate. After §4.1 steps 1–3 ask whether this candidate can be judged here. Apply §4.2 steps 3–7. A refusal for lack of support leaves a different task from a known failure.

**D3 — Compose or cross a context.**

Producer to consumer? Use §4.3. For successive stages check the reachable inputs to the next stage. For a delivery promise follow through to the result. Cross-context claim? Use §4.6 and translate scope where required. Establish the status of each actual candidate under the receiving declaration before allowing use.

**D4 — Publish a union.**

Use §4.5 for independent lines supporting the same claim. Keep the exact supported union, line-specific judgements and bridge consequences. With a shared essential premise, use a case argument and check that premise wherever it is needed (A.2.6 §7.3).

**D5 — Reconsider a refusal after a change.**

*What was refused? What did we actually test? Would the same reason still suffice? Which candidates never got this far? Who can now make the missing check?*

1. Recover what stopped the use. Distinguish a skipped check from one performed without settling the matter. A check never performed supplies neither `false` nor a judgement of `unknown`.
2. Follow E-01 under the new terms. Reuse an earlier result only with its applicable grounds. One surviving disqualifier suffices to refuse. Removing one clears only that objection. For a change in which additional properties a candidate must have, see [C.3.4 §5](18-c-3-4---kinduseadaptationdeclaration-tailor-the-use-of-an-ex.md#c345---solution--declaration-correspondence-and-judgment). For a new decision on an old occurrence, seek evidence about that occurrence. A fresh trial can answer a different question.
3. If responsible for **every** eligible case, look before the old selection too (C.3 §5). Could a case now needed have been refused at entry, filtered out before the guard or impossible for the old producer to offer? Take an actual omission if known. Otherwise compare the receiving criterion with what the producer can supply and earlier filters pass. Try a newly eligible case if possible. Also try varying a feature that both the old and new criteria leave open but the producer or a filter restricts. Follow the case to the first step that could keep it out. Check whether the cause still applies. Find who can change the admission rule, selection or production step in time. Make the change within your remit or bring the missing case and its consequences to whoever can decide. If the producer cannot supply the missing result, work back from what the recipient must be able to accept and by when (§4.3). Who else could supply it, or what input or operation would let this producer do so? Check that they have the means and authority in time. Recheck both the newly admitted cases and the promise to cover the whole receiving domain (§4.3).

A missing report may call for recovering an existing result, arranging a check that was never made or finding a producer that can handle the candidate. Establish where the loss occurred before asking for a repeat (§9, E1).

### C.3.A:8 - Guard anti-patterns and remedies (informative)

| Anti-pattern | Why it is wrong | Remedy |
| --- | --- | --- |
| Widening G to repair kind mismatch | applicability is not typed compatibility | repair the order/bridge/adapter or refuse |
| Asking whether an unnamed candidate “counts” | hides candidate identity and signature edition | stay at declaration level or pin the candidate, kind, signature edition and slice. For a tailored use pin the local declaration edition too (§4.4) |
| Treating unavailable support as `false` | loss of one reading need not settle the result | Keep a result established on other grounds. Use `unknown` only for an admissible candidate whose classification is unsettled (EA-3). If applicability is uncertain, withhold judgement (§3). Decide admission separately. |
| Treating a local use label as a kind | hides the declaration and constraints | identify the exact declaration edition and check applicability before evaluating `J_kindUse` (§4.4) |
| Copying source classification through a bridge | bridge evidence is not target truth | establish what the source result warrants under the target declaration for this candidate and slice |
| Gating on KindAT | the facet is not a guard Characteristic | use the declaration, judgment, scope, evidence, and policy predicates |
| Calling a plan, row, or JobSlice “the work” | erases the world/episteme boundary | identify the independently grounded dated Work occurrence when Work is current |

### C.3.A:9 - Worked examples (informative)

**E1 — Same-context braking claim.** A universal policy for `Vehicle` pins `VehicleSignature@v4`; the receiver pins `PassengerCarSignature@v3`. Declaration admission establishes `SubkindOfObtains(PassengerCar, Vehicle; plantVehicleScheme)`.

Applying the policy to VIN-17 evaluates `J(VIN-17, PassengerCar, v3, S-plant)`; on `true`, C.3.1 monotonicity supplies the Vehicle-side consequence needed by the universal claim. If axle data are missing and the remaining facts do not settle this VIN’s classification, the judgement is `unknown` and the guard separately refuses the use.

**Where did the reading go (§7, D5)?** Suppose the shop previously supplied brake readings only for vehicles with ABS. After that restriction is lifted, a newly eligible vehicle may have no reported reading. If the shop recorded readings for all vehicles but forwarded only accepted ones, ask for the omitted results. If it never ran the test, arrange the required examination where still possible. If its rig accepts only vehicles with ABS, changing the report or the guard cannot supply the test.

**E2 — Cross-plant reuse.** An obtaining KindBridge relates source `Vehicle` to target `TransportUnit`; its assertion records a collapse of the EV/ICE distinction for passenger cars (C.3.3 §9.1). The target signature is independently authored.

Plant B evaluates the candidate under its target edition. Suppose a source rule says that each vehicle must retain its own identifier on transfer. Establish whether that rule governs this transfer. To check it using the mapping, establish which source vehicle corresponds to each target unit in question and how the identifiers are read at both plants. To detect a swap, trace each vehicle across the transfer using a feature or record independent of the label you are checking. Compare the identifier actually carried by each unit with the one it had to retain. A source rule specific to battery-electric vehicles needs to distinguish those vehicles. If Plant B's classification combines them with vehicles powered only by combustion, establish the propulsion type from another admissible source or limit the finding to the units for which you can establish whether the rule applies. Leave the other cases open. The `CL^k` rating alone supplies neither this distinction nor a numerical R decrement.

**E3 — API adapter.** The producer may emit a `Request` that fails the consumer’s `AuthenticatedRequest` criterion. Describing an adapter cannot fix this. Establish the narrower output contract at the actual handover. A filter could pass on just the authenticated requests. If every request must get a reply, who handles the others? One design adds a refusal reply outside the authenticated service. Check that this meets the promised use.

For `req-884` suppose key validation is unavailable and the other facts leave authentication open. For this admissible request the receiving judgment is `unknown` and the filter withholds it. Failure of a different necessary condition already gives `false`. Restored key support alone cannot remove that failure.

**E4 — Clinic use.** Pin `ClinicAdultPatientUse-2026`, the base signature, candidate and slice. For an admissible patient with established base membership, a lower age bound of 22 establishes that the patient meets the clinic’s additional age threshold of 21. A range permitting both 20 and 22 leaves it open (C.3.4 §10.3). A name and row can identify the declarations without establishing age.

### C.3.A:10 - Rationale

Two refusals can look identical even when one calls for a missing observation and the other for changing the producer. The different grounds make that choice possible.

#### C.3.A:Annex A - Regulatory and compliance alignment [A/I]



##### C.3.A:A.1 - Purpose and fit


Regulations name categories such as Adult person, Class II medical device, Personal data, and Lease. A local context needs both a faithful category correspondence and explicit jurisdiction/version/time applicability. The kind channel answers “about what”; USM Scope answers “where and when”; neither answers whether one exact local candidate satisfies the target criterion.



##### C.3.A:A.2 - Normative obligations


**C-REG-1 (Regulatory declarations).** Identify each authority category as an exact local kind. Pin its separate `KindSignature` edition. F characterizes that episteme.

**C-REG-2 (Kind correspondence).** Apply §4.1 steps 1–2 from authority to local kinds, comparing identities before establishing any required distinct-kind correspondence.

**C-REG-3 (Scope).** Put jurisdiction, effective dates, grace periods and other context conditions in Claim scope over exact slices with explicit `Gamma_time`. A product-family or platform distinction belongs in Scope only when it is a context-slice dimension of the claim. When it classifies the target, identify its kind and apply §4.2 for a candidate. A direct candidate feature remains with its own governor and SHALL NOT be treated as a Scope condition.

**C-REG-4 (No synonym shortcut).** A legal label, translation row, or policy card SHALL NOT substitute for the KindBridge relation, its assertion, or the target declaration.

**C-REG-5 (Exact candidate use).** For each policy application use §4.2 with the local candidate, local kind and signature edition, and local slice. Preserve the §3 result.

**C-REG-6 (Consequences).** Apply §3 item 7.

**C-REG-7 (Editioning).** A changed criterion requires a new declaration episteme (C.3.2 §5). Compare kind continuity under C.3.1. Reassess Scope for changed claim applicability. Pin editions and time under E-02.

**C-REG-8 (Local adaptation).** To specify a local constraint or binding for the same kind, you MAY use a local use declaration (C.3.4 and §4.4). Apply C.3.4 KUA-07 to a stable distinction. Establish any new local kind and subkind relation independently.



##### C.3.A:A.3 - Regulatory guards


**Guard_RegAdopt(P, candidate, authorityKind, authoritySignatureEdition, localKind, localSignatureEdition, S_local).**

Use §4.2 from the authority claim to the named local candidate, substituting §4.6 steps 3–4 for the Scope check when translation is needed. Apply C-REG-2 to compatibility and C-REG-3 to `S_local`. Check bridge applicability, the local judgment when admissible, R effects and freshness of both regulatory and candidate support before allowing use.

**Guard_RegChange(change, impactedDeclarations, impactedScopes).**

1. Decide whether the change alters criterion, reference scheme, applicability, or more than one.
2. If the declaration’s criterion, interpretation or applicability changes, identify the required edition under C.3.2:5 and use C.3.1 to settle kind continuity. A change confined to the policy’s jurisdiction or effective period can leave the entire classification declaration in force.
3. Update Scope independently when jurisdiction/version/time coverage changes.
4. Reassess required correspondences under C-REG-2, including any change to loss or permitted use.
5. Apply the declaration in force in the receiving slice. Preserve earlier judgments under their own editions and slices. For a change only to policy coverage reuse classification results whose grounds still hold. Return to §7 D5 for reopened refusals.

**Guard_RegXContextUse(P, candidate, sourceKind, targetKind, targetSignatureEdition, S_target).** Recover the source signature edition from P or its exact declaration reference. Apply §4.6 with those inputs. A bridge cannot supply a missing candidate fact. Preserve the target result under §3, including an open applicability question. Only an admissible case whose criterion remains unsettled gives `unknown`.



##### C.3.A:A.4 - Worked examples [I]


**Age criteria across jurisdictions.** In this example the authority’s `AdultPerson@RegY` threshold is 18 and the hospital’s `AdultPatient` threshold is 21. Apply the age comparison of C.3.3 §9.3 with these local kinds and the dated formulary. For admissible P-44, suppose the bridge preserves age on that date. A source pass on the same date alone leaves the target age condition `unknown`. Refuse a use requiring positive classification. A supported lower bound of 21 would settle that condition.

**Data policies in two jurisdictions.** Check which policies apply to this use of the data item at this date. Compare each applicable category with the local definition. If two distinct correspondences are needed, justify each separately. The very same item may need two classification judgements even when the table uses one name.

**Product classification and shipping.** Evaluate the product against its category in the target signature edition. The shipping policy uses that judgement together with the particular shipment, destination, intended use and date. Establish the kind correspondence or scope translation where each is needed. If the shipment exceeds the policy’s residual-risk threshold for automatic release, the policy may call for manual review even when the product classification is settled.

**Lease exceptions.** A local register omits the lease term. Check the short-term exception against the definitions in force. Can two leases agreeing on the available fields fall on opposite sides of the exception? If so, record that loss for the affected use. If the term affects membership, apply the target definition. If it affects only the obligation, retain the lease classification and check the obligation separately. A bound that puts every possible term on the same side of the cutoff can settle that test. Obtain the term itself if required, or seek further grounds where the answer is still open.



##### C.3.A:A.5 - Guidance and migration [I]


1. Inventory claims, categories and slices. Follow C-REG-1 to C-REG-4 to recover or author the declarations, establish any required correspondence and locate coverage gaps.
2. Replace label-based checks with C-REG-5 and the [regulatory guards](20-c-3-a---typed-guard-macros-for-kinds-usm.md#c3aa3---regulatory-guards). Keep uncertainty separate from refusal. Apply C-REG-6 to C-REG-8 on reliance, revision and procedural tailoring.



##### C.3.A:A.6 - Manager's compact pattern [I]


- **Where and when?** Claim scope over exact context slices.
- **About what?** Exact local kind and signature declaration; KindBridge relation/assertion for a required correspondence between distinct kinds.
- **Which exact thing?** Check admissibility first. For an admissible candidate recover the target judgement `J(candidate, kind, signatureEdition, slice)`.
- **Can we act?** A separate guard disposition after scope, judgment, bridge, freshness, and policy checks.

#### C.3.A:Annex B - Assurance lanes and evidence design [A/I]



##### C.3.A:B.1 - What typed assurance adds [I]


Verification (VA) can establish a consequence for all members of the declared kind under the stated assumptions. Validation (LA) can test particular candidates and boundary cases. On reuse, check the types and meanings the argument connects (C.2.2:4.6). If the evidence depends on a tool, check separately whether the version used was qualified for that operation. A classification judgement still needs the candidate facts and the applicable criterion.



##### C.3.A:B.2 - Normative obligations


**EA-1 (Declaration and candidate binding).** Every VA/LA artifact SHALL identify the claim, quantified kind, signature edition and assumed Scope. Candidate-specific evidence also binds each candidate and its §3 result, with the four-input judgment when admissible.

**EA-2 (Subkind coverage).** Justify coverage of relevant subkinds under their paired signature editions. Local use declarations cover procedures and cannot stand in for subkinds.

**EA-3 (Three values in evidence use).** Evidence may support a classification assertion. Failed retrieval alone cannot establish failure. Preserve a settled result, including a known false conjunct (C.3.4). Otherwise retain `unknown` for an unsettled admissible case. To refute “all K meet P”, establish an in-scope member of K that fails P. Non-membership alone leaves that claim open. Preserve the counterexample even when refusing a proposed use.

**EA-4 (Independent unions).** Apply §4.5 to SpanUnion.

**EA-5 (Bridges).** Apply §4.6 to cross-context evidence. Earlier evaluations count within their established conditions. Carry out any required fresh assessment.

**EA-6 (Freshness).** Bind evidence windows and tool and declaration editions to the slice. Expiry may prevent reliance or leave a judgment open. It cannot widen Scope.

**EA-7 (Tool qualification).** Distinguish [qualification for the intended use](20-c-3-a---typed-guard-macros-for-kinds-usm.md#c3ab6---qualify-a-tool-for-its-intended-use-ai), checking inference types and meanings, proving the claim, establishing facts, judging the candidate and deciding reliance.

**EA-8 (No scope-by-wording).** Broader wording, more candidates or extra matrix rows cannot widen G. For `ΔG+` justify every added slice directly for the receiving use (A.2.6 §§7.5–6). Even a justified translation alone supplies no such support. Otherwise retain or narrow Scope.



##### C.3.A:B.3 - Evidence matrix [I]

A matrix can make declarations and slices jointly inspectable. A sufficient ordinary test record may carry the same content, directly or through accessible exact returns.

| Rows | Columns | Cell content |
| --- | --- | --- |
| exact signature editions of kinds or subkinds, or local use declaration editions | exact slices with all declared selectors, including versions and any `Gamma_time` | actual candidates and §3 results where relevant, evidence units, support relations, freshness, bridge and assertion references, receiving use |

A proof of a universal claim may stay at declaration level. For tests and monitoring identify the candidates actually exercised. Work back from a possible in-scope failure. Would selection include that case, would the observation reveal the failure and would it reach the recipient assessing the claim? If the failure could go unnoticed at any stage, check whether the same set of passing reports could still reach that recipient. If so, those reports cannot rule out the failure. To extend a result to unexamined cases, establish why the relevant property must carry over or limit the conclusion. For a statistical estimate justify the population and sampling assumptions separately. An empty cell alone tells you neither what was tested nor the outcome.



##### C.3.A:B.4 - VA lane [A/I]


- **VA-1.** A proof carrier SHALL cite the exact claim, quantified kind, `KindSignature` edition, and assumed scope slices.
- **VA-2.** A proof of a universal claim need not invent a candidate; application to an actual candidate uses `Guard_CandidateUse` separately.
- **VA-3.** Cross-context proof reliance SHALL recover the target declaration and any required bridge channels, with their loss and R consequences.
- **VA-4.** If the proof check relies on a particular kernel, establish that the kernel used is qualified for this check. The declaration retains its expression properties, and classifying a candidate still requires the applicable criterion.

Example: a proof over `PassengerCarSignature@v4` assumes a dry-road slice. Reuse at Plant-B requires kind-identity and scope settlement, with bridges only where required. Application to VIN-17 then uses the Plant-B target signature and target judgment.



##### C.3.A:B.5 - LA lane [A/I]


- **LA-1.** Make declaration editions, slices, tested candidates and §3 results recoverable directly or by accessible exact references.
- **LA-2.** Boundary probing SHALL distinguish criterion boundaries from Scope boundaries.
- **LA-3.** A KindBridge assertion that records collapsed distinctions SHALL prompt assessment of their effect on the intended claim and use. Where those distinctions matter, repair coverage, restrict the supported use or refuse reliance. The bridge assertion does not alter target truth.
- **LA-4.** Freshness and SpanUnion independence SHALL remain explicit.

Example: rows `PassengerCar` and `LightTruck` use pinned signature editions; columns cover dry/wet slices. The tested VINs are exact candidates. If the missing sensor reading leaves one VIN’s classification unsettled, record `unknown` for that VIN.



##### C.3.A:B.6 - Qualify a tool for its intended use [A/I]


Qualify provers, checkers, measurement pipelines and classifiers separately. Classifier output may support a judgment. The tool is neither the candidate nor a substitute for satisfying the criterion. A version change can invalidate that support (EA-3).

- **B.6-1.** When a relied-on proof, observation or correspondence between meanings depends on tool qualification, the receiving guard SHALL recover the tool version used, the operations and conditions its qualification covers, and its qualification status at the time that matters for this use.
- **B.6-2.** Missing or weaker tool qualification MUST NOT be hidden by lowering the owning episteme's F or widening G. The receiving policy may require additional independent support, reduce or condition R, or refuse the use while preserving the exact unavailable-support reason.



##### C.3.A:B.7 - Evidence guards


**Guard_EvidencePlan_Typed** SHALL check planned declarations and slices, required bridges and assertions, candidate selection, freshness, independence and tool qualification. A plan supplies no candidate judgment.

**Guard_EvidenceAttach_Typed** SHALL bind each unit to its claim and use, declaration edition, slice, support relation, freshness and bridge consequences. For candidate-specific evidence or use, bind candidate and §3 result. Record membership and the tested property separately. State what the evidence supports or challenges. Refusing candidate use can leave valid negative evidence to attach (EA-3).

Both checks can use direct inputs or accessible exact references.



##### C.3.A:B.8 - Anti-patterns and remedies


| Anti-pattern | Remedy |
| --- | --- |
| one golden case stands for a kind | state the claim and plan coverage of subkinds and boundaries. Could a failure escape selection, observation or reporting? Establish what carries over to untested cases or limit the claim (§B.3) |
| a matrix row is treated as classification | name exact candidates and judgments in candidate-bearing cells |
| “latest data” | pin freshness and time policy |
| trusted tool substitutes for content support | recover the proof and premises or other support for the claim, including candidate facts when the claim concerns an individual candidate |
| bridge presence substitutes for target evaluation | use the independent target declaration and, for a candidate-bearing use, the judgment that the available grounds support for the target case |



##### C.3.A:B.9 - End-to-end example [I]


Plant A proves a braking claim under its pinned `PassengerCar` declaration and Scope. Its dry and wet tests identify the VINs, judgments, instrument version and measurements covered by its qualification.

For Plant B trace each measured quantity from the test procedure through the instrument and calculation to the reported value. Check units, reference points and operating conditions against what B’s claim requires. Apply EA-5, including any required bridges and R consequences, then the [evidence guards](20-c-3-a---typed-guard-macros-for-kinds-usm.md#c3ab7---evidence-guards) for each target candidate. If B also receives a newly qualifying subkind, which of A's proofs or trials covers it (EA-2)?

#### C.3.A:Annex C - ESG and Method–Work guards



##### C.3.A:C.1 - ESG obligations (normative)


For a state transition publishing or using a quantified claim, the ESG guard SHALL:

1. apply §4.1 steps 1–3 with both declarations, the required direction of compatibility and exact slice including any required `Gamma_time`;
2. apply §4.2 steps 3–6 for each actual candidate, distinguishing `not-applicable` from unsettled applicability and retaining the four-input result only if admissible;
3. also recover each required local use declaration and apply §4.4 for candidate use;
4. follow E-01, including R effects, required expression properties and freshness on their proper owners, then return the separate transition disposition.

ESG MUST NOT widen G to hide incompatibility, substitute a label for a judgment or turn `unknown` into `false`.



##### C.3.A:C.2 - Method–Work obligations (normative)


Open this Method–Work guard when capability, method and WorkPlan are part of the prospective or actual Work use. A transformation identified under A.3/A.3.4 may already be a sufficient result: natural, spontaneous or formal change, for example, can be described without claiming Work.

Apply A.13 when the claim concerns scale-free agency. If the receiving use also claims that particular Work occurred, establish that occurrence under A.15.1. Identify who acts and what changes. For A.12:4.2 Reflexive Split, establish two distinct participants and the part relation of each to their common containing holon. Where the work instead concerns joint dynamics without separable acting and affected participants, use the applicable dynamics, interaction or causality account.

Method–Work use has two different boundaries.

**Prospective entry.** Check whether the holder's capability, method, `U.WorkPlan`, JobSlice and inputs support starting. Distinguish the ability itself from statements about it and assessments of their currency. The entry decision concerns the proposed execution. The work of preparing and revising the plan may already have occurred.

During planning, use §4.3 to project what the proposed execution would require of others and what it could prevent. Return any threatened obligation and its grounds while the responsible participant can still change the proposal ([C.43 §4.1.1](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality)). If that exchange itself commits resources, include the commitment when reassessing entry. Establish any work already set in motion on its own grounds.

**Actual result or acceptance.** Identify `W : U.Work` under A.15.1 as an independently grounded, dated 4D occurrence. Distinguish W from its kind and from a log or assurance episteme whose content designates W.

A conforming Method–Work check SHALL:

1. recover from the method and job what each input must supply and which outputs must be obtained from which inputs, in what quantities and at what times. Include their dependencies and any terms governing acceptance. Pin the expected kinds and signature editions;
2. for cross-context candidates, compare kind identity and recover target declarations and any required bridges;
3. require the capability's governed Work scope to cover exact JobSlice with explicit time;
4. for every actual input candidate and, after execution, every actual output candidate relied on, check admissibility and evaluate the four-input judgment under its pinned expected declaration only when admissible, preserving all three values;
5. use exact local use declarations and, where applicable, judgements under them (§4.4) when procedural tailoring is used;
6. apply any justified bridge consequence to R, then check capability measures, qualification/currentness, and fit as separately governed predicates before deciding entry or acceptance;
7. for prospective entry, return only the entry disposition for the proposed execution and keep W absent. Account separately for the forecast and any work already done.
8. after execution, establish which outputs W actually delivered for these inputs. Before acceptance match them to what was due under step 1, including any required input-to-result relation. For a calculated result, identify the inputs used and recover what the order allows for the required inputs. Where a rule fixes the result, compare with that result or use a valid verification. Where a range or several combinations are allowed, check the delivered values against all the applicable limits together. If the procedure itself is prescribed, establish which rule and version were actually applied and check that they meet that obligation too (§C.4). A check confined to submitted outputs can pass even when a required result is absent (§4.3);
9. keep W, inputs, outputs, JobSlice, capability, plan, logs, and assertions distinct; and
10. refuse the affected use when a prerequisite for that entry or acceptance fails or remains unestablished. Preserve the actual finding (E-04).



##### C.3.A:C.3 - Ready-to-use skeletons


**ESG_TypedGate(Claim, claimKind, claimSignatureEdition, receiveKind, receiveSignatureEdition, TargetSlice, candidates?).** Apply the [ESG obligations](20-c-3-a---typed-guard-macros-for-kinds-usm.md#c3ac1---esg-obligations-normative), recovering any required local use declaration from the transition rule. Use the applicable declaration, Scope, reliance and policy checks without a judgment where no candidate is involved. Reuse shared checks under E-01.

**MethodWork_EntryGate(Capability, WorkPlanRef, JobSlice, inputCandidates, inputDeclarations).** Recover the method, holder and promised output declarations from the referenced plan and capability. Check [prospective entry](20-c-3-a---typed-guard-macros-for-kinds-usm.md#c3ac2---methodwork-obligations-normative) and freshness in E-01 order. Return entry allowed or refused. Leave W absent.

**MethodWork_ResultGate(W, JobSlice, actualInputs, actualOutputs, declarations, ResultRecordRef?).** Identify W under A.15.1. Recover its performer, method, capability and any governing plan. Apply the [Method–Work obligations](20-c-3-a---typed-guard-macros-for-kinds-usm.md#c3ac2---methodwork-obligations-normative) in E-01 order before acceptance. Was everything due obtained from the right inputs? Keep the optional record as a separate episteme about W.



##### C.3.A:C.4 - Worked examples [I]


**ESG braking policy.** The claim pins `VehicleSignature@v4` and the dry/wet TargetSlice. The consumer is restricted to `PassengerCar`, and `SubkindOfObtains(PassengerCar, Vehicle; plantVehicleScheme)` holds under the paired exact declaration editions.

For VIN-17, apply §9 E1 in this slice. If missing brake-configuration data leave the passenger-car criterion unsettled, record `unknown` and refuse the transition. Otherwise use the established result.

**Risk-score Work entry and occurrence.** For `ComputeRiskScore` in JobSlice `api-v2.3/eu-west/t-204`, suppose the missing grounds in §9 E3 are now available and establish that `req-884` meets the pinned `AuthenticatedRequest` criterion. With the other entry conditions met, allow execution. This still leaves performance open.

After execution, actual `W = RiskScoreRun-2026-07-22T10:03Z-884 : U.Work` is independently grounded as the dated world-side occurrence. `RiskScoreRunLog-884` is a separate episteme designating W. The output score value is a separate candidate evaluated under its declared output kind and signature edition. Trace `req-884` from receipt through the inputs used by this run to the score it returned. Check what linked the records, which rule version the service applied and when it produced the score. For the value itself, compare it with what the prescribed rule gives on those inputs or use an applicable verification of the computation. Accept only if the required score was produced for this request under the prescribed rule and within any required window. A valid score from another request could pass the type check.

**Cross-context plant use.** The source claim and source kind cross via separate Scope and KindBridge channels. Plant-B recovers its own target declaration and evaluates TransportUnit candidate TU-9. Bridge assertions affect R; they do not classify TU-9 or create the later Work occurrence.



##### C.3.A:C.5 - Anti-patterns and remedies


| Anti-pattern | Remedy |
| --- | --- |
| widening Work scope to hide an input mismatch | repair declaration compatibility, adapter, local use declaration, or bridge; otherwise refuse |
| calling JobSlice or WorkPlan the work | before execution keep W absent; after execution identify the independently grounded dated W |
| treating a log or result row as W | check which occurrence, if any, the record identifies. Establish W on its own grounds (§C.2). A row can report a result without identifying the work that produced it |
| omitting the exact candidate or signature edition | pin all four classification inputs and, for a tailored use, the local use declaration edition (§4.4) |
| converting unavailable support to `false` | preserve any independently settled result (EA-3). Decide admission separately. |
| treating bridge or adapter records as target truth | use the target declarations and establish any required candidate judgments on their applicable grounds |

### C.3.A:End
