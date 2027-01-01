## A.6.RSIG - Recognition Signatures: Find the Defining Episteme for a Description

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### A.6.RSIG:1 - Problem frame

**Use this when** an encountered description leaves it unclear which defining account to inspect. A boundary clause, method note, interface excerpt or pattern opening can identify a useful next reading if its purpose, applicability and defining source are recoverable.
**First useful move.** What would you try to do on the strength of this description? Look in the surrounding material for the operation, its subject and any reference to the account that defines it. Distinguish what the description was meant for from what you hope to do with it. Identify the defining `U.Episteme` where you can, using `definitionEpistemeRef` when a reference is needed. If the reference is missing or disputed, or several accounts fit, use §4.2.2. Include an exclusion or rejected neighboring reading only when it changes recognition or use under §4.1.

This gives the reader a description to inspect before broader comparison or a decision to apply its contents. A summary or excerpt can guide that choice, while its source reference allows the reader to check the defining account.

Reuse an already adequate identification. If the question instead concerns full boundary-claim classification, publication/view conditions, the Method’s semantics, cross-pattern selection or durable naming, use the pattern for that question.

### A.6.RSIG:2 - Problem

A missing or ambiguous recognition cue can leave the following questions unresolved:

1. One reader finds a boundary, method, interface, or pattern-local opening but
   cannot tell whether it is the right description to inspect.
2. An encountered carrier or public projection is misread as the defining `U.Episteme`.
3. Recognition cues drift into description semantics, workflow hints, graph
   metaphors, or lexical aliases that belong elsewhere.
4. Pattern-entry navigation is asked to identify the encountered description
   before the reader can begin pattern-language comparison.

### A.6.RSIG:3 - Forces

| Force | Tension |
| --- | --- |
| First-contact precision vs reader economy | The cue needs enough discriminating detail without turning every opening into a mini essay. |
| Neutral substrate vs local specialization | This pattern governs description-recognition signatures in general without absorbing pattern-entry discoverability, publication-face law, or boundary-claim routing. |
| Recognition vs semantics | The cue helps the reader recover the right description and defining `U.Episteme`, not silently redefine the description's full semantics. |
| Carrier/projection vs authority | An encountered carrier can help recognition without becoming the defining episteme. |
| Local wording vs controlled lexemes | Reader language remains usable without introducing uncontrolled aliases or shadow names. |
| Readability vs auditability | The signature stays usable by readers while remaining crisp enough for later review and boundary checking. |

### A.6.RSIG:4 - Solution

#### A.6.RSIG:4.1 - Recognition-cue discipline

*What did I find? What work could this description guide? Where is it defined? What would I have to check before using it?*

A recognition cue makes the description, its purpose and relevant applicability conditions recoverable, with a reference to its defining account. Identify the encountered carrier or projection when that distinction affects recognition.
Reject a nearby reading or wrong defining `U.Episteme` only when it passes F.19's
grounded-guard test: the rejected reading has an independent local ground, is
plausible for the intended reader, and changes truth, understanding, selection,
safety, stop, reliance, or action. Use the
smallest clear correction; do not invent an alternative to fill the cue shape.

Here "description-recognition signature" is a lower-case authoring and reading
discipline, not by itself a typed `U.Signature` or a new formal kind. A typed
declaration requires the applicable neighboring pattern's explicit conditions.

The encountered carrier or projection may help recognition; it does not become
authoritative merely by being encountered.

Point to the defining `U.Episteme` through the available publication. Identify the E.24.PUB publication occurrence separately when its identity changes which definition or use is available. The publication and its carrier keep their own identities.

Will the cue still identify the account where a reader actually encounters it? Take away everything that stays behind when the description travels. Keep what the reader can recover from the new surroundings and what they already know. If two uses now look alike but require different passages, restore the distinction there or show how to obtain it before choosing. If both lead to the same first inspection, defer the distinction until it matters. [What can drop out of an interface description?](02-a-6-rsig---recognition-signatures-find-the-defining-episteme.md#a6rsig52---system-side-anti-case-interfaceaccess-description-over-read-as-promise)

`A.6.RSIG` does not govern:

- general information architecture or search UX;
- documentation layout or publication-face selection;
- pattern-entry discoverability across a pattern language;
- the full semantics of the description itself;
- lexical repair, alias acceptance, or naming governance as such;
- graph ontology, workflow sequencing, or runtime route semantics.

#### A.6.RSIG:4.2 - When to expand a short recognition cue

**Reader-visible minimum.** Ordinary prose is sufficient when it makes these values recoverable:

1. what this description is for;
2. when it applies;
3. any exclusion that changes recognition or use;
4. which definitionEpistemeRef applies;
5. what nearby false reading or wrong defining `U.Episteme` to reject, when
   the grounded-guard condition in §4.1 holds.

**Expanded questions when needed.** Use the following questions when the shorter cue leaves a consequential recognition ambiguity unresolved. Existing prose can carry the answers; a separate form is optional.

```text
description_seen
encountered_carrier_or_projection
reader_viewpoint
case_signal_or_access_condition
applies_to
excludes
expected_first_recognition_gain
first_admissible_entry_stop_or_reroute
definitionEpistemeRef
projection_role_if_any
nearby_false_description_or_wrong_definition_episteme
```

Use the exclusion and false-neighbor fields only when the grounded-guard condition in §4.1 holds. The viewpoint field names the reader’s perspective; identify a formal U.Viewpoint episteme only when that separate relation matters.

The questions help distinguish the encountered description and its defining account from their publication or carrier when those differences affect the choice.

##### A.6.RSIG:4.2.1 - Minimal local repair and review sequence

Use this sequence when authoring or reviewing one recognition-signature repair:

1. Name the encountered description and the reader’s question.
2. Name the encountered carrier or projection if confusing it with authority is
   a live risk.
3. State the applicability and any exclusion needed to choose the description.
4. Name the defining `U.Episteme` to inspect first. If the reference is missing or disputed, use §4.2.2.
5. When the grounded-guard condition in §4.1 holds, name the nearby false
   description or wrong defining `U.Episteme` to reject.
6. State the useful next inspection or the missing basis that prevents it.
7. If that stop cannot be stated without A.6.B claim routing, publication-face law,
   lexical repair, or cross-pattern comparison, apply the appropriate neighboring pattern instead of
   stretching `A.6.RSIG`.

From the short cue, its available surroundings and the conventions the reader knows, derive which passages fit the question. If different first inspections remain possible, check what would justify choosing among them (§4.2.2). Which conditions in the cue does the cited passage establish? Check both directions. The cue may accurately quote the passage yet leave out a restriction the reader needs to choose. A cue can name all the right restrictions and cite a passage that establishes only some of them. Correct the cue or the reference and try again. For a question about actual unaided recognition, look first for records of the initial choice and help available then. Observe a new choice before revealing the passage only if that evidence is needed and the new occasion can answer the question.

##### A.6.RSIG:4.2.2 - Which account does a fragment point to?

A phrase can fit several descriptions, even in notes you wrote yourself. If you have none in mind, look for what the next sentence uses from the fragment. With an isolated note, start with a term it gives or the operation you cannot yet carry out. Search for that term, action or subject in the available instructions, or ask whoever supplied the note. A match suggests an account to inspect. Ask what you would have to identify first under each reading. What would you do with it, and what could you conclude? Find the first difference that matters to the work. Look for it in the surrounding text, an earlier draft or a record of the use. Include the edition if a change of meaning matters. [What is the comparison meant to settle?](02-a-6-rsig---recognition-signatures-find-the-defining-episteme.md#a6rsig53---episteme-side-worked-recognition-repair-method-description-applicability)

**To recover the source**, follow a reference known to have identified the source at the time or an established connection between the fragment and the defining account. Check the passage that supplies the operation and its conditions. For an earlier note, check when the reference entered the text. A later editor may have added it to recommend a method. If the connection is missing or several sources still fit, leave the origin open. A contradiction can disqualify a proposed source even when no alternative has been identified.

**To continue the work**, use the question you need to answer now to choose the account worth inspecting. You can supply a new pointer for that use even when the original source is unknown. If it matters who recognized the need, recover what the performer had already chosen before the pointer appeared. [A.15.11 §4.5](../07-cluster-a-v---constitutional-principles-of-the-kernel/27-a-15-11---make-methods-noticeable-in-work.md#a151145---try-the-intended-arrangement) covers the origin and use of the cue.

#### A.6.RSIG:4.3 - Common uses

Compare the recognition needed for a [boundary condition](02-a-6-rsig---recognition-signatures-find-the-defining-episteme.md#a6rsig51---system-side-worked-recognition-repair-boundary-presented-description), an [interface](02-a-6-rsig---recognition-signatures-find-the-defining-episteme.md#a6rsig52---system-side-anti-case-interfaceaccess-description-over-read-as-promise) and a [method](02-a-6-rsig---recognition-signatures-find-the-defining-episteme.md#a6rsig53---episteme-side-worked-recognition-repair-method-description-applicability). In each setting, recover the question before turning to the description. For each use below, follow §4.1 with just the words, conventions and references available at first contact. Derive what they identify and which alternatives they leave open.

- **boundary-description recognition**: can one reader recover what one
  boundary-presented description is for before the reader needs to classify its
  claims as L/A/D/E;
- **method-description applicability recognition**: can one reader recover
  whether one method description is the right description to inspect, reject, or
  compare for the reader's question;
- **interface/access-description recognition**: can one reader recover the
  right access or interface description without confusing it with promise,
  execution, or downstream effect semantics;
- **pattern-local recognition-signature case**: can one reader recover one
  pattern opening as the right first description to inspect before broader
  pattern-language comparison begins.

#### A.6.RSIG:4.4 - Neighbor boundaries

- use `A.6.B` when the reader needs to classify the boundary claims as `L/A/D/E`;
- `E.17.0` tests viewpoint/view membership; `E.17` publishes reader-facing forms of an already accepted engineering account;
  use `E.24.PUB` when publication occurrence, form, or carrier identity affects the recognition use;
- `E.10.D2` recovers description-episteme and specification-use distinctions;
  use `E.10` cues within `F.19` for wording, `A.6.P` for under-specified direct relations, and `F.18` for durable naming and its collision checks;
- `C.16.Q` repairs overloaded recognition or discoverability quality wording;
  `C.25` applies when the quality-family claim depends on several contributors that must be distinguished; a single-Characteristic claim stays with its direct Characteristic pattern;
- the relevant authoritative pattern body governs pattern semantics when the
  encountered description is one pattern-local opening.

The four-part split for pattern-local recognition is:

| Recognition concern | Governing FPF pattern or source | What it governs |
| --- | --- | --- |
| Generic first-contact description recognition | `A.6.RSIG` | The neutral cue shape: description, carrier or projection, definitionEpistemeRef, exclusions, and a false neighbor when §4.1's grounded-guard condition holds. |
| Local placement and form | `E.8` | How the pattern's `Problem frame` carries the first-reading role. |
| Local semantics | The pattern itself | The pattern's governed object, solution, consequences, and conformance law. |
| Cross-pattern comparison | `E.11` | Candidate patterns, tempting wrong patterns, reclassification of the reader's question, and expanded entry-disambiguation cases. |

#### A.6.RSIG:4.5 - When a neighboring pattern is needed

If the task requires a quality claim, typed signature declaration, reusable
description, or publication-face rule, use the neighboring pattern that governs
that object or claim, including its evidence requirements. The recognition cue
alone does not establish that result.

### A.6.RSIG:5 - Archetypal Grounding

#### A.6.RSIG:5.1 - System-side worked recognition repair: boundary-presented description

Draft cue:

> "The system shall reject invalid requests."

Why the cue is not enough yet:

- the reader cannot tell whether they are reading one
  law, admissibility gate, duty, work effect, or evidence statement;
- one summary page or local paraphrase can be mistaken for the governing
  boundary description;
- a reviewer can start arguing full semantics before identifying which
  description to inspect.

Recognition repair:

Which condition makes a request ineligible? Suppose the note cites the [boundary policy in A.6 §5.5](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a655---which-requests-should-appear-in-the-audit). `A-AC-1` gives a necessary header condition. Missing that header rules out entry. Having it leaves the other conditions to check. [A.6 §4.2](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a642---boundary-discipline-matrix-classify-by-a6b-the-boundary-norm-square) explains how to separate that condition from the duty to reject and any actual rejection.

1. `description_seen` = the note on rejecting invalid requests.
2. `encountered_carrier_or_projection` = one clause or excerpt where the
   description is seen.
3. `reader_viewpoint` = the perspective of a practitioner or reviewer deciding whether this is
   the right boundary description to inspect first.
4. `applies_to` = requests presented at the boundary under the declared
   admissibility conditions.
5. `excludes` = downstream effect claims, duty allocation, or evidence claims
   not stated by this description.
6. `definitionEpistemeRef` = for the header condition, the policy at the edition the note cites (`A-AC-1`).
7. `nearby_false_description_or_wrong_definition_episteme` = an evidence/work claim or
   a different routed-quadrant statement mistaken for the governing admissibility
   description.
8. `first_admissible_entry_stop_or_reroute` = the reader can now say "this is the
   admissibility description to inspect first"; if the reader needs to classify
   the boundary claims, inspect `A.6.B`.

#### A.6.RSIG:5.2 - System-side anti-case: interface/access description over-read as promise

Draft cue:

> "`POST /deploy` triggers deployment."

Plausible but wrong first reading:

- the reader treats deployment initiation as a guarantee of successful
  completion or of the whole deployment result.

Recognition repair:

1. `description_seen` = one interface/access description.
2. `encountered_carrier_or_projection` = one API excerpt or endpoint note.
3. `applies_to` = request accessibility, invocation form, and the stated
   deployment initiation under the conditions in the defining description.
4. `excludes` = success, completion, rollout, or downstream effect guarantees
   not present in the access description itself.
5. `definitionEpistemeRef` = missing from this cue. Obtain the deployed API’s applicable specification for `POST /deploy`.
6. `first_admissible_entry_stop_or_reroute` = inspect the operation clause for what an invocation starts and under what conditions. Check permission to invoke and any completion guarantee separately.

Suppose an automated deployment tool has to check what counts as acceptance of the request. In one API edition the service issues a job identifier only after accepting the request. In another it issues one on receipt, even for a request it later rejects. Both manuals use the same path. On the manual page the edition selector directs the tool's maintainer to the right clause. A search result quotes just the path and the response. Does the tool still have the edition from the request or the service configuration? If so, look up that edition. Otherwise recover how the service selects the edition, including any default. If both editions remain possible, that identifier alone cannot establish acceptance. [Restore the missing cue where it is needed](02-a-6-rsig---recognition-signatures-find-the-defining-episteme.md#a6rsig41---recognition-cue-discipline).

Use the applicable API clause to find what counts as accepting a request. Compare the responses possible after acceptance with those possible without it, including a rejection after receipt. Before inferring acceptance, establish that this response concerns this request and rules out every possible history in which it was not accepted. For a claim about a running deployment, check the evidence for that installation. When designing acceptance tests for the installation, [include a test of that use](../../dpfs/engineering-dpf-suite/syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). For a past request, check what happened on that occasion. For a new trial, use the clause to find when and how to invoke the operation. Check permission, run the authorised test and examine its result.

#### A.6.RSIG:5.3 - Episteme-side worked recognition repair: method-description applicability

Draft cue:

> "Use pairwise comparison."

Why the cue is not enough yet:

- the reader cannot tell whether the note applies to ranking alternatives,
  selecting one option, shaping a shortlist, or comparing method families;
- the method note can be mistaken for the defining `U.Episteme` of selection
  semantics;
- a team can prematurely choose `C.11` or `G.5` before identifying what the
  pairwise comparison is to determine.

Recognition repair:

With only the cue, first ask what the pairwise comparison is intended to determine. For the worked branch below, suppose the defining episteme supplies comparison under a declared comparator but no selection or publication rule. If the source also defines selection, recover and use that contribution.

1. `description_seen` = one method-description applicability note.
2. `encountered_carrier_or_projection` = one method-description note, pattern excerpt,
   or review comment that mentions pairwise comparison.
3. `applies_to` = comparison under a declared comparator set or characteristic
   family.
4. `excludes` = selection or publication rules absent from this defining description. Apply the governing pattern if either result is needed.
5. `definitionEpistemeRef` = the defining comparison or Method-description episteme identified from the source, which this short cue does not supply.
6. `nearby_false_description_or_wrong_definition_episteme` = selection/publication doctrine
   treated as if the method note had already settled it.
7. `first_admissible_entry_stop_or_reroute` = inspect the identified comparison description. Its applicability and any subsequent selection need their own conditions established.

**Example of returning to your own note.** You find “Use pairwise comparison” in your notes on replacing two reports. Which things were you going to compare?

* If you meant to check whether one report format includes every field in another, the pair consists of two sets of fields. Inspect the rule for inclusion in C.29.PO §4.2.
* If you meant to check whether a reviewer could still establish an earlier finding, take a run in which the old reports established it. Pair that run with one where the finding would be false or the test would not apply. Could both give the reviewer the same evidence after the change? For independent changes by several providers, inspect A.6 §4.7.1.
* If you were choosing which reporting rules to allow together, the pair could consist of two rules. Can one produce the same evidence as the other in circumstances that call for different answers? For a choice of action, a pair can miss a conflict. Ask whether one action works in every situation still open to the reviewer ([A.6.RO §4.2](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro42---what-could-look-the-same)). The supplier might have a choice even when the report layout stays the same. Recover the choices already open (A.6.C §4.3.1). To decide which to offer, [compare the rules one supplier could use](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro44---how-much-choice-can-one-supplier-keep) or [work back from a conflict involving several suppliers](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro45---what-agreement-would-let-several-suppliers-choose).

Suppose the next line reads “The fields can stay the same. Could the reviewer still tell which test failed?” That points to the reviewer's evidence. Were you checking an agreed replacement or choosing which alternatives to offer? Look for the proposal you were discussing. If the request names a single replacement to check, compare runs. You can now add “For each finding we need to retain, compare the runs the reviewer must still be able to tell apart. See A.6 §4.7.1.” A request to decide whether to let the supplier choose between two conventions calls for comparing rules as well. A [change of the reviewer’s question](../04-first-principles-framework-architectural-reference/16-fpf-reference-16---big-fpf-storylines.md#fpfreference1610---control-as-a-connected-transdisciplinary-construction) could change which conventions you can keep.

A new reference can help you now. To say which account you actually used, [recover its connection to the note](02-a-6-rsig---recognition-signatures-find-the-defining-episteme.md#a6rsig422---which-account-does-a-fragment-point-to). You might have devised the comparison before reading any of these accounts.

**When repairing a cue**, supply enough of the question to identify the operation. For a question about someone’s unaided choice, look for a record of what they tried with the original cue and what other help they had. If their first attempt is still to come and matters to the assessment, preserve it before supplying the repair. Return to [§4.2.2](02-a-6-rsig---recognition-signatures-find-the-defining-episteme.md#a6rsig422---which-account-does-a-fragment-point-to) to separate a useful pointer from evidence of an earlier choice.

### A.6.RSIG:6 - Bias-Annotation

A familiar label can attract the reader to the wrong account. The boundary, access and pairwise-comparison cases show why recognizing the subject and recovering the defining source must work together. A cue that already does this needs no additional form, alias or classification.

### A.6.RSIG:7 - Conformance checklist

- **CC-RSIG-1 First-contact only.** The pattern governs recognition of the
  right description, not the full semantics of that description.
- **CC-RSIG-2 Carrier/definition-episteme split.** A conforming description-recognition signature
  distinguishes `description_seen`, encountered carrier or projection,
  defining `U.Episteme`, and projection role when those distinctions affect
  recognition or use. The encountered carrier or projection may help recognition,
  but it does not become authoritative merely by being encountered.
- **CC-RSIG-3 Neighbor boundaries explicit.** The text states the conditions
  under which the recognition question calls for each relevant neighboring
  pattern in §4.4; use only the patterns that govern the current questions.
- **CC-RSIG-4 No kind inflation.** An ordinary recognition cue is not by itself a
  typed `U.Signature`; a task requiring a typed declaration uses the applicable
  neighboring pattern under §4.5.
- **CC-RSIG-5 Recoverable cue.** For a consequential recognition use, keep the description’s purpose, applicability, defining source and next inspection recoverable. Include viewpoint, carrier/projection distinctions, exclusions or a false-neighbor correction when they change the reading under §4.1.
- **CC-RSIG-6 No alias minting.** Query cues and ordinary phrasing do not by
  themselves establish a naming settlement or Bridge. Use `F.18` for naming
  settlement and `F.9` for a Bridge, each under its own conditions.

### A.6.RSIG:8 - Common Anti-Patterns and How to Avoid Them

- **Recognition-as-semantics.** The opening tries to define the whole
  description instead of making the right description recoverable. Repair by
  shrinking back to first-contact discrimination.
- **Carrier-as-authority.** A local excerpt, public projection, or retrieved
  fragment is treated as the defining `U.Episteme`. Repair by naming the
  encountered carrier or projection and the defining `U.Episteme` separately.
- **Boundary-routing collapse.** A boundary-description cue tries to absorb
  L/A/D/E-classified claim structure. Repair by classifying the boundary claims under `A.6.B`.
- **Pattern-language collapse.** Pattern-entry comparison is written as if it
  were just another description cue. Repair by routing cross-pattern selection
  to `E.11`.
- **Signature inflation.** Any recurring cue is treated as one typed signature
  object. Repair by keeping `description-recognition signature` lower-case
  unless one explicit promotion is justified.

### A.6.RSIG:9 - Consequences

A reader can identify the relevant defining account while leaving its full semantics, applicability judgment and any subsequent selection to the work that needs them.

The cost is recovering enough purpose, conditions and source identity to make that choice. Use the expanded questions only when the ordinary cue leaves a consequential ambiguity.

### A.6.RSIG:10 - Rationale

A recognition cue lets a reader choose what to inspect from the description’s stated purpose and conditions. The source reference then makes that first estimate checkable against the defining account. If the account does not support the cue, revise the cue or keep the choice unresolved; a recognizable label alone cannot settle the discrepancy. An adequate cue can finish this first-reading task without deciding whether the full Method is applicable or effective.

The same construction works for a boundary clause, an interface description or a Method note because each connects an encountered expression to a defining account and a bounded reading decision. Their domain meanings remain different. This shared relation explains the common questions without turning recognition into one universal entry or semantics pattern.

### A.6.RSIG:11 - SoTA-Echoing

How little can we say and still direct a reader to the right account? Try removing a detail. Could the remaining words and surroundings send the reader elsewhere, leave them with no reason to look or conceal a condition they need before relying on what they find? Check proposed omissions together. Among the versions tried, keep the shortest from which the intended reader, with the stated preparation and context, can still identify and justify the first inspection (§4.2.1). Recheck when the task, context, reader's preparation or available editions change.

| Recognition question | Source contribution | Connection to this pattern | Use and limits |
| --- | --- | --- | --- |
| What question will the reader bring? | Arango, *Living in Information* (2018), on digital places, and the [scope of ISO/IEC/IEEE 26514:2022](https://www.iso.org/standard/77451.html) on information needs and presentation. | **Adapt** in §§4.1–2. Identify the task and the context the reader actually has. | Designing a useful page leaves open what survives extraction. Check the fragment separately if it travels. |
| Which pointer looks worth following? | Budiu, [Information Scent](https://www.nngroup.com/articles/information-scent/) (2020), on the label, surroundings and prior knowledge. | **Adopt** in §4.1. Keep the context that does real work or restore its contribution in the cue. | A good estimate of relevance can still point to the wrong edition. |
| What can the reader expect? | Amershi et al. (2019), *Guidelines for Human-AI Interaction*, G1 and G2. | **Adapt** in §§4.1–2. State the use the description supports and the consequential limit. | Guidance for human interaction does not establish recognition by an automated reader. |
| Which edition supplies the operation? | GitHub publishes [descriptions by product and version](https://docs.github.com/en/rest/about-the-rest-api/about-the-openapi-description-for-the-rest-api) and [uses its description in contract tests](https://github.com/github/rest-api-description#contributing). | **Adapt** in §§4.2.2 and 5.2. Recover the edition in force for the call. A change in publication format alone may leave the operation intact. | The extra lookup matters when two editions make different claims. Even an applicable description cannot tell us what happened in a particular run. |
| Did the reference settle the question? | Lewis et al. (2020), [retrieval for generation](https://arxiv.org/abs/2005.11401), [Liu, Zhang and Liang](https://arxiv.org/abs/2304.09848) (2023) on citation recall and precision, [Gao et al.](https://aclanthology.org/2023.emnlp-main.398/) (2023) on citation quality. | **Adapt** in §4.2.1. Check what each cited passage supports and which assertions still lack grounds. §4.2.2 distinguishes support now from evidence of earlier use. | **Reject** retrieval alone as proof of either. Check also for a condition lost from the cue, which checking only its assertions can miss. |
| Did readers find the right account? | Alexander on user testing in Lippell, ed., *Taxonomies* (2022), ch. 6, and Riehle, Harutyunyan and Barcomb, [Pattern Discovery and Validation](https://arxiv.org/abs/2107.06065) (2021). | **Adapt** in §§4.2.1 and 5.3. Keep distinguishing terms stable. Check records of the choice and the cues available at the time before deciding whether a new observation could resolve a remaining question. Use §4.4 for a naming change. | A successful reconstruction can justify a wording repair. Claims about ease or frequency need observations of the intended readers. |

### A.6.RSIG:12 - Relations

- **Builds on:** `A.6`, `A.6.P`, `F.18`, `E.10`
- **Does not specialise:** `A.6.0` / `U.Signature`; it uses "signature" only in the lower-case cue-pattern sense unless an explicit neighbouring pattern promotes the structure into a typed declaration.
- **Neighbors:** `A.6.B`, `A.6.C`, `E.17.0`, `E.17`, `E.10.D2`, `C.25`, `C.16.Q`
- **Supports:** `E.11` as the pattern-language application above this neutral substrate

### A.6.RSIG:End
