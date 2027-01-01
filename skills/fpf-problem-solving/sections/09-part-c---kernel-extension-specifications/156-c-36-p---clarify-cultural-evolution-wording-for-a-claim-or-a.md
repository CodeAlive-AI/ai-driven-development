## C.36.P - Clarify Cultural-Evolution Wording for a Claim or Action

> **Tech-name:** `CulturalEvolutionWordingUsePrecisionRestoration`
> **Plain-name:** cultural-evolution wording-use precision restoration
> **Type:** Precision-restoration companion pattern (C)
> **Status:** Stable
> **Normativity:** Normative unless marked informative
> **Placement:** Part C -> C.36 companion
> **Builds on:** `E.10`, `E.10.ARCH`, `E.10.DEV`, `E.10.ROLE`, `C.36`, `F.17`, `F.18`, `F.9`, `A.3.1`, `A.3.2`, `A.15`, `C.18`, `C.19`, `G.5`, and `G.11`.
> **Purpose:** recover the object, relation, or claim hidden by culture, style, tradition, genre, scene, practice, technique, platform, regime, attractor, or developmental-machinery wording, then return to the project question without turning the label into ontology.

### C.36.P:0 - Use This When

Use this pattern when source or project prose uses cultural-evolution wording and a current claim or action depends on what that wording means here. If the word is only ordinary or quoted language and no FPF claim relies on it, leave it alone.

When generic *development*, *evolution*, or *lineage* wording hides the changed or represented subject, continuity or membership, posture, direction or value basis, or direct owner, use `E.10.DEV` first. Continue here only when that recovery exposes a cultural-population, discipline, style, tradition, recognition, selection, transmission, retention, or mediation question whose wording is unclear. Use `E.10.MOVE` only for a separately relied-on trajectory or path ambiguity.

Trigger expressions include, for example, culture, cultural evolution, style, tradition, genre, scene, technique, practice, platform, platform regime, measurement regime, attractor, developmental machinery, cultural lineage, canon, and school. They are recognition cues.

#### C.36.P:0.1 - What Goes Wrong If Missed

The repair becomes a synonym swap. `Style` becomes `method`, `platform regime` becomes `context`, `practice` becomes a generic process label, or `attractor` becomes `dynamics` before the sentence says which object, relation, or claim is current. The result looks cleaner but carries an accidental ontology.

#### C.36.P:0.2 - What This Buys

State in ordinary words what the expression means here and what would settle the claim under that reading. If several readings fit, identify where they would give different answers (§4). For instance, a claim that a recommender changed which variants were visible calls for evidence about visibility. A claim that this changed what people copied also calls for evidence about transmission (C.36) and a causal comparison (C.28). See §5.1.

Use C.36 for a cultural-evolution case. For a Method, Work, discipline, bridge, archive, pool, selected-set result declaration, publication, architecture, dynamics, measurement, choice, or refresh claim, use the pattern that defines or tests that claim.

#### C.36.P:0.3 - First Useful Move

If the meaning is unclear, look at what the source describes, compares or counts. Try naming those objects, events or relations in place of the expression (§4). Write the short statement in ordinary words. Stop when the meaning needed for the claim or action is clear. If it remains uncertain, state which readings the evidence allows and what remains open.

When a handoff or repeated use needs durable memory, keep the same result in this optional line:

```text
CulturalEvolutionWordingRecoveryLine:
  triggerSpan:
  wordingUse:
  sourceRef?:
  claimScope?:
  modelUseBoundary?:
  recoveredObjects?:
  recoveredRelations?:
  recoveredClaim:
  applicablePatternRefs:
  retainedSourceLabelUse?:
  admissibleUse?:
  blockedUse?:
  nextUseOrStop:
```

Fill only the fields the receiving use needs. If the object, relation, claim, or applicable rule cannot yet be recovered, keep the label as quoted source wording, ordinary prose, or a blocked-use cue. Do not choose a smoother umbrella word merely to fill the line.

### C.36.P:1 - Problem Frame

Cultural-evolution sources and project documents use compact labels because ordinary language has to move quickly. A word such as style, genre, practice, platform, or technique may be a useful local sign. It may also hide one or more distinct objects, relations, or claims—for example a Method family, Work family, local system-role kind, System-classification judgment, assignment species or occurrence, direct participation relation, discipline, canon or memory episteme, recognition relation, selected set, archive, front, mediation System, architecture, measurement relation, publication label, or mathematical-lens claim. Ambiguity alone does not prove that several of these claims are present.

Use C.36 for the cultural-evolution case. This companion recovers only enough meaning to write the ordinary claim and use the pattern that defines or tests the next needed distinction.

### C.36.P:2 - Problem

Without recovering the object or relation, a local wording repair can produce four failures:

- source labels become root kinds by spelling;
- platform and regime labels become hidden Systems, scope containers, or authorities;
- style and tradition labels become genre trees or single trajectories;
- developmental-machinery and practice labels become method, work, or process labels by taste rather than by current relation.

The repair must keep useful local labels while stopping them from carrying unearned ontology.

### C.36.P:3 - Forces

| Force | Tension |
|---|---|
| Local language usefulness | Communities need familiar words such as style, tradition, scene, platform, canon, and technique. |
| FPF composability | Downstream work needs the applicable Method, Work, discipline, episteme, bridge, archive, pool, selected-set, architecture, measurement, choice, or refresh rule with its contribution to the next action clear. |
| Source fidelity | Some labels should remain visible because they are source terms or project terms. |
| Ontological economy | The same labels must not mint root U-kinds or local ontologies. |
| Precision vs readable action | The repair must preserve distinctions that change truth or action without making the reader complete an ontological form before doing the work. |
| C.36 focus | C.36 supplies the cultural-evolution case; C.36.P supplies wording recovery. |

### C.36.P:4 - Solution

What does the expression mean for the question or decision at hand? Write it so that a colleague can tell what observation or rule would settle it. Saying that a method was “adopted” might report an authorized decision to begin using it, a first use by named practitioners or continued use across a set of teams. Look at what the author describes, compares or counts. Try naming each plausible object, event or relation in place of the expression. Look for a possible case that counts under one reading and not the other. If they turn on successive events, try a history that stops after the first. A team may have approved a method and never used it. Apply the source’s definitions and counting rule to that case. If the usage remains open, look for how the source treats it or ask the author what counted at the time. A decision made in answering now may settle future usage while leaving the earlier meaning open. State the supported meaning or leave the alternatives open (§0.3). If the record supports a narrower assertion, state what it permits someone to conclude or do. Qualifying the words identifies the claim to examine. Use C.36 or the governing discipline to establish whether it holds.

Before these cultural routes, send unresolved generic development or evolution wording to `E.10.DEV`. Return here only when a cultural evolution claim still poses a wording question. Otherwise keep the answer or the specific open question from that reading and stop here. For another population or lineage, a supported account from the field may already answer the question. Distinguish missing evidence for this claim from a missing definition or relation that the explanation requires (C.36 §4.3).

1. **Cultural-evolution case.** Use C.36 when the claim concerns how variants of a practice arise, spread, change or disappear in a population. Who generated, recognised, selected, retained or passed on what? A practitioner may have had just one opportunity. Establish a collective or the standing of a Discipline when a conclusion depends on it. Method and Work families, system-role facts, canons or memory epistemes, mediation, style or tradition terms, variant sets, and interventions remain separately identifiable inside that case.
2. **Term and bridge work.** Use F.17 when the needed identification or qualification of a source-local or project meaning is unresolved, and F.18 when a durable name is needed. Preserve the claims made under each source-local meaning. Use F.9 only when a relation between distinct source-local cells is current. Keep C.36 only for the cultural-evolution case that makes the term matter.
3. **Practice, technique, and developmental-machinery wording.** Ask what the phrase names:

   - For a reusable way of doing, use A.3.1. A description qualifies as U.MethodDescription under A.3.2 when its exact EntityOfConcern is an already admitted Method and it makes at least one substantive claim about that Method as a way of doing.
   - For a plan, use A.15.2. For a particular dated U.Work occurrence, establish the A.13 basis, independently admit Work under A.15.1, and use F.6 only when precise assignment-bound attribution is required.
   - If several Methods are related or assembled, use A.3.1's method-relation route; it keeps ordinary relations, order-sensitive composition, and a selected Structure distinct.
   - If the wording is about who acts or how someone is assigned, E.10.ROLE separates direct participation, a local system-role kind or classification under A.2, an assignment under A.2.1, and a relation between system-role kinds under A.2.7.
   - Use A.1.1 when the answer depends on bounded model use or one of its direct model-applicability, actual-use, or fixed-content-coherence relations. Use A.2.4 for an episteme’s use as evidence and A.10 to trace that use. For discipline composition see C.20. For evidence bearing on whether to admit a method family for a task see C.23. To interpret an earlier maturity rating, [recover the original finding](../13-part-g---discipline-sota-patterns-kit/10-g-8---package-method-family-admissibility-rules-and-evidence.md#g8451---read-an-earlier-bundle-or-ledger).
4. **Variant-set, archive, front, pool, selected-set, publication, and refresh wording.** Use C.18, C.19, G.5, E.17, E.24.PUB, G.11, or E.18.1 according to whether the next question concerns generation or retention, current-pool treatment, a selected-set result declaration, publication, refresh, or problem-to-work carry-through.
5. **Platform, regime, and mediator wording.** Which part of the work does the term describe? Trace a variant from what participants could make to what they offered, what others could see and what they kept using. If a difference is reported, where did it first arise? For a change in counts, check whether the work recorded changed even if the practice stayed the same. Use the reading the source supports. The phrase may identify, for example, a mediating System or architecture, recognition or selection relation, measurement or visibility relation, publication or source-currentness relation, episteme, bounded model-use structure, direct model-use relation, claim scope, or ordinary project label. Admit a System only when that System is the object. Keep any local system-role kind, classification, and assignment separate and optional. If the current governing rule needed to state or test the intended claim for the named participants and use is absent, return A.6.RCD's `missing-governor`.
6. **Meta-holon-transition (MHT), level, boundary, feedback, model-use or scope reframe, and frustration wording.** For a claim about more abstract or more concrete models, hold the question fixed. Identify both models and relate their terms to the same subject. Trace what they record to the participants, actions or events concerned and check what you can infer in each. Show that the proposed more concrete model allows at least one case and that every case it allows, read in the other model’s terms, satisfies that other model’s claims. Find an answer the other model allows and show that no case in the proposed model can give it (`B.5.MR:4.2–4.3`). For a claim about more teams or a longer interval, name the population or period. Recover whether any further claim concerns a new holon or level, whole reidentification, a System boundary, a relation that crosses a holon boundary, supervisor-subholon feedback, bounded model use or claim scope, cross-scope architecture residual, mathematical-lens use, or ethical conflict. Use A.1, A.1.1, B.2.P, B.2, B.2.2, B.2.3, B.2.4, B.2.5, C.30.ILC, C.29, D.2, D.3, or D.4 according to that recovered claim. Keep C.36 only for the cultural-evolution case.
7. **Attractor and dynamics wording.** For a claim about attraction, identify the states in the model, the allowed changes and what approaching the proposed attractor means. If the model is used to explain a tradition, trace those states back to observations of practice and check which departures and returns the records could actually reveal. Recover the model and grounds for any basin, stable-dynamics, state-transition-law or other mathematical claim. Use an adequate domain result directly; use A.3.3 for a state space and transition law, C.27 for temporal adequacy, and C.29 when a separate mathematical representation, transfer, or reliance question remains. Keep a loose style or tradition meaning in ordinary wording.
8. **Architecture wording.** Use C.30 for an architecture question or ArchitectureClaim, C.30.ASV for a structural-view question, and C.30.AD for an architecture-description question. A selected structure, ArchitectureRelation, claim, description, view, representation, and publication remain distinct. Treat `ArchitectureOf@Context` only as a legacy retrieval phrase resolved by the current C.30 edition, not as a current record or ontology.

A C.36.P repair closes when the short ordinary statement names the needed object, relation, or claim and makes the next use or stop visible. The optional recovery line is not required for a clean local repair.

Use the patterns for development-loop semantics, archive or front relations, pool policy, selected-set result declarations, Method-family semantics, measurement, refresh, publication use, or architecture use. C.36.P recovers the wording needed to enter them.

#### C.36.P:4.1 - Recovery Result Table

The trigger phrases are examples. Recover the intended object, relation, or claim first; then use the pattern that defines or tests the distinction needed for the question or action.

| Trigger use | Recover first | Applicable patterns after recovery |
|---|---|---|
| generic development, evolution, evolved, progress, growth, adaptation, or lineage | changed or represented subject; needed continuity or membership; posture; any direction or value basis; direct owner; cultural or non-cultural boundary | `E.10.DEV` first; then C.36 or C.36.P only for a recovered cultural-evolution case, and `E.10.MOVE` only for a remaining independent trajectory or path ambiguity |
| style, tradition, genre, scene, school, or cultural lineage | term row or bridge; Method or Work family; canon or memory episteme; recognition relation; selected set; publication label | F.17, F.18, F.9, C.36, A.3.1, C.20, C.18, G.5, E.17, or E.24.PUB |
| practice, technique, developmental machinery | Method or MethodDescription; relations among Methods or a selected Structure of them; WorkPlan or dated Work; direct participation; local system-role kind or classification; assignment species or occurrence; relation between system-role kinds; bounded model-use structure or one of its direct relations; discipline position; evidence-use claim; quote-only wording | A.3.1, A.3.2, A.13, A.15.1, A.15.2, F.6, E.10.ROLE, A.2, A.2.1, A.2.7, A.1.1, A.10, C.20, C.23 or G.8 §4.5.1 for an earlier maturity rating |
| platform, platform regime, measurement regime | mediating System or architecture; recognition, selection, measurement, visibility, publication, source-currentness, or direct model-use relation; bounded model-use structure; claim scope; ordinary project label | A.1, A.1.1, C.30, C.16, A.19, E.17, E.24.PUB, G.11, or C.36 |
| adopted, passed on, took hold | authorized decision, delivery or receipt of material, acquisition or retention by a recipient, observed first use, use traced to a source, or repeated practice in a stated population and interval | C.36, C.36.MC, the governing practice or the project decision record |
| MHT, level, boundary, feedback down, model-use or scope reframe, frustration, interlevel conflict | relative level of model abstraction or refinement; population or period; new holon or change in what belongs to which whole; whole reidentification; System boundary; relation crossing a holon boundary; supervisor-subholon feedback; bounded model use or claim scope; cross-scope residual; mathematical-lens use; ethical conflict | B.5.MR, C.36, A.1, A.1.1, B.2.P, B.2, B.2.2, B.2.3, B.2.4, B.2.5, C.30.ILC, C.29, D.2, D.3, or D.4 |
| attractor, basin, stable style | loose style term or a dynamics, temporal, or mathematical-lens claim | F.17, F.18, F.9, A.3.3, C.27, C.29, or C.36 |
| archive, front, Q-front, current pool, portfolio, retained set | archive or front relation; pool-policy result; selected-set result declaration; publication relation; refresh relation | C.18, C.19, G.5, E.17, E.24.PUB, G.11, or E.18.1 |

### C.36.P:5 - Worked Micro-Examples

#### C.36.P:5.1 - "The Platform Changed The Style"

The editor finds two records. The recommender changed the relative visibility of two dance variants, and the later published clips show a different mix. Those records can support the visibility and publication claims over the clips covered. “The platform changed the style” could also mean that dancers copied a different movement because of the recommendations, or that classes retained the change. Either is a further claim. To establish copying from this source, trace the relevant exposure and the dancers' use of the movement. For causal influence or continued class use, examine the corresponding comparison or later work.

An editorial note for someone deciding how to present the evidence can read as follows.

```text
CulturalEvolutionWordingRecoveryLine:
  triggerSpan: "platform changed the style"
  wordingUse: “platform” names the recommender and its visibility infrastructure
  claimScope: relative visibility and the mix of variants in the covered periods and published clips
  recoveredObjects: short-video recommendation System; dance variants; published clips
  recoveredRelations: change in the recorded relative visibility of the two variants in the recommender; change in the share of each variant among the covered clips
  recoveredClaim: visibility changed and a different mix appeared in the covered published clips
  applicablePatternRefs: C.36 for transmission or retention; C.28 for a causal comparison
  retainedSourceLabelUse: "platform" denotes the recommender in the visibility claim
  admissibleUse: report the observed change in the clips and identify the question about dancers' choices
  blockedUse: attributing a change in copying or in the classes’ repertoire to the recommender on these records alone
  nextUseOrStop: publish the supported account now, or obtain evidence about the dancers if the intended claim depends on it
```

#### C.36.P:5.2 - "This Tradition Is An Attractor"

If `attractor` is a loose metaphor for a stable recognizable style, state that local meaning and use C.36 for the cultural-evolution case. Use F.9 only when a relation between distinct source-local cells is current. For a basin, stable-dynamics, or state-transition-law claim, recover the model, correspondence and conditions that support it. Use an adequate domain result directly, A.3.3 for its state space and transition law, C.27 for a temporal-adequacy question, and C.29 when a separate representation, transfer, or reliance question remains.

#### C.36.P:5.3 - "Technique As Developmental Machinery"

If technique names a way of doing work, use `A.3.1 U.Method`. If it names a training plan, use `A.15.2 U.WorkPlan`. For a claim about a particular rehearsal or production occurrence, establish A.13's basis and independent A.15.1 admission; use F.6 only for precise assignment-bound attribution. Ordinary guidance about rehearsing or producing needs no invented occurrence. If the same term carries different source-local meanings, preserve each meaning and its claims. Use F.17 when their identification or qualification is needed, F.18 only when a durable name is needed, and F.9 only when a relation between distinct cells is current. Use C.36 only when the technique participates in a cultural-evolution case.

#### C.36.P:5.4 - "The Scene Became A New Level"

If a music or dance source says a scene, platform circulation, or canon “became a new level”, first recover the claim. Have participants become constituents of a new performing collective, has circulation reached more of the existing groups, or does one model allow every possibility the other admits and further answers to the same question (§4, item 6)? Identify the actual composition, coverage or model change and the evidence for it. Wider circulation can itself be the whole claim. Use C.36 for a changed recognition regime, C.18 for an archive relation, G.5 for a selected-set result declaration, G.11 for refresh, and F.17, F.18, or F.9 for term and bridge work. A whole-reidentification or MHT claim uses B.2.P and then B.2 or its System or episteme specialization when current. A feedback-down claim uses B.2.5. A frustration or residual claim uses C.30.ILC for an architecture residual, C.29 for a mathematical lens, and D.3 or D.4 for conflicting ethical claims or mediation.

### C.36.P:6 - Boundaries

This pattern does not define the cultural-evolution case or intervention. Use C.36 for those questions.

Use C.36.P to recover one ordinary claim. Keep the optional recovery line only when a handoff or repeated use needs it. Once the meaning and applicable rule are clear, stop the wording repair and return to the project question.

If a source uses `CulturalEvolutionWordingRecoveryLine@Context`, read it as `CulturalEvolutionWordingRecoveryLine` qualified for local retrieval; recover any required scope or relation separately.

Cultural labels remain usable as local signs for the recovered objects, relations, and claims.

### C.36.P:7 - Relations

Builds on: `E.10`, `E.10.ARCH`, `E.10.DEV`, `E.10.ROLE`, `C.36`, `F.17`, `F.18`, `F.9`, `A.3.1`, `A.3.2`, `A.15`, `C.18`, `C.19`, `G.5`, and `G.11`.

Coordinates with: `E.10.MOVE` for a remaining independent trajectory or path ambiguity, `A.1`, `A.1.1`, `A.6.RCD`, `B.2`, `B.2.P`, `B.2.2`, `B.2.3`, `B.2.4`, `B.2.5`, `A.3.3`, `C.16`, `C.20`, `C.23`, `C.27`, `C.29`, `C.30`, `C.30.AD`, `C.30.ASV`, `C.30.ILC`, `D.2`, `D.3`, `D.4`, `E.17`, and `E.18.1`.

### C.36.P:End
