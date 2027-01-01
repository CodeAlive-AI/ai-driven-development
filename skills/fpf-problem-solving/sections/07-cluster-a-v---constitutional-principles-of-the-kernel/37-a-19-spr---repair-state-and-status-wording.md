## A.19.SPR - Repair State and Status Wording

> **Type:** State-family precision-restoration pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain-name.** State-wording repair.

### A.19.SPR:0 - Use this when

Use this pattern when a phrase such as “the system is ready”, “the source is current”, or “the evidence status is incomplete” matters to an FPF claim but does not yet say which item the sentence is about, what is true of it, or which rule makes that statement meaningful.

**What goes wrong if missed.** A short status word starts carrying several claims at once. A source label becomes evidence, a readiness label becomes gate passage, or a project-side status leaks into pattern guidance.

**First question.** Ask:

> What item is this sentence about, what does it say about that item, and which rule or criterion gives the statement its meaning?

**Repair.** If the wording leaves this open, trace who or what supplied the label, what had to happen for it to appear and what use is intended. Check past use separately when it matters (§4.1). Write the supported answer as one ordinary technical sentence. Name the item, the value, relation, result, or claim, and the rule or criterion only when the reader needs it to understand or act. If that sentence is clear and safe for the intended use, stop. Do not create a repair note or list every claim the sentence does not make.

**What this buys.** A reader can understand the statement and its next use without learning a hidden status vocabulary.

Typical triggers include `state`, `status`, `posture`, `stance`, `currentness`, `validity`, `stable`, `accepted`, `blocked`, `candidate`, `degraded`, `readiness`, `ready`, and similar compounds. A precise-looking field such as `LensUseBoundaryValue` or `dynClaimPosture` is also a trigger when its object, possible values, or rule cannot be recovered.

**Not this pattern when.**

- If the item, claim or value, and applicable rule are already clear, use that rule directly.
- If `readiness` or `ready` still hides whether the sentence concerns a subject state, assignment condition, work entry, gate decision, publication use, permission, or performed Work, use `E.10.MOVE` first.
- If the wording is ordinary prose and carries no FPF-governed claim, keep it ordinary.
- If one `Characteristic`, Scale, Coordinate, score, or measurement construction is hidden, use `C.16.P` first.
- If a source expression, publication, carrier, or source-use relation is hidden, use `C.2.P` first and return here only if a state-wording problem remains.
- For relation, architecture, quality, function, or naming problems, use `A.6.P`, `C.30.P`, `C.16.Q`, `A.6.F`, or `F.18` as selected by `E.10`.

### A.19.SPR:1 - Problem frame

FPF needs compact state words. Engineers reasonably say that a pump is stable, a source is current, an evidence path is incomplete, an assurance claim has expired, or an intended performance is ready for work entry.

The words work when the reader can recover the item, the claim or value, and the rule behind it. Trouble begins when the word replaces those facts. “Ready” may mean a patient condition, an assignment satisfying a condition, an A.15.5 work-entry result, an A.21 gate decision, or merely a green display. Those are different claims.

A repaired sentence may therefore name an ordinary domain condition, an obtaining relation, an assertion episteme, an evaluation result, a decision result, or a project-side record field. It introduces a predicate only when the rule for that claim defines or needs one.

### A.19.SPR:2 - Problem

How can FPF keep useful words such as `state`, `status`, and `ready` without:

- creating one general `Posture` or readiness kind;
- replacing one broad status word with another;
- treating every state statement as a `CharacteristicSpace` position or predicate;
- merging source use, evidence, assurance, publication, assignment state, work entry, gate decisions, performed Work, and project records;
- copying the same wording-repair procedure into every pattern; or
- deleting a useful local finite field whose object, values, rule, and practical use are already clear?

### A.19.SPR:3 - Forces

| Need | Tension |
| --- | --- |
| Short working language | Practitioners need compact sentences, but a consequential claim must still identify what is being judged. |
| Local fields | A finite field can be useful; a vague status field can hide several unrelated claims. |
| Patterns | A.19 covers characteristic spaces, while evidence, assurance, publication, assignment state, readiness, gates, and project records keep their own rules. |
| Small repair | Most cases need one rewritten sentence, while replayed or high-consequence cases may need a few additional fields. |

### A.19.SPR:4 - Solution

Start with the sentence:

1. name the item;
2. say what value, relation, result, or claim is current; and
3. name the rule or criterion when the sentence is not understandable or usable without it.

Stop there when the intended reader can use the sentence. Add evidence, time or allowed-use detail when it changes that use. Under F.19, a blocked-inference clause needs independent local grounds for a plausible misreading and must change truth, understanding or action; state the smallest sufficient correction.

Use the optional `StateFamilyPrecisionRepair` form when replay or consequential reliance needs an inspectable basis that the existing text does not already supply:

```text
StateFamilyPrecisionRepair:
  triggerSpan:
  finalSentence:
  recoveredObjectRef?:
  recoveredClaimValueRelationOrResult?:
  definingOrTestingPatternLocator?:
  predicateRef?:
  criteriaOrEvidenceRef?:
  allowedUse?:
  blockedInference?:
  checkAgainWhen?:
```

The optional fields are triggered separately:

| Add this field | Only when... |
| --- | --- |
| `predicateRef` | the pattern defines or needs a reusable predicate. |
| `criteriaOrEvidenceRef` | a required claim or decision relies on the criterion or evidence identity. |
| `allowedUse` | the same value could lead to materially different conclusions or actions. |
| `blockedInference` | the independently grounded plausible-reader test above warrants the correction, such as preventing an unsupported inference from readiness to gate passage. |
| `checkAgainWhen` | expiry or change could alter the claim or action during the intended use. |
| references and machine fields | the receiving use depends on those identities, including automation, audit, comparison or replay. |

A relation, classification, assertion episteme, evaluation result, decision result, or record field keeps its own form. The repair note does not turn it into a new state predicate or result kind.

#### A.19.SPR:4.1 - Repair

For ordinary prose, start with the sentence and its neighbours. If several readings fit, find a condition required by one reading. Try changing it while keeping the others fixed where possible. If other conditions must change with it, check the readings on that combination. A technician can lose access while the pump readings stay the same. Check the rule, the source of the message or the speaker’s account to see which change would affect the statement. If the claim concerns the equipment, check the corresponding observations (§5.1). Then:

1. **Find the item.** For system-role wording, distinguish a local system-role kind, an obtaining assignment, its state condition, the world-side assignment-state relation, and an assertion about either. Do not stop at bare `role`.
2. **Write the claim.** Say that the item has a value, that a relation obtains, that an assertion or result says something, or that a project record has a field value.
3. **Use the rule.** Cite the applicable pattern when its criterion or distinction matters. If the rule already settles the sentence, A.19.SPR has finished its job.

Add a time boundary, evidence basis, allowed use, or blocked inference only under the triggers above. If the item or claim still cannot be recovered, keep the wording as a quotation or navigation cue, narrow its use, or state the blocker.

##### A.19.SPR:4.1.1 - Assignment-state exits

| Recovered claim | Exit |
| --- | --- |
| One system-role assignment or its holder, with no state condition claimed | `A.2.1`; the assignment itself is not readiness. |
| A reusable condition for assignments to one local system-role kind | A.2.5 `SystemRoleAssignmentStatePredicate`, by value. |
| One assignment satisfies that condition during the relevant interval | The world-side A.2.5 `SystemRoleAssignmentStateRelation` occurrence. |
| An affirmative or negative claim about the assignment or an established relation occurrence | A.2.5 `SystemRoleAssignmentStateAssertion : U.Episteme`; the assertion is not its EntityOfConcern. |
| Evidence, currentness, reliance, or an evaluation concerning that assertion episteme | `A.2.4`, `A.10`, or the evaluation pattern. Keep the assertion episteme distinct from the assignment and world-side relation. |
| Whether intended Work may enter now | `A.15.5` or the receiving pattern. A.2.5 may supply an assignment-state input; it does not publish the admission result, gate decision, or Work occurrence. |

##### A.19.SPR:4.1.2 - Readiness exits

When `readiness` or `ready` still hides which governed value is meant, use `E.10.MOVE` first. Once the meaning is recovered, use the pattern for each claim. A compound statement may need more than one exit:

| Recovered readiness-like claim | Exit |
| --- | --- |
| A subject such as a patient or system has a value in a still-hidden state frame | `A.19.SPR`, followed by the subject pattern that defines or tests that value. |
| An assignment satisfies an assignment-state condition | `A.2.5`. |
| One intended performance satisfies a work-entry criterion | `A.15.5` work-entry readiness result. |
| A distinct `OperationalGate(profile)` consumes declared checks and publishes a decision | `A.21`; a ready label alone is not gate passage. |
| A publication use, permission claim, or dated performed Work is meant | Use `E.24.PUB` for publication availability or `E.17` for a publication face, the permission pattern for permission, or A.13 followed by independent A.15.1 for Work. F.6 applies afterward only for assignment-bound attribution. Readiness wording establishes none of these claims. |

#### A.19.SPR:4.2 - Where the repaired claim belongs

| What the sentence means | Use this pattern or record |
| --- | --- |
| position in a declared `CharacteristicSpace` | `A.19`, with `A.17`, `A.18`, `C.16`, and `C.16.P` when construction is hidden |
| reusable transition law, trajectory, or dynamics model | `A.3.3` |
| system-role assignment with no state condition claimed | `A.2.1`; do not treat assignment as readiness |
| by-value assignment-state condition, obtaining assignment-state relation, or assertion episteme about either | `A.2.5`, keeping `SystemRoleAssignmentStatePredicate`, `SystemRoleAssignmentStateRelation`, and `SystemRoleAssignmentStateAssertion` distinct |
| evidence, currentness, reliance, or evaluation concerning an assignment-state assertion | `A.2.4`, `A.10`, or the evaluation pattern; the assertion episteme does not become its subject |
| work-entry use of an assignment-state claim | `A.15.5` or the receiving pattern; A.2.5 supplies only the assignment-state input |
| language-state position for episteme or publication wording | `C.2.2a` and `A.16.*` after `C.2.P` when source-publication recovery is needed |
| source use, source currentness, source publication, or source-use disposition | `C.2.P`, `E.17`, `E.24.PUB`, `E.9.DA`, or the source-use rule for the recovered claim |
| evidence path state, evidence relation, or reliance disposition | Use `A.10` to recover the source, independently established support relations, currentness and bounded use; use the defining pattern for the support relation or reliance decision. |
| assurance result, assurance claim, assurance input, or engineering-justification use | `B.3` |
| constraint or local CV | `A.20` or the constraint pattern |
| ambiguous `readiness` or `ready` wording | `E.10.MOVE` until the governed value is recovered |
| work-entry readiness | `A.15.5` |
| distinct gate decision | `A.21` only when an `OperationalGate(profile)` consumes declared checks and publishes that decision |
| release or permission claim | the release or permission pattern; a readiness value establishes neither |
| publication use, publication face, form, or unit value, source-finding use | `E.17`, `E.17.0`, `E.17.AUD`, or `E.24.PUB` as appropriate to the recovered claim |
| Description episteme admitted for specification use or specification refinement | `A.7`, plus the specification-granting neighbouring pattern named by value: `A.6.2`, `C.2.3`, `A.21`, `C.16`, `E.17`, `E.10`, or another named pattern |
| temporal-claim classification and adequacy of an intervention-sensitive use | `C.27`, using its Dyn0, Dyn1 or Dyn2 readings |
| mathematical-lens use admissibility | `C.29`, retaining `LensUseBoundaryValue` only as a declared C.29 field |
| `DRR` decision-adequacy result or source-use classification | `E.9.DA` |
| pattern-quality result or pattern-quality review status | `E.21`, with `E.19` only as review or admission profile |
| administrative, review, dispatch, release or admission, or source-control state | the project record that carries the state. Keep current framework-development status there; retain reusable guidance and worked examples when they explain the pattern’s method. |

#### A.19.SPR:4.3 - Keeping a technical state field

A technical field such as `...Status`, `...Readiness`, or `...State` may stay when the text makes three things clear: what item the field describes, which values it can take, and which rule or criterion gives those values meaning.

Add an allowed-use boundary when it changes what the recipient can conclude or do. Apply §4's grounded plausible-reader test before adding a blocked inference. Add a validity window or recheck condition when change could alter the claim or action during use. Add an identifier when that use depends on the identity.

If the three basic facts are missing, complete them or replace the field with the ordinary sentence the reader needs. A narrowing adjective alone does not recover the claim.

### A.19.SPR:5 - Worked examples

Each example starts with wording for the stated use; §4 determines which further details are needed. The opening words alone do not supply the facts in the revised sentences. Assume here that the writer has recovered them from the applicable criteria and records (§4.1).

#### A.19.SPR:5.1 - Physical-system state

**Before:** “Pump 37 is in a good operating state.”

**After:** “Pump 37 satisfies `InspectionOperatingCondition`: its coolant temperature is 72 °C, within the 60–80 °C band, and its discharge pressure is 315 kPa, above the 300 kPa minimum.”

For a relied-on inspection decision, make the measurement basis and applicable condition recoverable. Add the reading time, condition edition and recheck condition when the decision depends on them.

#### A.19.SPR:5.2 - Work-entry readiness is not gate passage

**Before:** “Release 12 is ready.”

**After:** “At 10:00 the A.15.5 check of `ReleasePlan-12` found the deployment in `PlanItem-Deploy-12` ready for entry under criterion C until 10:30. Recheck if a required input changes.”

For replay, make the plan, item, intended performance, criterion, input facts, result and reliance window recoverable. Identify a separate result episteme or checking Work only when that identity matters; a claimed Work needs its A.13 basis and independent A.15.1 admission, with F.6 only for assignment-bound attribution. The work-entry finding alone establishes no gate passage. Use A.21 for a distinct `OperationalGate(profile)` that consumes declared checks and publishes its own decision.

#### A.19.SPR:5.3 - Source use and currentness

**Before:** “The source posture is good.”

**After:** “We need to qualify a TS-2 cold start at −15 °C. Edition E2 supported a sensor error bound of 0.8 °C at that temperature. Under E3 the range for that bound starts at −10 °C. For this release, check whether the particular unit has evidence from the new calibration method at −15 °C.” When a source changes, trace the altered claim to the uses that relied on it and check their present grounds (A.10.1 §4.1). In §5.1 of that pattern, even a unit with the same numerical bound can now depend on different evidence.

When the decision relies on the earlier claim from E2, assess that claim’s currentness under B.3.4 using the premises and time limits that matter to this use. Preserve source and result identities when the receiving operation depends on them.

#### A.19.SPR:5.4 - Other repairs

- **Evidence.** Reliance on claim C remains unestablished because the required calibration basis is missing. If the recipient needs to decide now whether that basis is established, this can settle the question. When further work depends on relying on C, establish who can supply the basis and assess it when available. Add evidence and currentness references when the receiving decision uses them.
- **Publication.** Replace “publication posture allows decision input” with “This publication exposes candidate input X for the decision; the decision rule still evaluates X.”
- **Mathematical lens.** Keep `LensUseBoundaryValue` in C.29 when its possible values and intended lens use are defined. State the use that the value permits and where it must stop under C.29. For a calculation, trace its assumptions and result back to the work (C.29 §4.1). For example, a total of six available technician hours can rule out work requiring seven in that period. Six hours may still fall short for a three-hour test requiring two technicians together. Check their overlap before promising the test.
- **Temporal claim.** For a C.27 classification, name the temporal claim and its Dyn0, Dyn1 or Dyn2 reading. State the supported use; add the intervention account only when the claim is intervention-sensitive.
- **Project-side state.** Keep current framework-development status in its project record. Retain reusable guidance and worked examples that help the reader handle project status in the pattern’s stated practice.

### A.19.SPR:6 - Conformance checks

| Check | Requirement |
| --- | --- |
| `CC-A19SPR-1` | The final sentence names the item and what is claimed or valued, or keeps the wording ordinary, quoted, navigation-only, narrowed, or blocked. |
| `CC-A19SPR-2` | The rule or criterion is recoverable whenever the claim is not understandable or usable without it. |
| `CC-A19SPR-3` | A predicate appears only when the pattern defines or needs one; relations, assertions, results, decisions, and record fields keep their own forms. |
| `CC-A19SPR-4` | An allowed-use clause changes what the recipient can conclude or do. A blocked-inference clause passes §4's independent-ground, plausible-reader and contribution test. |
| `CC-A19SPR-5` | A time window, expiry rule or recheck condition appears when change could alter the claim or action during the intended use. |
| `CC-A19SPR-6` | Source, evidence, assurance, publication, assignment state, work entry, gates, decisions, release or admission, and project records use the patterns or records that define or test those claims. |
| `CC-A19SPR-7` | Source and publication patterns are not used as a general home for evidence, assurance, gate, Work, temporal, mathematical-lens, or project status. |
| `CC-A19SPR-8` | A retained technical field names its item, possible values, and rule; it adds use, time, evidence, and blocked-inference fields only under their triggers. |
| `CC-A19SPR-9` | From the sentence and its context, using only the intended reader’s starting knowledge and accessible rules, recover the subject, the claim and what, if anything, follows for the next step. If another reading fits, compare its consequences (§4.1). Type-correct but opaque wording fails. |
| `CC-A19SPR-10` | Corpus repair classifies each use; it never performs a blind global replacement of `posture`, `state`, `status`, or `readiness`. |

### A.19.SPR:7 - Common mistakes

| Mistake | Symptom | Repair |
| --- | --- | --- |
| **Status word as cover** | `posture` or `status` hides a source relation, evidence result, assurance result, gate decision, or release claim. | Say what item has which value or relation under the rule. |
| **One broad word replaces another** | `support` becomes `support posture`, `basis posture`, or `source posture`. | Recover the source, evidence, assurance, relation, characteristic, or reader-help claim before choosing words. |
| **Technical field without meaning** | A `...Status` or `...Posture` field has no object, possible values, or rule. | Complete those three facts or replace the field with an ordinary sentence. |
| **Development status in pattern prose** | The framework-development project’s current review, dispatch, landing, release, or source-control state appears as user guidance. | Move that status to the project record; keep the reusable explanation and examples needed by the pattern user. |
| **Everything becomes a source-language case** | Evidence, assurance, gate, Work, temporal, or lens-use claims are all sent to source or publication repair. | Use the pattern for the claim. |

### A.19.SPR:8 - Relations

| Pattern | Contribution |
| --- | --- |
| `E.10`, `E.10.ARCH` | Recognize the wording problem and keep one shared restoration architecture. |
| `E.10.MOVE` | Resolves ambiguous readiness-like wording before it exits to A.19.SPR or the pattern governing the recovered claim. |
| `A.2.5`, `A.15.5` | Distinguish assignment-state predicate, world-side relation, assertion episteme, and the separate work-entry readiness result. |
| `A.19`, `A.3.3`, `C.16.P` | Define characteristic-space, dynamics, and characteristic or scale claims when those are the subject. |
| `C.2.P`, `C.2.2a`, `A.16.*`, `E.17`, `E.24.PUB` | Define source, language-state and publication claims, including the separate publication-availability occurrence. |
| `A.10`, `B.3` | `A.10` recovers provenance and bounded reliance; `B.3` governs assurance claims. Each support relation retains its defining pattern. |
| `A.20`, `A.21` | Define constraint or adjudication results and distinct gate decisions. |
| `C.27`, `C.29` | Define temporal-claim and mathematical-lens uses, including their local fields. |
| `E.9.DA`, `E.21`, `E.19` | Define DRR adequacy, pattern-quality results, and review or admission profiles. |
| `F.18`, `F.19` | Settle durable names after the claim is known and rewrite the final practitioner path in plain technical language. |
| `E.11` | Places first-use cues without creating a second routing table. |

### A.19.SPR:9 - Rationale

Recover the item and the value, relation, result or claim being stated; name the rule or criterion when the reader needs it to understand or act. These facts let practitioners use short engineering language while retaining each claim’s kind and conditions.

A local field such as `LensUseBoundaryValue` remains useful when its object, possible values, and rule are clear. Broad phrases such as `source posture`, `evidence posture`, or `release posture` should instead become the sentence or project record the reader needs.

### A.19.SPR:End
