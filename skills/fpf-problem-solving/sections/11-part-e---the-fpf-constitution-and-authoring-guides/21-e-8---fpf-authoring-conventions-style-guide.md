## E.8 - FPF Authoring Conventions & Style Guide

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative (unless marked informative)

### E.8:0 - Use this when

Use `E.8` when you are writing, revising, or reviewing one FPF pattern and need to know what shape, voice, reader-recognition function, and assurance material the pattern must carry before it can be treated as mature FPF text.

For the whole account of an FPF, DPF, or LPF and its substantive profiles, reuse the twelve content functions through `E.8:4.1.4` and `E.11.PFP:4.7`.

Those functions guide the explanation at each selected scale; the individual-pattern heading grammar remains the form for individual pattern bodies.

Use it especially when a draft is technically correct but hard to use: the cold reader cannot tell when to apply it, what action to take, what mistake that action prevents, which related pattern defines or constrains a specific outside claim, or which assurance material is informative rather than the first user-facing guidance.

**Not this pattern when.** Use `E.9` when the main work is deciding why FPF should change and how that decision is distributed across patterns. Use `E.19` when the main work is an admission or refresh review. Use the local domain pattern when the question is what FPF says inside that domain rather than how a pattern should be authored.

#### E.8:0.1 - What goes wrong if missed

A pattern can satisfy a checklist and still be practically unreadable. A draft may open with package architecture instead of a recognisable working moment, bury its payoff, hide the pattern that defines or constrains a specific outside claim, or let assurance prose silently replace the reader-facing claim.

The result is a formally neat text that authors can defend but practitioners cannot reliably use.

#### E.8:0.2 - What this buys

`E.8` gives FPF authors a shared pattern shape and authoring discipline: recognition text first, assurance text second, canonical sections present, terminology kept stable, SoTA used as current practice grounding rather than decoration, and practical consequences visible before a reader has to reconstruct the architecture.

**First useful move.** Recover the practitioner’s question, its scope and the work it calls for from the initiating material and the practice itself. Do this as you choose the governing question and working title. When the same subject gives rise to different commissions, use [§4.2.1](21-e-8---fpf-authoring-conventions-style-guide.md#e8421---recognition-text-and-assurance-text) to choose the starting materials and sufficient result for each. Develop the contribution that would answer it. For a Method, try the work from the material the practitioner will have. At the first unfamiliar step, show how to begin and why it works within the stated limits. Where they must choose, show how to make that choice on what they can learn in time. Where it depends on a fact, a preference or an undertaking, show how to establish that ground in the practice (§4.2.1.1). For a definition, boundary or relation, establish what it distinguishes and which judgement depends on the distinction. For a reusable method, first account for the work across its intended range. Which relations make that work possible, which choices are still open and how can the reader settle them? A case may suggest the method. Establish what warrants its use beyond that case. Apply §4.2.1.3 while the choice of subject is still open to determine how its grounds reach the promised use. Choose the first operation by the contribution it makes to that work. Put the working situation, that operation, its practical payoff, the ordinary boundary and the nearest heavier assurance condition into the recognition text.

**Solution and working move.** `Solution` gives the pattern's conditional answer to its `Problem frame`, `Problem`, and `Forces`: what the reader should do or decide, under which conditions, what result to seek, and when to stop or return.

A **working move** is ordinary reader-facing wording for one such action or judgement. Reserve `U.Move`, dated `U.Work`, and `U.Transformation` for claims that assert those admitted objects.

`E.11.PUA` governs applying a selected `Solution` far enough to supply the contribution the original work needs, and using its result in that work. When alternatives are formally qualified under `A.22.CGUS`, call them `continuation candidates`; `E.18.3` applies only when the selected CGUS uses a qualifying transformation-flow substrate.

**Move wording in pattern prose.** In ordinary prose, say **recommend this pattern use**, **coordinate these uses**, or **show their total order** when those are the claims being made.

When the durable governed object matters, use its exact published designation under `E.11.PUR`: `PatternUseRecommendation@Context`, `PatternUseCoordination@Context`, or `PatternUseSequence@Context`. The suffix is retrieval wording, and the sequence designation requires an admitted total order for the named use.

For any other claim, recover the relation under its governing pattern. State what cited content contributes and use `E.10.MOVE` when the current relation remains unclear.

**Cheap stop.** When the reader can recover the situation, first useful operation, payoff, boundary and assurance condition, the opening may be complete. Follow the explanation through the work the reader came to do. Where the task entrusts a choice to the reader, can they find how to make it even if the opening gave the answer? A short direct answer can complete a short commission. Use conformance material to verify that guidance. Do not let it replace the guidance.

**FPF-governed wording extension.** Add heavier assurance, conformance, SoTA, or relation material only when it changes correctness or use: it repairs a false claim, stabilizes the primary `EntityOfConcern`, supplies a missing concrete contribution, grounds a practical payoff, or states a limit on what the reader can establish or do.

Cite the pattern that defines or constrains the value at issue.

When an authoring pass claims quality improvement rather than ordinary drafting, keep these pattern responsibilities distinct.

`E.22` frames the improvement-oriented quality-evaluation question. The object-under-improvement evaluation such as `E.21` or `E.9.DA` supplies value meanings and stop meanings. `C.16.Q` repairs overloaded quality and evaluative-characterization wording. `C.25` carries engineering quality-family endpoints when those endpoints are claimed. `E.23` governs any repeated quality-improvement method.

Closing checklist rows or satisfying a review profile is not by itself quality improvement.

When a pattern claims practical payoff through a visible score or other proxy, name the intended value and the relation by which the proxy bears on it. If the proxy is being treated as the value itself, apply `E.13` before admitting the payoff claim.


**Quality or projection evidence placement.** Development, quality-review, projection, assembly, and landing evidence belongs in its own evaluation, review, projection, or release carrier rather than in the pattern body. Keep it in a pattern only when that work is the pattern's declared `EntityOfConcern` and intended-reader use.

A Part E pattern may govern FPF authoring, review, evaluation, entry, or publication, but it does not narrate the development of its own current version. Judge placement by the sentence's use, not by a blacklist of words.

**Pattern positions across coupled flows.** During drafting, `E.21` questions may guide a focused author-side check. An overall pattern-quality conclusion requires an independent `E.21` evaluation for the declared use. An admission or refresh question uses the applicable `E.19` review. Give the reviewer access to the initiating request or governing practice and to changes that affect the practitioner’s work. The reviewer can then decide what the author’s proposed checks establish for that work (E.19:4.1).

Keep their objects and evidence distinct even when an applicable flow relation connects drafting, review, publication, use, and later refresh. A publication may guide or constrain later Work. Assert the actual Work and its evidence only through the patterns that admit those claims.

**Maturity rule.** Section completeness is not pattern maturity. A pattern matures when its `Problem frame`, `Solution`, `Archetypal Grounding`, boundaries, source/SoTA use, relations, consequences, and conformance checks all point to the same usable action guidance for the declared reader and use.

If the reader still needs the DRR, source notes, campaign handoff, or author memory to know what to do, the pattern is not mature for that use.

**Primary EntityOfConcern in plain terms.** The primary `EntityOfConcern` of `E.8` is the authored FPF pattern: its canonical sections, reader-recognition function, wording discipline, examples, rationale, anti-patterns, SoTA-Echoing, and relations.

**Primary working reader.** The first reader is an FPF author or reviewer shaping pattern prose for later practitioners and managers. The downstream practitioner is the reader the pattern must ultimately serve, so the authoring guide must model the same recognition discipline it requires.

#### E.8:0.3 - Pattern Kind In Plain Terms

An FPF pattern supplies action- or judgement-guiding content for a recurring working situation. In ordinary phrases such as “use this pattern” and “apply this pattern”, the acting participant is the agent applying the pattern. The pattern supplies guidance for its work.

Call the pattern content a `U.MethodDescription` only when it describes one independently admitted `U.Method` under A.3.2 and that distinction matters to the current claim. Keep the Method and its description episteme separate.

A `Solution` can guide future action or help choose a Method without establishing that any dated Work has happened. The intended reader, an actual performer System, local system-role classification, assignment, capability, responsibility, authority, result, and Transformation remain separate whenever those claims are current.

When a pattern or worked case does assert dated `U.Work`, identify the actual performer Systems at the scale of the Work being claimed. A library service can carry out a retrieval as a whole. To attribute a particular selection or check to a member of that service, establish that member’s action. For each performer named by the claim, recover the A.13 core, including its admitted `U.System`, local agential kind and criterion, classification, obtaining assignment, scope, working situation, window and adequate evidence. Add a characteristic profile only when its own receiving use consumes it.

Then independently admit the Work under A.15.1 from its performance history, enacted Method, time, and containing System. Add F.6 afterward only when the pattern also needs precise assignment-bound attribution through that same assignment.

A short practitioner sentence may omit identifiers unused by its receiving claim only when every relation the claim consumes remains recoverable.

`Pattern application` is ordinary shorthand for user-side use: the agent applying the pattern recognizes the situation and uses its `Solution` to choose the next action or judgement. The pattern body is description-side guidance. Assert a performer, assignment, dated `U.Work`, result, or `U.Transformation` only when independently established and material to the receiving claim. A `Conformance Checklist` checks the authored description and evidenced use but does not replace the `Solution`.

The pattern's main job is constructive action or judgement guidance. In the opening `Problem frame` and `Solution`, state the primary `EntityOfConcern`, first admissible move, first useful result or practical delta, and the conditions needed to understand that entry.

Develop the grounds and connections needed to understand, choose, adapt and combine the guidance in the full explanation. A first useful move is an entry into that explanation, not its completeness criterion. Auditability, conformance evidence and the rationale for packaging the pattern must not displace its subject.

The subject's own argument is part of the useful contribution: retain the premises, reasons, consequential inferences and limits needed by the declared reader, even when one principle grounds several different moves. Repeat a distinction from another source when the reader needs it to follow or use the argument here. Otherwise refer to the supplying explanation. State what this pattern governs. Do not surround it with an unbounded catalogue of other things.

Name an FPF object by its known kind and state the relation the sentence uses. For a neighbouring pattern, state its concrete contribution and cite the PatternID. Identify an exact episteme, `ClaimGraph`, edition, or relation assertion only when that identity changes the receiving use.

Put detailed discovery in its dedicated carriers, including README, ToC, `E.11`, and keep compact pattern relations late in `Relations`. Do not repeat the same boundary or reference family in small prose variants.

Use `E.8` to keep the pattern's positive subject and action guidance first. Apply `F.19` on the first draft and to each changed natural span. Its connected reading covers semantic completeness, the contribution and ordering of expressions, preservation of kinds and useful content, and verification through the uses affected by the change. Where a conclusion depends on holon composition or model abstraction, use F.19:4.3.1.1 on the explanation and on any mantra offered for separate use. If the grounds establish the conclusion only for a case or subclass and the pattern promises it more generally, use C.39.GA to restore the missing inference where the practitioner needs it.

For FPF authoring, `E.8` adds the pattern-specific question: can the intended reader still recognize this pattern's `EntityOfConcern`, working situation, first action or judgement, first useful result, and the limit on that judgement or action before optional modeling and assurance? Trace that path in the body from the stated preparation, without the author’s private knowledge (§4.2.1.1). `F.19` follows the connected passage back to the work the reader was asked to do, including a change of subject, composition scale or model abstraction across paragraphs. Do not copy its method, regression table, or result boundary into a local authoring profile.

If the `F.19` reading leaves an FPF value unresolved, take the applicable `E.10`, `E.10.ARCH`, `E.10.ROLE`, `A.6.F`, `F.18`, or subject-pattern route and state that source's concrete contribution. Ordinary PatternID citation and “use this pattern” wording remain ordinary. Use an identity-bearing MethodDescription or dated Work claim only when the selected route requires it. Keep development and release evidence outside practitioner guidance unless rewritten as the user's action or boundary.
When an action-adjacent pattern classifies wording or another semio-facing object, connect that classification to the reader's current action. State the admissible use now and any independently grounded boundary that changes that use. Route any other live claim to the FPF pattern that defines or constrains it.

`Semio-Echoing` is admissible only for one grounded wording-use overread that affects what the reader understands, concludes or does (§4.2.4) or where the claim applies. Keep the pattern's own `EntityOfConcern`, positive move, and result primary. Use a thin cue to the subject pattern only when its contribution is needed. Do not add a generic counterreading catalogue.

### E.8:1 - Problem frame
FPF grows through patterns written and revised by authors from many
disciplines. Without a shared structure, practitioner-facing use order, and
semantic writing discipline, the framework would fracture or become formally
uniform but harder to use, violating Pillars **P‑1 Cognitive Elegance** and
**P‑2 Didactic Primacy**.

### E.8:2 - Problem
*Structural drift*, *stylistic fragmentation*, and revision by visible proxies
rather than working use threaten five qualities:

1. **Comparability** – readers lose a way to match corresponding sections when patterns lack common
   headings.
2. **Narrative cohesion** – prose swings from dry jargon to informal
   blog style.
3. **Practitioner use across revisions** – cleanup can erase the recognizable
   situation, first action or judgement, first useful result, ordinary boundary,
   or affordable stop while leaving a tidier-looking text.
4. **Semantic and relation clarity** – generic heads, false agency, imprecise
   neighboring-pattern contributions, and drifting package or relation words can
   change what the prose asserts or what a reader may do.
5. **Reviewability after guidance** – missing or misplaced grounding, boundary,
   SoTA, conformance, assurance, and publication-reference material can hide a
   defect or replace the positive guidance it is meant to verify.

### E.8:3 - Forces

| Force | Tension |
|-------|---------|
| **Uniformity vs Expressiveness** | How can a consistent template leave authors in different domains free to express their subject? |
| **Rigor vs Readability** | How can engaging prose retain formal precision? |
| **Brevity vs Completeness** | Patterns need to stay concise while including the required safety subsections. |

### E.8:4 - Solution — One template, enriched by style principles

#### E.8:4.1 - Canonical Pattern Template
Within each pattern, the **canonical** section headings **SHALL** appear in the order below.
For each **canonical content section heading (1–12)**, the `<Title>` component in `<FullId> - <Title>` **MUST** start with the canonical section title or its explicitly accepted alias (case-insensitive match; canonical capitalisation preferred). An optional clarifier after an em dash is allowed (e.g., `Solution — …`).
The mandatory **Footer marker** (section **13**) is the final sentinel and is governed by **H-9** rather than the standard `<FullId> - <Title>` shape.

**Extensibility.**
Authors **MAY** add sections. Prefer expressing them as subsections under the nearest canonical section. If an additional pattern-level section is necessary, it **MUST NOT** delete or reorder the canonical sections and its title **MUST NOT** shadow a canonical title.

**Mandatory vs optional.**
* Canonical sections **1–13** are mandatory in every pattern.
* Canonical sections carry content. Authors must not use omission placeholders as section substitutes. When a section is intrinsically small, write the smallest content-bearing grounding, misuse, boundary, or reduced-case statement that preserves the section's function.
* **First substantive authoring seed.** The first non-empty authored body of a pattern **SHALL** already instantiate the canonical section frame by value: title line, header block, canonical sections **1–13**, and the footer marker.
* **Pattern maturity.** The canonical frame establishes where to write each contribution. Each content-bearing section serves its declared function. Before a pattern is used for publication, teaching, enterprise or ordinary practice, or relied on for admission, integration or release, the connected pattern must let the reader recognize the situation, perform the promised work, recover the necessary grounds and boundaries, and understand the consequences and relations that affect that use. Ground the account under E.7 and explain source contributions where they bear on it. Keep the footer as the specified end marker.

  A maturity or overall pattern-quality claim needs an independent complete `E.21` result for its declared use; an author-side provisional pass or focused repair check does not supply that result. A bounded repair or publication-preservation conclusion uses the checks required for its own question.

  A file with correct headings, thin bullets, scenario labels, or compressed DRR recap remains a pattern seed until the required content is present. A package that keeps it as a seed can mark it `seedOnly`.
* Recognition openings and first-minute working guidance belong **inside** that canonical frame. Place any retained pre-template entry material there as well. Authors **MUST NOT** start with a separate opening memo and defer the canonical sections, `Conformance Checklist`, or footer marker to `E.19`, assembly, or review repair.

**Template:**
- **Title line:** `<hashes> <FullId> - <Title>`, with an optional `(informative)` note. Use the ASCII space-hyphen-space separator from H-2.
- **Header block:** Type, Status; optional Normativity override.
1. **Problem frame**
2. **Problem**
3. **Forces**
4. **Solution** (Develop the answer to the working question through to the result promised in the Problem frame. For a Method, explain why the Method works across its claimed range and how the practitioner recognizes the conditions that change the work, makes the choices it calls for, connects the contributions and establishes when the work is complete. For a definition, distinction or relation, develop the grounds and consequences the promised judgement requires. Keep the argument usable without examples.)
5. **Archetypal Grounding** (E.7. Work through an application of the rule. Show how to recognise the relevant relation and what to do with it. A short comparison can suffice. Keep the argument for the whole range in Solution and the examples here.)
6. **Bias‑Annotation**
7. **Conformance Checklist**
8. **Common Anti‑Patterns and How to Avoid Them** (grounded misuse, text-invited misreading, or a decision-relevant non-use boundary under `CC-SG.11`)
9. **Consequences** (Explain what using the pattern changes for the practitioner named in the original commission and how far the grounds for that change reach. If a worked case also shows an effect on another participant, identify whose work it changes and under what conditions.)
10. **Architectural Rationale** (`Rationale` is an accepted title for the same function)
11. **SoTA-Echoing** (what warrants the claimed standing of the proposed answer at comparable effort or what leaves the comparison open, and what to adopt, adapt or reject in the Solution)
12. **Relations**
13. **Footer marker**

**Footer marker.** End each pattern with a single visible sentinel heading line by itself: `### <PatternId>:End`. The marker remains visible even when editors strip or display HTML comments. When you need the complete pattern and the passage lacks that marker, look for the missing end. The footer marker is content-free. **Do not** place prose under it.

*Note.* Pattern boundaries are still parseable by scanning for the next pattern heading (`## …`), but a `:End` marker helps retrieval pipelines (and LLM prompts) recognise the end of a pattern. If the task requires the whole pattern, check that the passage starts at its heading and includes all intervening material from the requested edition.

##### E.8:4.1.1 - Heading & ID discipline (human tooling + retrieval)
FPF is often consumed through full‑text search and retrieval (RAG). A reader or an LLM may see a subsection without its parent headings. Headings must therefore be **self‑identifying**.

The following grammar governs Markdown publication forms authored under this E.8 edition. Its heading levels, separator and sentinel spellings are necessary subject conditions under E.5.1; they do not make the represented conceptual objects depend on Markdown.

**Markdown without raw HTML.** Markdown publications in FPF Library, and other Markdown publications governed by this profile, **MUST NOT** contain raw HTML elements or comments, including empty anchors and HTML used for layout. Use Markdown headings, links, tables and images, with the mathematical notation declared by the publication.

Show literal HTML discussed by the text inside code spans or fenced code blocks. Such code, mathematical angle brackets and Markdown autolinks are not raw HTML markup.

The restriction covers complete publications, including framework editions, non-framework References, Readmes and other Library entry material. Preserve information when converting an existing presentation; removing a tag does not justify removing the content it presents.

**H-1 (Heading shape).** Every pattern heading and every subsection heading inside a pattern **SHALL** follow:
`<hashes> <FullId> - <Title> (optional note of non‑normativity)`

*Exception.* The **Footer marker** is a sentinel heading and is governed by **H-9**, not by the standard `<FullId> - <Title>` shape.

**H-2 (Heading separator).** The canonical separator is ASCII space-hyphen-space, as in `<FullId> - <Title>`.
Previously authored headings may use Unicode separators, as in `<FullId> – <Title>` or `<FullId> — <Title>`. Tooling **SHOULD** treat these as migration candidates, and authors **SHOULD** migrate touched headings to the ASCII separator in H-2.

**H-3 (FullId).** `FullId` is the complete address used by this heading grammar.
For a **pattern heading** it is the PatternID.
For **headings inside a pattern**, append dot-separated ordinal section numbers after the colon (`:`).
*Exception:* the Footer marker uses the reserved sentinel token `:End` as defined in **H-9**.
The colon (`:`) is **reserved** for section paths and **MUST NOT** appear in PatternIDs.

**Retained published addresses.** When repairing an already published heading, preserve its established address and the contribution it denotes. An existing non-ordinal address is a compatibility exception, not a form for new addresses. Establish that exception from the exact earlier publication and its target; a permissive parser match does not establish it.

An absent address receives a new ordinal address chosen by the source author. A local component, clause or extension name remains its own declaration under H-10; it does not by itself supply the missing subsection address.

PatternID segments may be numeric or mnemonic. When the surrounding text identifies the framework, the complete PatternID identifies one pattern in that framework. The shape of its segments does not by itself state the pattern's title, meaning, Part, publication position, dependency, Method relation, or use order. A mnemonic segment may help recognition but does not define the pattern.

Whether a PatternID stays with a changed pattern is an authoring decision, not a grammar decision. For a DPF, use `E.4.DPF`. Use `E.11.PFP` to show current publication position separately. When the surrounding text does not already identify the framework, name the framework together with the PatternID. Add the edition when the reference must select the body published in one edition.

**H-4 (Ordinals).** Ordinals in section paths **SHOULD** track the canonical template numbering (**1 = Problem frame**, …, **13 = Footer marker**) to maximise cross‑pattern comparability. During refactors or in previously authored patterns, ordinals **MAY** be local. In that case, the **canonical section title at the start of `<Title>`** is the semantic key. Readers and tools **MUST NOT** infer section semantics from the ordinal alone.
`Architectural Rationale` is the preferred title of the Rationale function. `Rationale` remains an accepted alias. Both identify one canonical content section, so a pattern carries exactly one of them.

When an existing heading is retitled, repair title-dependent links and direct consumers under `E.8:4.1.2`; retaining its ordinal alone does not preserve a Markdown return.

**Keep addresses through change.** Inserting, moving or retitling a subsection does not assign its address to a different contribution. Keep existing addresses when their contributions continue. Give a new contribution an unused address. Do not renumber unaffected subsections to restore display order or reuse a retired address for different content. For a genuine replacement, split or merge, decide which contribution continues and state which returns have changed or remain unresolved.

For an insertion, choose an unused address even when presentation order then differs from numerical order. See [§5.5](21-e-8---fpf-authoring-conventions-style-guide.md#e855---keeping-addresses-and-explaining-references) for an insertion and the use of the heading grammar.

Before publication, compare the earlier and revised targets, preserve the earlier carrier fragments through compatibility facilities permitted by the selected publication form and supported by the access route, and update maintained direct links. Test duplicate-title suffixes and alias collisions as well as visible FullIds.

A saved link must return to its intended contribution or expose that the return is unresolved; reaching a different heading silently is a failure. The author judges the contribution. A link checker can verify the declared correspondence.

*Note:* the Footer marker is exempt from ordinal encoding. It uses the reserved token `:End` (see **H-9**).

**H-5 (Where kind and normativity are declared).** Pattern **kind** **MUST** be declared in the **Header block**, not encoded into the heading text. Normativity (**normative** or **informative**) **MUST** also be declared in the Header block when it deviates from the default.

If readers need a reminder of normative status, authors **MAY** add a short parenthetical note at the end of the heading. They **MUST NOT** use square brackets for these tags.

**H-6 (Heading levels).** Heading levels **MUST** preserve a fixed offset between structural layers (Part or Cluster (flat) → Pattern → Pattern sections):
* Part and Cluster headings **MUST** use `#` (level 1) across the file.
* A Pattern heading **MUST** use `##` (level 2).
* Inside a pattern, each nested section **MUST** add exactly one `#` per level.

**H-7 (Ellipsis discipline).** Authors **MUST NOT** use **three consecutive dots** (`...`) as punctuation in headings or narrative prose. Authors **MUST** use the Unicode ellipsis `…` (U+2026) instead. For editorial elisions in quotations, authors **SHOULD** prefer `[…]` to make the omission explicit and distinguish it from retrieval truncation.
*Exception:* literal three‑dot sequences that are part of an external language’s syntax **MAY** appear **only inside code spans or fenced code blocks**.

**H-8 (Normative keywords).** The key words **MUST**, **MUST NOT**, **REQUIRED**, **SHALL**, **SHALL NOT**, **SHOULD**, **SHOULD NOT**, **RECOMMENDED**, **MAY**, and **OPTIONAL** are to be interpreted as described in RFC 2119, as clarified by RFC 8174 (only when capitalised). Authors **SHOULD** avoid informal deontic phrasing (“need to”, “is required to”) in normative clauses.

**Deontics vs admissibility.** Use RFC keywords only for **deontic obligations** governing what an agent can choose to do or omit, for example when authoring, reviewing or implementing a pattern. A rule can specify how tooling is to behave or what a published pattern or companion text must contain. When responsibility matters, identify who has to provide or check it. To judge the result, inspect the actual behaviour or text against the rule. Do **not** use RFC keywords to state **definitions**, **structural invariants**, **typing rules**, or other **admissibility conditions** of the modeled world.

For a mathematical constraint, use `Definition:`, `Invariant:` or `Well‑formedness constraint:` as appropriate. State what is true of the objects or how to tell which ones qualify. Express this as a non-deontic predicate, with formal quantifiers where useful. Give an instruction or obligation its own wording. For cardinality, prefer counts to “mandatory” or “optional”. Write, for instance, `cardinality 1..1 (total)`, `0..1 (partial)` or `0..n`. In the instructions for a practitioner, say what counts as one, how to tell which entries refer to the same thing and what the number lets them do.

For an invariant, say which property of which objects must survive which changes. Identify the points at which it must hold. For a sequence, establish it at the first such point and show how every allowed passage to the next preserves it. Check the intervening states too where the claim covers them. For a result to be achieved, show how to reach it. A method can respect every restriction and never finish. Retain the precise constraint where the work calls for it.

**Admissibility predicate discipline (recommended shape).**
When expressing admissibility or validity constraints as predicates (`Definition:`, `Invariant:`, or `Well‑formedness constraint:`):
* Authors **MUST NOT** use RFC keywords inside the predicate block.
* Authors **SHOULD** give each predicate a stable identifier and short name, so that Conformance Checklist items can reference it without re‑authoring the rule.
* Authors **SHOULD** write the constraint as a declarative predicate with a truth condition, adding quantifiers where useful.
* If the constraint needs to be checked as part of pattern conformance, authors **SHOULD** reference the predicate identifier from the Conformance Checklist, and state validator behaviour when relevant, rather than duplicating the predicate with RFC keywords.

**H-9 (Footer marker sentinel).** Footer marker **SHALL** be a single heading line whose `FullId` is the pattern ID followed by the reserved sentinel token `:End` (no ordinals, no title, no square‑bracket tags):
`### <PatternId>:End`
Apart from a retained published address under H-3, it is the only allowed heading *inside* a pattern whose section token is non‑numeric. It **MUST** be the final line of the pattern and **MUST NOT** carry any prose. Tooling and readers **MUST** treat it as a boundary sentinel, not as a semantic section.

**H-10 (Publication-token classification and addressability).** Before emitting an FPF-governed token as a reference, authors **MUST** classify it under exactly one of these seven E.8-local publication-token classes and use the matching form:

- `PatternRef` uses one PatternID to name a pattern that continues across editions of the framework identified by the surrounding text. In the assembled publication being checked, it resolves to one complete H2 body, one matching `:End`, and a truthful ToC status for that PatternID. A reference intended to select the body published in one edition also names that framework edition. A structural checker may verify and report publication conformance but does not establish the pattern's identity, status, or authority.
- `PlannedCatalogEntry` names an explicit future catalogue commitment. It has no current pattern semantics, governing force, prerequisite force, or addressable body. A useful prose mention **MUST** say `planned` or `future`, and a current semantic dependency **MUST** cite existing content that supplies the needed definition, constraint, test, method, or other rule, or state the current gap.
- `SectionRef` names one exact heading path inside one current pattern, one framework publication unit declared under `E.11.PFP`, or one non-framework Reference declared under `E.11.DSG`. Authors and tooling **MUST** read the complete section identifier and its declared scope before examining any substring. A reference to a document section does not declare a pattern.
- `LocalDeclaredId` names an exact declaration within one pattern, such as a conformance clause, component, interface row, or predicate. Its scope is local unless an explicit stable anchor or a separate promotion decision establishes wider use.
- `LocalAlias` names a declared compatibility alias and resolves to its declared canonical local target.
- `PatternFamilySelector` selects a navigable pattern family using canonical spelling `<base>.*`. It requires a current base pattern and at least one current matching member and **MUST NOT** stand in for one exact governing target.
- `NonReferenceToken` classifies a schematic example or ordinary local prose/code that neither occupies a reference-bearing position nor declares a local public ID. This class denotes no reference. Key-like typography or backticks alone do not change that class.

A portable reference **MUST** let the reader recover the intended document within its publication set and the intended contribution from the reference and the context that travels with it. Preserve the complete PatternID or SectionRef when the contribution has one. Add the publication set, the document's full title or its explicitly declared `DocID` only where that identification is not already unambiguous. Do not repeat a qualifier that the complete address and retained context already supply.

Resolve the complete address under its declarations. Supply a document qualifier when the context leaves a choice of documents open.

A DocID identifies a whole document. It is not a new PatternID, an edition identifier, a publication-unit identifier, a globally unique name, or an eighth publication-token class. An existing framework code may serve as its DocID only through an explicit declaration.

A whole-document reference needs only enough information to identify that document. A reference to an ordinary unnumbered heading adds its title without inventing a PatternID. Name a selected edition separately when its exact published body matters. When extracting a fragment, restore any identifying context that will no longer accompany it.

A URL, file path or service locator is an optional projection to an access carrier, not the portable reference's identity. To resolve a reference, recover the document and publication set from the complete reference and retained context, then match the complete local address or named unit in the available text.

A catalogue may associate those declarations with current carriers. A changed carrier does not change the reference. Preserve any more precise valid SectionRef already stated in a link's visible label even when the URL lands at its enclosing body.

If the document, target or requested edition cannot be recovered unambiguously, report that unresolved reference rather than silently substituting another document, section or edition. These requirements add no URI syntax, HTML anchor or service API.

Resolution and checking are declaration-first and context-sensitive. Authors and tooling **MUST NOT** split complete SectionRefs, strip a local-ID prefix, promote a local symbol by visual resemblance, or replace these classes with an ignore list. An unresolved token in a reference-bearing authoring form is an error. Ordinary code or local wording is not silently upgraded to a reference.

**H-11 (Assembled Part boundaries and title agreement).** In the assembled publication, every compact ToC Part label **MUST** be a bold separator with a blank line on both sides, not a duplicate structural Part heading. Its title and ASCII space-hyphen-space separator **MUST** agree exactly with the corresponding `# Part <letter> - <title>` body heading. A reserved body Part that has no compact ToC table, including current Part H, does not require an empty compact label or table.

`Problem frame` names the working situation. Generic `Context` and universal `U.BoundedContext` do not identify the actual value a claim needs.

For each use, go directly to the rule that supplies the needed value. Recover source-local meaning through `F.0.1`, use `F.1` to select sources that can affect the answer, its grounds or limits, state `ClaimScope` through `A.2.6`, and use `A.1.1` for an admitted bounded-model use.

Add `F.17` only when a durable address or basis relation is needed, `F.9` only for an obtaining Bridge between two exact local senses, and the applicable plane relation for a `ReferencePlane` claim. Otherwise leave the relation unasserted rather than inferring it from a shared word, source, or context.


##### E.8:4.1.2 - Preserve Pattern Use Value Across Material Revisions

A revision is material when the change can alter what a working reader recognizes, does, obtains, or must stop doing, regardless of whether the change is labelled as cleanup, clarification, terminology repair, or ontology alignment. Treat the revision as material when it can change at least one of these values:

- the primary `EntityOfConcern`, governed kind, direct relation, claim kind, or scope;
- the recurring situation or practical question that lets a reader recognize the use;
- how readers can find or devise a solution, what the text assumes they already know, a Solution action, action condition, result kind, first useful result, stop, return, risk disclosure, or stronger-neighbor handoff;
- the definition, constraint, test, method, cited-pattern contribution, split, merge, relocation, or source/SoTA stance that changes what the reader may do;
- the asserted commonality, member set, membership rule, order, or governing premise of a list; or
- ordinary first-use affordability.

For this comparison, the **earlier edition** is the exact accepted pattern edition that this candidate is intended to replace for the declared use.

A formatting correction, spelling repair, citation repair, exact mechanical rendering, or wording change is `not triggered` only when the smallest comparison of the earlier edition and proposed text shows that all these values are preserved. A clean comparison needs no additional positive ledger, evidence table, or pattern section.

Physical line count, file size, section count, inventory rows, and the author's label for the change do not establish materiality.

**Use one bounded material-revision loop over the actual prose.** For an explanation of a method, recover the original question independently of both editions and the design decision. What did the practitioner need to work out before the brief supplied any choices? What should the reader learn to derive, design or reconsider? Try getting there from the practice and its sources. If both editions start with a choice the reader has to learn to make, preserving the earlier text can preserve the gap. Use that question to choose which arguments to follow through the revision ([§4.2.1.1](21-e-8---fpf-authoring-conventions-style-guide.md#e84211---provide-enough-explanation-for-the-readers-use-without-requiring-a-complete-reading)). Before treating a materially revised pattern as authored:

1. Recover what the earlier edition enabled the reader to accomplish, from the first admissible move through the result of each declared use. Include how the reader could recognize a consequential condition and act on it, including one they had no reason to name at entry. Recover the subject claims, grounds and examples on which that work depends. Classify a changing or disappearing earlier-edition use only as retained, a valid outcome whose defective mechanism is repaired, an explicitly authorized retirement with a corrected action or boundary, or unsupported residue.
2. Draft the connected answer in the language of the practice. Derive its organization from what the reader must understand, produce or decide. When a first result supplies a premise, develop the reasoning or work that uses it. Explain what can change within the declared range and how to recognize when another way applies. Read that account without the illustrations (§4.2.1.3). If a worked solution is where you found the argument, give the argument its own passage.
   **Show what the explanation is about.** Use the names and verbs by which practitioners distinguish the things they work with. Make the relation behind the decisive step explicit. If a design decision directs you to replace a concept, show readers how to deal with the work that depended on it (E.9 §4). Could all the authors fulfil their assignments together and still omit a necessary connection? If so, reopen the decision that should assign it.
3. Compare the earlier edition and proposed text at comparable application effort. For each preparation covered, show how the useful moves the earlier text supported remain available or have at least equally usable replacements. Check that choices due later remain open together and that the revision still rules out errors the earlier wording excluded. Before declaring an ability lost, check for other ways to obtain the required result on the same terms. Admit a candidate-only use only from an exact accepted decision, source/SoTA stance, finding, or working need.
4. Apply `F.19` to each changed natural span. Remove exactness intensifiers, invented counterreadings, role or process wrappers, formal identities, and assurance apparatus that fail its contribution test, while preserving every kind, relation, use, and detail needed for the reader’s judgement or action. Keep ordinary pattern-use wording ordinary; open a deeper FPF route only for an unresolved value.
5. Check that recognition, first action, and first useful result still precede optional modeling, evidence, conformance, and assurance work. `F.19` is the common semantic pass over the changed span. `E.10` supplies cues and routes unresolved FPF wording to its governing rule, not a second normal-pass algorithm.
6. For every changed public or consumed interface—entry wording, input or result, field or position meaning, action order, stop, return, or reconsideration condition—repair each determinate stale ToC or README cue, example, relation, and direct consumer in the same authoring increment. Try the earlier instructions under the changed rule. Follow each affected task to the passages that teach it or rely on its results, including entries without an explicit citation. A shared word, identifier, or nearby reference is not enough.

Compare both editions with the original question to find uses they both missed. An unmet purpose can call for new work without being a regression. Earlier-edition and candidate-only uses remain different bases, and both may be present in one revision. Compare that exact earlier edition with the candidate edition. An earlier-edition use keeps its earlier-edition basis and one of the four classifications above. A candidate-only use keeps its exact accepted basis. Do not classify a candidate-only use as an earlier-edition use or invent history for it.

Treat a selected use as required when its loss changes a warranted judgement, its grounds, recognition, action, result or boundary, and as optional when it demonstrates breadth only. Backward compatibility alone is not improvement, and a candidate-only promise is not improvement until the text supports its executable use.

Perform any commissioned examination under its stated conditions. For additional checks, work out what the wording and applicable conventions allow. If a reader needs to choose one action, can they justify the same action across all readings still possible when choosing (§4.2.1.1)? If none works, show what rules out each action. Could a reader with a fuller explanation still lack the evidence, means or authority to act? Restore missing guidance or identify what else has to change (§4.2.1.1). Two readings that remain possible at the choice and require incompatible actions rule out a guaranteed choice on those grounds. For a claim of loss, show how the earlier account let the reader succeed from the same start. If the reader must recover the prescribed action, check that each reading gives that action. To find out which reading the intended users actually adopt, including how a group settles on a reading, use available evidence of comparable work. Seek a further observation without private hints only when the remaining uncertainty matters to the decision and warrants the cost. If later independent review needs a recoverable note, use the smallest existing authoring source. Do not create a card, score, universal schema, or one written row per idea.

To check the cost of starting, first try to recover the following from the positive Solution.

```text
recognizable situation -> proposed action or judgement -> first useful result -> condition that changes the judgement or action, or a reason to stop
```

Trace the first action back to the preparation, information and means available at entry. Include the work of finding and interpreting any needed source. Can the reader obtain the first result within the stated budget? Follow the same argument through the developed Solution to completion (§4.2.1.1). A mnemonic can recall the connections once the text has explained them. Keep the explanation of independent choices, dependencies or repeated work in the form that makes their use clear.

Explanatory rows may fade as competence or task demand permits, but keep any condition needed to justify the answer or choose the action. Test the proposed omissions together (E.8.ML:4.3.1). An explanation retained for reuse can concern the actual subject, question or proposed continuations before CGUS qualification. Use C.2.1 when its episteme identity matters. A demonstrative slice about a qualified CGUS is a separate episteme under A.22.CGUS, whose use depends on that qualification.

Put the check where it changes the practitioner’s next step. Include authoring, review or release checks in the Solution when that is the practitioner’s work.

**Resolve authoring lists with `F.19`.** When a list can change pattern use, apply the same connected `F.19` reading used for prose. `E.8` keeps only the authoring effect. Make clear which working question or operation the passage serves when the reader first needs it. In Archetypal Grounding, open a demonstration with the situation the reader will examine. If the reader must devise an answer, keep that choice open and show how the material bears on it. Declare a normative closed set as closed under its governing rule. Signal examples as non-exhaustive when a plausible reader could mistake them for a classification. Do not let a noun series or catalogue replace the `Solution`.

Do not add a second enumeration taxonomy or a per-member result form. `E.10` may cue a suspicious head or series, `F.19` decides its membership semantics and discourse load, and the applicable subject pattern settles any unresolved kind, relation, or normative set.

##### E.8:4.1.3 - Decide Whether a Narrower Contribution Changes Practice

Use this when deciding whether a proposed contribution deserves a separate treatment. Compare it with what the intended practitioner can already work out from their usual information and with an existing method or reference where available. State the intended reader, use and scope. For a new question, follow the work as far as readers can get without the proposed contribution. At similar effort, find the first difference in what the available cues and operations let the practitioner distinguish, decide, do, check or obtain, what they need and when they can stop, return or retry. For a claim about what they actually notice, look for evidence in their work.

Read the candidate from the situation in which its intended practitioner needs help. What can that practitioner already settle without it? Work through the same difficulty with the nearest existing account. If the candidate supplies a consequential operation, show where it changes the reasoning. If the existing account serves the full range of required uses at acceptable effort, reuse its reasoning. Decide separately where practitioners need the Method. Apply [E.4.CM §4.5](06-e-4-cm---develop-connected-methods-as-framework-contribution.md#e4cm45---choose-the-public-owner-by-problem-and-scale) even when a reference already explains it in full. Where the right pattern already serves them, merge any useful remainder there and keep a usable reference. A term, notation or shared convention may belong in a reference entry. Apply the same comparison to a worked example before expanding it.

**Can readers put the concepts together?** Find the first step that needs contributions from several explanations together. What relates the things each explanation concerns? Can readers establish that relation from what they have by then? Reuse any rule that suffices. If the relation still has to be found, [construct that part of the ontology](../12-part-f---the-unification-suite-concept-sets-sensecells-and-system-role/03-f-0-2-oa---build-a-shared-ontology-from-different-accounts.md#f02oa42---find-a-candidate-relation-before-settling-the-names). Give the common rule where readers can find it before that inference. Show how to apply it from each starting point. If you ruled out another reading, what in the work excludes it? Where it still fits, show what follows there, even if the argument has to change. Decide separately whether the work of finding such rules is itself a method the reader needs to learn.

If the two contributions address different situations, state that boundary before deciding their relation.

Developing a Method can involve selecting, adapting and connecting operations (C.39:4). To synthesise methods across schools, look for work they could explain by the same reasoning. Try using their contributions together wherever one could supply what another needs or the recipient’s result depends on several contributions. Could the operations compete for the same means? Compare what the practitioners can obtain with what they need or could now attempt. Turn the difference into a task and a way to recognise success (C.39.SMS §4.1.1). From that work, establish the objects, relations, operations and vocabulary the schools can use together. Use C.39.SMS §4 to derive the schools’ achievements from that shared account.

A working account of the relevant objects and relations can develop with it; use F.0.2 for semantic synthesis across source ontologies and A.7.1 for a consequential ontological repair. E.4.CM applies the general way to a framework's connected Methods and their public explanation.

A Method pattern describes a Method and its use. Its content includes the reasons, conditions and relations needed to understand and adapt the way. The canonical template organizes that content rather than supplying missing operations.

For a proposed composite Method, compare the whole's organization and explanation as well as its constituent operations. Apply the same use comparison to an account of independent Methods: compare the explained result uses, shared conditions and returns without assuming one composite. Existing operations do not by themselves supply selection, joining, coordination, adaptation or return rules. C.39:4.3–4.6 develops those connections. E.4.CM adds their framework-authoring treatment. A supplier list or an expert's private successful reconstruction does not establish that the public explanation is sufficient.

A difference in what readers can establish, justify or do shows that the contribution is distinct. It does not show that the contribution is worth keeping. Retain or merge it only when the changed action, result, boundary, or saved source reconstruction is warranted and useful for the declared reader, use, and scope under the applicable domain, evidence, currentness, affordability, and architecture checks.

Complete the required checks. For additional checks, consider what they could change in the decision or its grounds and what they would cost (C.11.DUA:4.2). Repair or reject a distinct contribution that is wrong, stale, unsafe, unsupported, incompatible, or needlessly burdensome. Keep an explicit gap when no acceptable contribution answers the situation.

Naming a dependency does not settle the comparison. Say which available result supplies the reusable part, what kind of result it is, which product and edition or current state supplies it, how the reader uses it, and which currentness or availability condition can change that use. State maintenance separately only when it changes the receiving use. Then preserve any remaining domain problem, filling, constraint, relation, evidence limit, return, or discovery need without copying the general rule.

When reuse or a gap closes the reader's question, state which of these applies:

1. **Use an available result.** Name the result, what kind of result it is, the product and edition or current state that supplies it, the receiving use, and any currentness or availability condition that can change that use. The supplying product may be an FPF, DPF, LPF, or a separate non-framework product. If maintenance changes the use, state its separately established relation and evidence.
2. **Use a MethodDescription.** Name the public description, the Method it describes, and how the reader uses the description to select or perform that Method. State availability, currentness, or a separately established maintenance fact only when it changes that use. Do not report the expected result as already obtained.
3. **Use a direct source as evidence.** Name the source, the claim or decision it supports, the receiving use, its limits, and a usable locator. Source availability is not result production.
4. **State a named unavailable result.** Name what is missing, the conclusion, decision or action it blocks, the missing condition, and the observable condition for retry.

When two contributions agree about what has happened, ask whether they support the same conclusions about what could happen next. A need to predict or choose a continuation can change which contribution to retain. See [§5.4](21-e-8---fpf-authoring-conventions-style-guide.md#e854---what-should-a-reader-be-able-to-choose).



A result maintained outside the receiving framework may answer the reader's use without becoming part of that framework. In a package-coverage account, count that external result only when the exact result and supplying product, receiving use, practical discovery route, and any material currentness or availability condition are explicit, and say that the result remains external. Otherwise keep the promised family as a gap or omission.

When the resulting stable pattern set materially changes a promised problem family, obtain a current `E.4.DPF.DA` `D12DomainProblemFamilyCoverageAdequacy` result for the resulting exact DPF or LPF edition. Reuse a matching current result when the exact edition, promised families, declared use, relied-on results, and relevant conditions did not change. Do not record proof that a revisit happened.

##### E.8:4.1.4 - Carry the content functions across Method-description scales
Begin with the practical explanation developed for its intended use, using C.39:4.5–4.6 and the relevant professional Methods. Framework authoring applies the twelve functions below to make that content understandable, examinable and reusable as a pattern or connected framework account. The general development of a Method does not depend on choosing this format. A sufficient procedure, calculation or ordinary description can serve another receiving use.

Use the twelve substantive functions in the canonical template as authoring questions for a whole FPF, DPF, or LPF and each selected substantive profile. `E.11.PFP:4.7` governs their public answers, inheritance, and placement in the framework's publication units. The same functions can describe a broad Method, a composition of Methods, or a narrower use. The declared subject and applicability determine the scale.

The `Solution` explains the organization and use of the described Methods: their contributions, relations, and the results that make a next move possible.

`Architectural Rationale` explains why that organization and those choices serve the declared use, which alternatives were considered, their trade-offs, and the conditions under which another choice becomes preferable. Preserve shared source explanations there when users need them to understand or adapt several patterns together.

The same explanation must make recoverable how constituent actions perform encompassing work where that connection matters to learning, performance or change. In a proposed Method, show how its constituents could produce the overall result under conditions they can satisfy together. To explain work under way, show what larger work is being done through the selected action, which constituents make it possible and how conditions of the whole constrain it. Preserve genuine result-before-use dependencies alongside the constituent–whole relations of the relevant Method and Work structures.

A representative case should show how a change in the whole can alter the warranted conclusion or the action. Use B.1.5.EW for recovery and B.1.5.RS for a constituent replacement. Do not require a separate level diagram or exhaustive decomposition when the connection is already understood.

The pattern heading, header block, section grammar, and footer apply to each individually declared pattern. The whole-framework account uses the publication form in `E.11.PFP`. Its content questions do not turn every publication unit or intermediate group into another pattern. Its Architectural Reference subsection headings identify the framework, publication unit and ordinal path through `E.11.PFP:4.7.1`, so an isolated excerpt remains locatable without being classified as a pattern body.

Keep generality, specialization, Method composition, reuse, bounded-use projection, and publication grouping explicit under `E.8:4.2.2`. There is no prescribed maximum depth or exclusive-parent rule.

##### E.8:4.1.5 - Choose a title that helps the reader select the pattern

Recover the intended question from the original practical need or an authorized revision. Read the `Problem frame`, `Problem`, `Forces` that shape the answer and `Solution` together to see which question the body actually answers. If an example has supplied a narrower subject or the wording has lost a distinction needed for the work, repair the contribution before selecting a title for the whole. A narrow contribution can keep its own title and use when the commission gives it that role. Recover the intended reader, governed object, useful result and nearest non-use boundary before trying shorter wording. The title should let that reader consider the pattern without already knowing an unfamiliar solution name.

Use a recognizable question, a result under distinguishing conditions, or a familiar method name. Preserve the object and condition that separate the pattern from its nearest neighbors. A title that fits several different decisions loses its power to distinguish them. A single striking example should not narrow a more general construction, and a failure symptom should not hide constructive use before anything goes wrong.

Keep a choice open when making that choice is part of the Solution. If the method can settle whether to act, a title that presupposes the action hides a useful outcome. Retain a direct action title when that action is already the justified entry.

Keep an established technical term where the intended finding or discussion needs it. A definitional pattern can retain its technical name and add a short recognition phrase. The technical designation and recognition phrase explain the same subject. Use the existing ToC keywords and query cue for additional familiar expressions. If the intended search sees only headings, a body-only term cannot support that search.

Compare the candidate with the present title and the closest plausible neighbors at the actual entry: title alone, complete ToC row or other displayed cue. Include a use the pattern should attract and an ordinary case it should leave elsewhere. Open the bodies to check that the proposed result and boundary survive. Retain a sufficient title, or improve only its existing cue when that resolves the difficulty. A question shape, complaint form, shorter length or uniform style is not a reason to rename.

Finish with the chosen title and its truthful discovery cue. Keep the PatternID unless the governing continuity decision changes identity. Repair title-dependent fragments and direct navigation consumers under §4.1.2. E.11 supplies comparison under the reader's actual exposure. A clearer title supports consideration. The Solution must still supply the method and any connected explanation needed to use it.

#### E.8:4.2 - Stylistic Principles (S-0 … S-19)

| # | Principle | Guideline |
|---|-----------|-----------|
| S-0 | Governing-claim flow | Open with the question, situation or claim that gives the passage its purpose. If the reader must construct the answer, introduce that work and preserve their choice. Give a direct answer when it is what the reader requested. |
| S-1 | Density without Jargon | Short declarative sentences. Incidental tool details belong in Pedagogy/Tooling. Retain necessary subject syntax under E.5.1. |
| S-2 | Internal Cohesion | Inline references to Pillars and related patterns. |
| S-3 | Embedded Mini-Definitions | Gloss a new term in parentheses on first appearance. |
| S-4 | Contextualisation | Brief historical or disciplinary lineage references. |
| S-5 | Grounded Clarification | State the pattern's positive object and move first. Apply the `F.19` plausible-reader guard test. Retain a local negative boundary only for a grounded misreading that changes understanding or action. |
| S-6 | Earned closing line | End when the reader can recover the result or boundary for the question the passage answers. When returning from a worked case to the whole pattern, close on what the practitioner can now understand or do and what warrants it beyond the case. Omit a closing line that merely repeats it. |
| S-7 | Generative over Prescriptive | Present rules as enabling constraints, not bureaucracy. |
| S-8 | Grounded transfer examples | Justify the claimed reach of transfer. Use examples from other fields when they help readers recognise where the method applies, how to use it or where it stops. No fixed example count establishes breadth. |
| S-9 | Physical Grounding Reference | Ground an abstraction about action in the system that acts or is to act and the subject it affects. For other change, identify the changing subject and the conditions or dynamics the claim uses. Mention a local transformer system-role classification or an obtaining assignment only when it changes the claim. Ordinary *transformer* may remain readable metonymy for the acting system. |
| S-10 | Readable blocks | Keep the governing claim with the explanation needed to use it. Split prose or use a list only when that structure makes the reader's work easier. No sentence or item count is a verdict. |
| S-11 | Narrative Flow | Foreground the governing practitioner claim or action and let the section read as a continuous explanation. Apply `F.19` when coordination, catalogues, or modifiers create bullet soup or delay that message. |
| S-12 | Full claims over tags | Use a clause when a list item carries a claim or action. Labels, values, and locally complete steps need no artificial subject-and-verb expansion. Item count and sentence count are not verdicts. Use the `F.19` contribution and list tests. |
| S-13 | SoTA-Echo structure | Name the practice question, selected best-known line, serious alternative or default, defect overcome, exact pattern mutation, source roles and limits, and reopen condition. Assign roles from answer-changing content, not authority, prevalence, freshness, or praise. An answer documented in a standard can qualify alongside others when the comparison supports its place on the front (§11). Lineage-only and identity/currentness-only material stays outside. |
| S-14 | Didactic-content sufficiency | Show how to use the contribution and justify the choice from the stated preparation, the publication and its accessible sources (§4.2.1.1). |
| S-15 | Ground an account of change | Identify what bears the changed property and show what establishes the change under the relevant conditions. For a change to a publication, compare the relevant passages. What could practitioners understand, justify or do with the earlier account and with the new one? Identify any change to the method separately from the step an illustration now helps explain (E.7 §4.1). Evidence of a change in reader performance comes from readers (§4.2.1.2). |
| S-16 | Ordinary vs FPF-governed wording realism | Keep ordinary use light, and make heavier review records explicit only for disputed, high-risk, or higher-impact cases. |
| S-17 | Self-contained monolith prose | A merged pattern must explain itself inside the monolith. Planning shorthand and review-context dependencies are not admissible in pattern prose. |
| S-18 | Intended-reader discipline | Address the intended framework user. Explain the Methods, their organization, alternatives, costs, and use-changing reasons in the public body. Keep current development, review, evaluation, projection, and landing correspondence in its own carrier under `E.8:4.2.3`. |
| S-19 | Precision before relaxation | Apply the connected `F.19` reading and kind/loss comparison before accepting a plain or didactic rewrite. Route only an unresolved FPF head, qualifier, relation, or admissible-use question to `E.10`, `E.10.ARCH`, or its subject pattern. |

Use the principles to make the explanation coherent and readable. Semantic discipline takes priority over engagement. Hooks, quotable lines, Plain restatements, and didactic images may improve recognition, but readers must be able to recover any ontological, evidence, causal, assurance, bridge, gate, work, decision, or admissibility claim kind or admissible-use boundary they carry through the governed Tech reading or named neighboring pattern.

Ordinary Plain prose without that claim kind or admissible-use boundary stays ordinary prose.

**S-0 (Governing-claim flow) — explanation**

Give readers the working question by the point at which they need it to interpret what follows. A task can open with evidence from which they will have to construct the claim. An instruction for using an established result can give that result directly. Add history, related patterns, examples, imagery, or a recall line only when it helps the intended reader understand or use that claim. A prerequisite may come first when the reader needs it to interpret the claim or act safely. Apply `F.19` when atmosphere, coordination, or rhetorical scaffolding delays the governing message.

##### E.8:4.2.1 - Recognition text and assurance text
Every canonical pattern SHALL stabilise one primary `EntityOfConcern`, relation record, or claim record early enough that a cold reader can tell what kind of thing the pattern governs. If ordinary forms vary (`note`, `sheet`, `guided UI`, `rendering`, `review aid`), the text must identify which are presentation forms of the same primary EntityOfConcern, relation, or claim and which name a different act, process, work-result record, or governing companion.

Distinguish what the pattern governs from what the reader must already have at entry. For each use, work back from the result the reader owes. Where one reader receives a rule and another has to devise it, put the latter before that choice. Recover the ends, commitments and limits the rule must serve. Trace where an allowed choice could defeat them. Try a condition the chooser can check in time to prevent that failure. Test what the rule still lets go wrong and which workable choices it excludes. Where later decisions can use new information, check the plan with that information available only when it arrives. For applying a rule already in force, show how to establish which rule governs and whether its premises hold. Check each result on its own grounds ([§5.4](21-e-8---fpf-authoring-conventions-style-guide.md#e854---what-should-a-reader-be-able-to-choose)).

Recognition and assurance texts may refine that selected item differently, but they must not silently swap the central kind.

If a pattern uses a broad umbrella or head together with a narrower operative branch, the text must tell a first-time reader what the broad head names, which narrower branch applies, what primary `EntityOfConcern`, relation record, or claim record the branch governs, which exact action assertion and predicate apply, and what wider work or process remains outside the pattern. A qualifier alone does not restore that stack.

**Recognition text** and **assurance text** name two reading-order functions carried by existing sections or projections inside one pattern.
Additional didactic scaffolding remains optional and is justified when the family is especially easy to misuse, easy to over-read, or hard to teach. The instruction needed for the pattern's declared use is part of its substantive contribution under §4.2.1.1, not optional scaffolding.

The **recognition text** is the first-reading text.
It is the part of the pattern that lets a cold working reader recognise the situation quickly enough to decide whether to keep reading.
It should start from a subject-domain or practice moment before internal taxonomy whenever the pattern is meant to guide work beyond internal canon maintenance.
In practice it usually appears in an early `Use this when` line or equivalent opening, plus the upper parts of `Problem frame`, `Problem`, `Solution`, `Consequences`, and nearby worked slices.
Its job is to make visible:
- what ordinary working situation this pattern is for;
- what goes wrong if the pattern is missed;
- what the pattern buys the reader in practice;
- when this is not the right pattern;
- what primary `EntityOfConcern`, relation record, or claim record stays fixed;
- and, when technical terms must appear early, a pairwise plain gloss for each early FPF-governed technical term.

The **assurance text** is the second-reading text.
It carries the heavier FPF-governed material that makes the pattern reviewable and auditable:
- declaration blocks and typed fields when those are part of the pattern's declared conformance or boundary claim;
- representation ontology, EntityOfConcern discipline, or primary-EntityOfConcern discipline;
- the model or mathematical representation needed to check the claim about that same `EntityOfConcern`, relation record or claim record, with the grounds for applying it and the limits of the conclusion. If readers need the representation to devise a first proposal, show how to construct and use it at that point (§4.2.1.1).
- further grounds for checks, invariants, admissibility, stops and transfers. Keep conditions that change the current action with that action.
- `SoTA-Echoing` when it carries explanatory work;
- and the review hooks that let a broader or more consequential interpretation or use be checked.

The assurance text may sharpen, justify, and discipline the recognition text.
It must **not** silently replace, strengthen, or universalize the claim that the recognition text made visible.
A claim established under specified working conditions needs further grounds before the assurance text can extend it to a wider range.

If a pattern claims **universal** or **transdisciplinary** status, that claim must already be visible in the recognition text.
It is not enough for universality to appear only later in a guidance or check sheet, declaration block, or `SoTA-Echoing` rationale.
Make the breadth of a claim recognizable through the conditions and relations that hold across its stated uses. Show different situations where they reveal a material difference. For a claim about who has enough to use the explanation, vary the assumed knowledge, skills and help. Show how each step follows or can be performed throughout the range claimed (§4.2.1.1). For a claim across disciplines, explain what enables the same operation or inference in the receiving disciplines. One argument can cover all disciplines that meet its premises. Where that depends on a disciplinary premise, show what establishes it in the receiving practice. The separate three-domain minimum in `A.8` applies to universal-core U-kind admission.
When a compact matrix helps readers recognise the method across disciplines, F.16 is the preferred template. Give the common argument in the explanation. Use the matrix to show how each field supplies the terms and conditions of that argument. Explain how the findings warrant the conclusion together. Where their premises must hold at once, check compatibility. Where they cover alternatives, explain why those alternatives exhaust the range claimed.
When `SoTA-Echoing` supports an FPF-governed claim, make its practical implication recognizable at entry. Explain the consequence for the practitioner’s choice where the method uses it.

**Additional didactic scaffolding** helps readers with a particular interpretation or learning difficulty after the necessary instruction is present. Useful additions can include:
- grounding that shows the subject of a change, what changed and the grounds for that conclusion. Evidence for a change in an illustration, wording or access condition depends on the property at issue.
- at least one boundary-heavy example or anti-example when nearby or companion patterns are easy to confuse;
- reviewer guidance that says what to inspect first, names the neighboring FPF pattern that defines or constrains the failure mode, and gives the project-side FPF kind and reference by value for the claim or effect;
- local mini-definitions or glossary material for recurring terms that would otherwise be recovered only from project context.

Provide enough recognition, assurance and, when needed, additional didactic material for the reader to understand the pattern, apply it in ordinary cases and recognise when a heavier review profile is required.

###### E.8:4.2.1.1 - Provide enough explanation for the reader's use without requiring a complete reading

Use this authoring move when the intended users differ in relevant preparation, when a complete account burdens a current application, or when a compact instruction leaves its selection, adaptation or combination unexplained.

The useful result is a sufficient connected reading for the present use, with the fuller content and its suppliers still available for the uses the pattern promises.

**Distinguish preparation from coldness and purpose.** Under `F.19`, a cold intended reader lacks the author's private context; that reader can be an expert. The plausible-reader test uses the knowledge and task the text reasonably presupposes.

Under `C.2.8`, identify the useful structure to recover and the preparation, operations, help, access and effort budget that matter. Knowing the subject, knowing this framework's distinctions and knowing how to change a particular Method are different capabilities. A model name or broad professional qualification does not establish them.

**Keep the full contribution and the present reading distinct.** Maintain the explanation needed for the declared uses in the pattern language and its public suppliers. Give direct access to an already explained constituent Method where the reader needs it. Several patterns can share an application that illustrates their connection. The reader need not load every such explanation for every use.

A short problem–solution instruction can serve recall or a familiar application; its success does not establish that it supports learning, adaptation or combination. Canonical headings and additional words likewise do not establish sufficient content.

**Start where the reader still needs a way to proceed.** Say what they want to do or understand and why it matters. Stop at your first instruction to assume a fact, make a choice or keep something available. Look at what the reader has just before that instruction. Trace what you used to get past it. A source may teach readers how to find something, or assume they already have it. Credit it for the steps it supplies. When readers must find it themselves, show how to begin.

Where several schools contribute, [compare what each teaches practitioners to find](../09-part-c---kernel-extension-specifications/109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms41---discover-the-work-the-synthesis-has-to-explain) before settling on a common question. Even when their conclusions agree, [try doing the work with them](../09-part-c---kernel-extension-specifications/109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms411---what-problem-is-the-synthesis-to-help-us-solve). A fact you gave everyone at the start may be one school’s most useful discovery. Put the reader at the first choice in each approach. Show how to recognise which starting material they have and how to obtain what that approach still needs. If one takes for granted what another teaches, try using that contribution at the step where it is needed. Test the proposed explanation by using it to recover the approaches separately. Explain how to tell which can settle the question still open and when to use them together.

**Develop the reasoning before choosing the words.** Take a step in the practitioner’s instructions, argument or account of an attempt. If you have only a result in mind or a request, take a property the result must have or something it should enable someone to do. Try producing that effect with what you have (C.39.INV §4.1). If the question itself is open, try putting an available result to use. With just one observation, trace what could have produced it and how it reached you. Try changing one of those steps in thought. What would you now expect to observe? Start with a difference you want to explain or a step you cannot yet take. To develop a question from the available material use [B.5 §4.1.2](../08-part-b---trans-disciplinary-reasoning-cluster/23-b-5---choose-the-next-reasoning-contribution.md#b5412---find-useful-questions-and-possible-actions-from-incomplete-information).

Find what the step uses or assumes and why someone would take it. Where the same result serves different purposes, follow what each participant could do with it. Whose preferences matter, and how could you establish them? Where possible, check with those concerned. Keep an inferred preference open to correction. For a promise, identify who makes it, to whom, about what and on which conditions. What can each recipient infer? Check separately what the parties agreed to and what, if anything, binds each of them (A.6.CO §4.2). Where the work permits, try changing one of these grounds while keeping the others fixed. Allow for changes that have to go together. Follow the change to the first place a practitioner would have to act differently, draw a different conclusion or give a different reason. Show how to tell, in time, which situation they face. If they cannot tell, try the same action in all the situations they still have to allow for. Show what they can already establish or do on those grounds. Where no action works throughout, investigate whether a change is possible. If so, show [how to obtain a timely distinction or prepare for different outcomes](../09-part-c---kernel-extension-specifications/107-c-39-par---change-how-you-devise-methods.md#c39par44---make-the-new-way-of-thinking-available-to-yourself). If a change is out of reach, explain what prevents it. Follow the consequences into the later steps.

To [explain a mathematical method in natural language](../09-part-c---kernel-extension-specifications/155-c-47---explain-a-mathematical-method-in-natural-language.md), recover the question that led to the model. Read the mathematical argument and the practitioner’s reasoning side by side. How does each lead someone to a first proposal, a reason to accept or reject it and a change to try if it fails? Where possible, locate a difference by expressing the mathematics in the practitioner’s words without changing the model or argument. Then try another way of thinking with that same model. Can you work back from a condition for success to an operation in the practice, or compose familiar operations to produce what is missing? If this calls for a distinction the model left out, return to the work for its grounds. Where these changes have to go together, explain how the combined approach changes what practitioners can do. Compare the two arguments again. If one starts with a result the other must produce, teach how to obtain it. If the mathematics supplies a test for a proposed result and the reader needs to construct one, [develop the procedure](../06-cluster-a-iv-a---signature-stack-boundary-discipline/21-a-6-3-rt-oe-lr---express-and-reconstruct-a-line-of-reasoning.md#a63rtoelr441---how-do-i-formalize-an-argument-and-get-a-usable-method-back) or identify the open design question. A formula can be the shortest way to teach the reasoning.

To choose a representation, take a change that matters to the practitioner. Trace what could produce it and try expressing that dependence ([C.29 §4.2b](../09-part-c---kernel-extension-specifications/60-c-29---mathematical-lens-use.md#c2942b---discover-a-candidate-from-the-working-cue)). When moving between formulas and words, [recover the operation as well as the statement](../06-cluster-a-iv-a---signature-stack-boundary-discipline/21-a-6-3-rt-oe-lr---express-and-reconstruct-a-line-of-reasoning.md#a63rtoelr441---how-do-i-formalize-an-argument-and-get-a-usable-method-back). Name what each term denotes. Show where to get the known values and which ones are still to be found. For repeated terms, check whether the argument needs the same object, whether equal values suffice or whether the reader may choose afresh each time. For a mathematical result in its own right, give the definitions, assumptions and argument it needs. For a practical conclusion, identify what in the argument represents something in the work and what serves only the calculation. Read each application of the correspondence back as a claim about the job. Check it against its grounds, such as a premise of the proposed design, an observation, an agreement or what the equipment can do. Where the source matters, try keeping the value fixed and changing where it came from. Would the inference still hold? Show what follows and how to use it.

Now try the first step with what the reader will have. Where a short phrase could hide a choice, read it as applying to every case it suggests. Then try to finish with just one convenient case. Look for anything the words let you omit or add to the job (E.10 §7.4, MG-DA-T2). Where another plausible reading would send a colleague to the wrong item or calculation, supply what distinguishes the readings. Do the same with a graph, program or verbal rule. When the expression forces one answer where the work requires different ones, recover the lost distinction (§4.2.1.2, E.7:4.1). Where a common answer works, explain why.

**Work in the reader’s terms.** An author who has just read a proof can use everyday words and still leave the reader to reconstruct the proof before designing anything. Start where the reader must make a design choice. In professional terms, say what they have to work with and what they need to obtain. Match objects in the argument to those in the job by what they do or how they relate to others, even when the names differ ([B.5.TU §4.3](../08-part-b---trans-disciplinary-reasoning-cluster/34-b-5-tu---construct-a-use-of-an-unfamiliar-theory.md#b5tu43---construct-the-application)).

If a proof supplies a design, try it on the reader’s task. If it gives only a bound or rules out an approach, show which choices this settles and what remains open. To devise a first design, trace an effect the reader needs back to a step that could produce it. Look for a familiar operation in an earlier design or procedure. If the reader has to invent an operation, see “Develop a missing instruction” below. Try the operation with the reader’s inputs. Trace what it delivers into the next step, including what must arrive at the same time. Try doing the work without one of the assumptions you used to justify that design. Another design may succeed without it. Tell readers where the assumption enters your argument and what their work actually depends on. Teach a new operation at the choice that needs it ([A.3.2.DE §4.1.1](../05-part-a---kernel-architecture-cluster/31-a-3-2-de---describe-a-method-for-its-intended-use.md#a32de411---from-a-rule-to-instructions-and-back)).

To investigate the influence of recent reading, compare what the accounts require the reader to do. Check what each author actually saw. To attribute a difference to that reading, [compare otherwise similar first attempts with different prior material](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943410---would-i-gain-by-changing-paradigm). For an AI author, check [which material the agent could retrieve and what it used](../../library/reference/10-library-reference-9---open-ended-development-belongs-across.md#libraryreference934---ai-acquisition-requires-a-change-in-available-execution). [C.39.PAR §4.4](../09-part-c---kernel-extension-specifications/107-c-39-par---change-how-you-devise-methods.md#c39par44---make-the-new-way-of-thinking-available-to-yourself) helps distinguish a change of thinking paradigm from a change of notation.

1. **Keep the receiving question fixed.** Identify the next judgement or action and the preparation it requires. State your grounds or assumptions about this audience. Support an unfamiliar step or give a usable return to it. Keep the original audience and scope when testing sufficiency.
2. **Carry the connected instruction.** Retain the operation with what it uses, why it works and how to tell when to use it. Where that depends on a participant’s aim or a rule, say whose aim or which rule and how to find out what it means here. A reader can supply a familiar inference. Teach the relation or construction the pattern promises. If a designer must devise an arrangement, give them the premises and means of choosing it. Leave the choice to them.

   When Methods work together, show how the actions contribute to the whole and what connects their results.
3. **Choose what is needed now and what can be reached later.** Keep a meaningful inference together. An applicability condition that changes the current action belongs with that action even when its derivation is elsewhere.

   Give a direct return to the fuller explanation and state the situation that calls for it: an unfamiliar operation, changed premise, disputed ground, or proposed adaptation, for example. A reader who cannot recognize such a condition needs enough explanation or assistance to recognize it before relying on the compact instruction. One sufficient reading path needs no additional version.
4. **Compare the work and its cost.** Trace the operations and sources each version requires under the same assumptions. Where a bound on the work settles the comparison, give the bound. For actual performance or effort, use evidence from comparable readings. Follow `C.2.8`, `E.12` and `F.19` for the appropriate recovery question and evidence. Keep the task, preparation, assistance and access conditions comparable; distinguish an expert walkthrough, an actual reading and an assisted retry.

   Include an affected changed case when the promised use includes adaptation. Consider navigation, source retrieval and reconstruction as well as the amount of text. Preserve a sufficient existing account when another form gives no worthwhile improvement.
5. **Repair the missing contribution or the reading arrangement.** Supply an omitted relation, make a consequential condition visible, explain a prerequisite or improve access to a supplier.

   If the required content cannot be used reliably within the present budget, change the support, work decomposition, reader allocation or budget. Leave the original unmet use explicit until it is supported. A lower-cost answer to a different question does not satisfy it.

**Develop a missing instruction.** Work back from the step that first needs an object or a judgement. What must the reader have by then, and where could they get it? Read forward from each starting point you offer ([C.11.DUA §4.1](../09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua41---recover-the-receiving-question-and-demanded-work)). A choice supplied in one use may be the very thing another reader must learn to make. If the reader has to invent a question, propose an explanation or design an operation, say so there. Give them material they can use to make a first proposal, show how to form it and explain how to test it ([B.5 §4.1.2](../08-part-b---trans-disciplinary-reasoning-cluster/23-b-5---choose-the-next-reasoning-contribution.md#b5412---find-useful-questions-and-possible-actions-from-incomplete-information)). For one job, use the actual or stipulated inputs. A derivation for an arbitrary input can cover a whole class. Include branches and changes of scale when the use depends on them. What warrants each step, especially from a part's success to that of the whole?

Recover any interpretation, selection, conversion or coordination that the author supplied privately. Show what determined it, the result and its next use. For a professional judgement, explain what evidence and criteria distinguish the alternatives. A worked case can teach how to judge without reducing the judgement to a mechanical rule. Where another publication supplies the operation, show when to consult it, what to bring and what to take back.

If the operation itself is unknown or its necessary evidence, means or capability is unavailable, prose repair cannot provide it: develop the operation through the relevant subject Method, use C.39.RO for a missing reusable construction, or keep the exact use-changing gap explicit.

When the instruction calls for adaptation, explain how to choose what to change. Show what can vary, which choices must be reconsidered and why the rest still hold. Recover that reasoning if it lives only in a case. Work through a change when it reveals a distinction the reader would otherwise have to invent. For reproduction of a particular result, specify the intended comparison and agreement conditions. Reusing a method on different inputs can rightly give different results.

Read on through the promised outcome and any necessary returns. Preserve independent uses. Repair access where the explanation exists but the reader cannot reach it. Stop when the reader can obtain the needed operations and connections within the stated means or an explicit gap limits the promise. Use F.19 on the resulting public explanation. Evidence that the method itself works comes from its subject.

When the next operation requires an interpretation, establish which source supplies it and when that source applies. Keep every interpretation still possible. If none fits, check the premises. If several fit, work out the answer or permitted actions under each reading. Use an answer supported throughout or, if any suitable action will do, one you can justify under every reading (E.5.2 §4). Resolve a remaining difference before relying on a result that depends on it. An agreed result can still leave the interpretation itself unsettled. See [§5.3](21-e-8---fpf-authoring-conventions-style-guide.md#e853---which-interpretation-must-travel-with-the-data) for a worked choice of source and form.


**How much teaching belongs in a pattern?** A practitioner consulting a pattern needs the method and enough explanation to use it with the stated preparation. A learner may also need a course to acquire that preparation. Give each reader a way to start from their own question.

The pattern's contribution still includes its problem and frame, forces, operative distinctions and connections, conditions, grounds for important choices, and criteria and limits of the result. Keep or directly supply the worked and changed-condition reasoning that the declared use needs. A title list or imperative sequence is insufficient when a competent reader must invent why its steps connect.

A competent author of instruction should be able to reconstruct what must be learned and preserved from this method account and its named accessible suppliers. State relevant prerequisites rather than presupposing an unspecified “smart reader”. A reader may know the domain but not the framework, or know the framework but lack the subject skill. Competence in the subject Method also does not automatically supply competence in teaching it.

A companion may explain prerequisites, add analogies, extensive derivations and further applications, organise practice and feedback, and gradually remove help. Keep the operation and grounds needed for Core use available in Core.

A new pedagogical Method is content in its own right, not merely a different publication form of the subject pattern. E.11.PFP:4.4 selects a support publication unit or a separately identified product when that boundary matters. Different audiences need not receive independent authoritative copies of the subject Method.

**Test the division at the point of use.** Set aside the teaching sequence, keeping directly accessible arguments. Starting from the practitioner’s question and stated preparation, derive what signals that the method applies and how to make and justify the open choice. For adaptation, vary a condition within scope and trace which steps rely on it. Find what tells the practitioner to reconsider them. [Which operations must a reader already know?](../06-cluster-a-iv-a---signature-stack-boundary-discipline/21-a-6-3-rt-oe-lr---express-and-reconstruct-a-line-of-reasoning.md#a63rtoelr451---what-must-the-reader-already-know-how-to-do) If one route calls for a skill, check whether the reader could obtain the needed result another way. To show the skill is essential, rule out the permitted alternatives. If the task is to learn that skill, explain how to develop it and keep the learner’s own part in the exercise.

Restore a missing connection to the Method or its public supplier. If the reasoning survives only in a demonstration, restore it to the method. If its explanation is hard to find, change the entry. Give a separate learning activity and its teaching rationale to the companion.

Try the shorter route on the same use and preparation (steps 1–5 above). If it loses nothing the practitioner needs, prefer it when the saving warrants the change. Check a joint cut as a whole. Two individually dispensable passages can carry the only two explanations of one choice (E.11.DSG:4.4). Recheck what a learner can still obtain. An unavailable companion cannot support the audience that depends on it.

To judge whether the account supplies the subject matter for teaching, start with what a named audience must learn to do. Work back to the grounds and operations an instructor needs to explain. Show how an instructor with the stated preparation can obtain them from the published account and its declared suppliers, without the author’s private knowledge.

Construct the relevant instruction on that basis. For an explanation, derive the conclusion and its grounds from what the learner will have at that point. For practice in choosing a method, where will the learner make that choice, from which materials, and on what grounds can it be judged? Choose a demonstration for a difficult inference, or an exercise for a choice the learner must practise. Trace a consequential instruction to its subject-method grounds, an explicit pedagogical choice or a remaining gap.

Inspect any necessary invention. Choosing a motivating example or a teaching sequence is normal pedagogical design. If you supplied a selection criterion, inference, transformation or coordination yourself, try to obtain it or an adequate alternative from the stated preparation and available sources. Where the promised work requires that contribution and none of those routes supplies it, restore it in the account responsible for explaining it.

Conversely, failure to teach an unprepared learner from a compact competent-reader pattern alone does not establish such an omission when an adequate companion is explicitly part of the selected arrangement.

Check a resulting guide against the subject matter and the work promised. A derivation can establish the correctness of a step. For claims about what instructors actually produce, whether the teaching helps or what learners can do independently, use evidence from the corresponding work, audience and assistance conditions. If existing work leaves a material question open, consider what observing the relevant performance could settle and what it would cost. One instructor’s work supports a finding about that attempt. E.4.PFAD:4.1.1 compares the cost and value of the resulting pattern, companion and short-use routes, including their change dependencies.

**For human and AI readers.** Different readers may need different amounts of explanation for the same operation; the same reader may need more when adapting it.

For an AI use, distinguish all available publication content from the material actually supplied or reachable during the invocation, including the tools needed to obtain it. Identify what the text supplied and what the agent contributed. A successful reconstruction shows what that agent did with that help. It does not show that another model, another context budget or an unassisted human can do the same. A human-learning result does not by itself establish an AI context-management effect.

An expert may need only a reminder. Keep the conditions for relying on it within reach at the decision. A reader changing a construction may need to recover why it works and which changes preserve that reasoning. A shared application can supply further practice. Show the first use of the rule in the pattern’s own grounding section.

Use existing sections, examples and direct references to organize these paths. `E.11` governs discovery; it does not replace the required explanation with an entry card. `E.14` keeps practical use and assurance connected; it does not defer a condition needed before action. `E.17.EFP` governs faithfulness when selecting or expressing an account: a faithful partial expression can serve a bounded use, while changed claims or a narrower use need their own explicit treatment. No fixed number of reading levels, parallel versions, characters or model-specific editions is required.

###### E.8:4.2.1.2 - Construct the expression that supports the reader's operation

Use this move when the needed explanation is available but the author still has to decide what the reader should read, compare, remember, manipulate or carry forward. It also applies when arranging incomplete material is how the reader will discover the question.

A representation can help produce a distinction that was not available before it was used. Its usefulness is not limited to storing a finished answer.

Try an existing expression on the reader's material (§4.2.1.1). If none is available, take one step the reader will have to perform. Put what it uses side by side and try carrying it out. For an inquiry still taking shape, use the operation or observation that raised the question (§4.2.1.1). What operation would the reader have to supply? Spelling out a logical condition can still leave them having to invent a way to satisfy it. If the reader needs another way to do the work, [devise one](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39434---devise-and-revise-families-of-methods-of-thought-and-action). If they need the unfamiliar operation, show how to perform it.

A.6.3.RT.OE explains how to make an expression operative. Developing formation, interpretation or transformation rules is a separate notation-engineering task. The external [Notational Engineering DPF (NOT)](../../dpfs/foundational-thinking-dpf-suite/not/_index.md) offers optional methods for that work.

**Construct the contrast before choosing the format.** Place together the pieces that the operation needs to distinguish or combine. They can still contain uncertain interpretations or an unanswered question. Attempt the comparison, grouping, substitution or inference.

Where it fails, determine whether a missing fact, a missing operation or the arrangement of the expression prevents the result. Change the arrangement when it hides or confounds an available distinction. Obtain a missing fact when the receiving operation requires it. Preserve an unresolved question when it is the useful result of this attempt.

Arrange the material for the operation. Two cases may need to stay together so the reader can see a difference. A reader may need to move a claim together with its grounds, or have a prerequisite in view at the point of action. Try the work before adopting a form from another task. Stable labels and a small common structure can help repeated comparison. Keep them where they help. Where a field forces the same answer in cases that demand different ones, change what a reader can enter. Before dropping a field that fits only one practice, try completing the next entry without it. Recover the way to make the earlier choice wherever the work still requires it ([C.39.SMS §4.2](../09-part-c---kernel-extension-specifications/109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms42---build-the-common-ontology-around-the-choices)).

**Choose among expressions by what the reader does with them.** Continuous explanation can keep a causal argument or an unfamiliar inference together. A mantra can help retain an already developed connection during work; it cannot teach a missing operation merely by naming it.

**Write the explanation before shortening it to a prompt.** Take the first point at which someone doing this work would need an answer. Put aside your own answer and any choices you made to get it. Work with the information, tools and preparation the reader will have. Show how a practitioner can get from there to the next step and why it helps. If a fact has to come from elsewhere, show how to find its source, check what it means here and proceed as far as the evidence allows. If the reader has to invent a method here, give them a way to begin. Work out the method when that is what you promised. Before telling everyone to repeat one successful move, [try to do the job without that move](../09-part-c---kernel-extension-specifications/109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms44---establish-the-gain-and-its-reach). Say when it helps and show the other ways the reader needs. If the work cannot proceed without that step, explain why. If a rule prescribes it, identify the rule and where it applies. If the research is still open, say what the present account can establish and what remains to be found.

When a reader has to choose a measure, start with what they need to establish or decide. Consider two possible answers and work out how each could arise. For a time limit, identify which event it governs and what starts the clock. Where the answer depends on a relation between events, try holding one fixed and changing another within the allowed range. Follow each course to the first difference that could settle the question. Try to make that difference show up in a quantity the practitioner could observe or derive. Follow the work to where that quantity arises. Trace each entry you propose to use to what the recorder actually observes and when. If the record concerns something else, show how to get from what was recorded to the quantity needed or where to obtain a better observation. Try keeping the proposed reading fixed while changing the answer, allowing for other causes of the reading and the precision available. Where both answers still fit, show what can be inferred, arrange an observation that could resolve the difference or limit the claim. [Section 5.3](21-e-8---fpf-authoring-conventions-style-guide.md#e853---which-interpretation-must-travel-with-the-data) shows how to find the meaning of a date and of a time on a ticket.

Put the explanation where readers can use it. A question can introduce a difficulty you are about to resolve, invite someone to supply a local fact or [remind them of a move they have learnt](../09-part-c---kernel-extension-specifications/109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms45---give-practitioners-their-own-long-mantras). Where the method is to develop the inquiry itself, try an answer and show how it changes what to ask next, whom to ask or what to reconsider. A ready list may already have done this work for the reader.

Where learners should try first, give them the material and time to try before you show how. When you ask them to explain a step, give them material they can use to support or challenge the explanation. To teach how to discover the need for that step, start before anyone asks about it.

A table makes the same questions about several cases jointly inspectable. Its rows and columns need meaningful common interpretations, including the conditions under which values may be compared. A card makes a coherent contribution separately addressable and rearrangeable; explain what a connection between cards means.

A diagram can show what connects to what, in what order or where. Use the diagram’s convention to see what an arrow claims. To test a dependency, try doing the receiving work without what the other end supplies, allowing for substitutes that are actually available. A request can reach a recipient who never uses it. To report use, follow the request into the recipient’s work. A claim that it changed the outcome needs grounds for what would have happened without it. An executable expression can perform a specified operation, provided its inputs, interpretation, execution context and failure behavior are supplied.

Combine expressions when one supplies an interpretation or operation the next requires. Keep only the contributions needed by the intended use.

**Expose the interpretation where it is used.** Identify what each column measures or states, including its role and unit where relevant. A row can represent an observation, an attempted operation, a relation or a claim.

State the distinctions that affect the operation, including what an empty position means. A missing observation is not zero; a not-applicable question differs from an unanswered one. Use the domain's kinds, quantities and roles and the relevant FPF distinctions where they settle such a difference.

Distinguish content that must be available from content the practitioner must enter again. A visible value may be derived from a qualified source or retrieved from another record. Show how to recover that value when it matters. Where a contribution must come from the practitioner, provide a way for that practitioner to supply it. An illustrative table in a pattern is not automatically a record schema for every performance.

**Place, retain and change the support.** Place an interpretation or prerequisite beside the first operation that depends on it. In Archetypal Grounding, let readers inspect any intermediate result they will need again. Link to that step from the operation it clarifies. Keep assurance conditions available before consequential reliance even if their derivation is elsewhere.

If a form will travel without the surrounding prose, carry the interpretation and source return needed in that separated use. A direct link can be sufficient when the recipient has the access and can recognize when to follow it.

Compare the candidate with the best simpler expression by performing the same use at the same preparation. Retain a sufficient existing form when no worthwhile gain is shown. Remove a field or whole support when its contribution is unnecessary or supplied more effectively elsewhere, checking the use that previously depended on it.

Rework instead of adding a second copy when the existing expression contains the right material in an unhelpful arrangement. Add a new support when an operation remains unavailable or requires avoidable reconstruction. Revisit this choice when the question, source, recipient or separation from context changes.

An expert can show what the expression permits by deriving the result and counting the operations a specified procedure requires. A saving on that procedure need not reduce total effort. For claims about readers’ actual success or effort, use evidence of their work under the stated conditions.

**What can the reader leave out?** Determine which distinctions the surrounding work supplies reliably at each use. Try removing the corresponding material from the expression. When several passages supply the same information, test the proposed cuts together (E.8.ML:4.3.1). Can the reader still reach and justify each answer the work calls for? Can they still make the choices, try the changes and carry out the procedure they were to learn? Stop at each point where the shorter instruction lets them discard an intermediate result. Continue without it, allowing only what they can still recover in time. If a later change would make it necessary again, show how to recover it or say when to keep it. Now try each promised use away from the original context. Where entries share an unknown, try combining readings the shorter form admits. Could they all be right together under the original conditions? Restore the distinctions lost on separation, or limit where the shorter expression applies. [Section 5.3](21-e-8---fpf-authoring-conventions-style-guide.md#e853---which-interpretation-must-travel-with-the-data) works through both choices.

**Apply the construction to the pattern's own arrangement.** Keep the operation, its grounds and its use-changing conditions in Solution. In Archetypal Grounding give the example together with the instruction needed to interpret it. Connect it to the step it illustrates.

Canonical sections and stable addresses help readers return to the explanation. Authors may discover the missing step in rough notes, in a draft example or in practice. Recover that step in the explanation itself and apply §4.1 to the pattern.

###### E.8:4.2.1.3 - Choose examples by the explanation they make usable

Recover the question from the commission before assessing the answer the author has in hand. If the reader needs to explain why a practice repeatedly produces an outcome, locating one occurrence can supply evidence. The explanation must relate the practice to the conditions under which that outcome would recur or change. Apply that distinction to the question entrusted to the author, the question the text actually teaches and the work a separately issued assignment leaves to its recipient. Determine the content owed from the subject, declared scope and receiving work. Put the decision and what warrants it in reach of someone who comes back for the method. Use [E.7 §4](20-e-7---archetypal-grounding-show-how-a-practitioner-can-apply.md#e74---solution--mandatory-archetypal-grounding-subsection) to decide which steps need grounding. Derive the answer in Solution. Give the examples in Archetypal Grounding. Refer to each demonstration from the step it helps the reader understand.

Choose the check that fits the reader's promised use. To isolate an inference from a constituent to a whole, compare the two at a fixed level of model abstraction where that comparison is meaningful. Could the statement about the constituent hold while the whole fails to do what the text promises? To isolate the reach of a rule across instances, compare like structural scopes and vary the permitted circumstances. When the question requires models at different levels of abstraction as well as several scales or kinds of holon, identify which distinctions the models of the parts preserve and which dependencies the conclusion about the whole requires. Which combinations of individually possible states can occur together? Establish the constraints linking the parts or justify the conclusion across all combinations left open. C.39.SA:4 helps select the scopes, C.39.WA:4.2 deals with relations across composition scales, and C.37.MM:4.1.1 connects the models for that decision.

**Can the reader do the work without the illustrations?** Set aside any worked answers. Start with what the reader could know and use when the job begins. Leave open every choice the method promises to teach. Follow the method through each inference to its stopping condition, including where there is no worked example. Which step could you make only by supplying a fact, an interpretation or an operation yourself? Is that part of the reader’s declared preparation, local information they can obtain or a contribution the explanation owes them? For the last, restore the step and follow its consequences (C.39.GA).

**Which trials belong in the book?** What does the step depend on across the subjects in scope? If the grounds are uncertain, try changing the subject ([E.7 §4](20-e-7---archetypal-grounding-show-how-a-practitioner-can-apply.md#e74---solution--mandatory-archetypal-grounding-subsection)). If you have to change a premise, account for the change in the rule. Then choose what the reader needs to see to use it. Keep a demonstration when it shows how to find or establish something the reader might miss. Read the demonstrations together. Would they suggest a restriction the rule leaves open? Make the choice visible. Two applications in one field can expose different limits. A change of field alone may add nothing.

**Test the reach of the advice.** Keep the observations fixed and vary a circumstance they leave open. Could a different relation or method account for them? If the answer, the grounds the reader must give or the action changes, show how to distinguish the alternatives or what remains warranted either way. Publish the contrast when it helps a reader recognise or make that judgement.

When the promised capability is to choose and connect ranges, establish which choices the heading, diagram or table has already made. Which kinds of holon, constituents and wholes, levels of abstraction and links did the learner still have to select? Explain how to choose those ranges and connect their contributions to the same decision (C.37.MM:4.1.1). When testing independent construction, leave those choices open and judge the work at the reach the evidence supports.

When the reader is learning to model a domain, say what the reader must do with the domain's own types. For a transdisciplinary principle, explain which distinction applies to those types, how to recognize the relation and what inference it warrants. For a domain principle, supply the field's own rule and its conditions. If the intended result is a way of working, explain how to select or construct the next operation, what it produces, and which dependent choices to revisit when its grounds change. A single publication may teach all of these. For unfamiliar material, show how the available distinctions guide the selection, connection or revision of local types and what follows in the recipient’s terms. For practice in doing this, leave those choices to the learner. A worked case makes that reasoning inspectable. C.39.WA:4.3 distinguishes the relations used in such inferences.

Try the instruction itself in the language of the practitioner before using a worked answer. Put the people or systems, objects and observations available at the time in place of the general words. How could the reader find each match? Can they perform the step and tell what it gives them? Check any revision the same way. Try the worked passage in those terms too. Which actual thing plays which part, and how does that affect what the practitioner can conclude or do? Read it aloud when testing spoken use. Work from the promised result back to the evidence. Which connections must hold for the observation to warrant that result? Make the local contribution of each connection visible in the example. Credit learners for the links they find themselves. See [§5.4](21-e-8---fpf-authoring-conventions-style-guide.md#e854---what-should-a-reader-be-able-to-choose).

Use E.7:4.1 when the reasoning changes scale. Which relation among the parts warrants the proposed rule for the whole? Follow the connection wherever a later conclusion depends on it. [C.39.SA §4.3.1](../09-part-c---kernel-extension-specifications/115-c-39-sa---choose-which-parts-and-wholes-matter-and-what-the.md#c39sa431---name-the-composition-law-in-the-decision-it-supports) derives the required evidence from the contribution of the parts. [Its worked case](../09-part-c---kernel-extension-specifications/115-c-39-sa---choose-which-parts-and-wholes-matter-and-what-the.md#c39sa54---did-the-test-establish-joint-performance) follows one decision across equipment, its test method and the work recorded.

When an author uses a case to test an independent choice, identify the choice the prompt leaves open, the sources and help available at that point, and what the learner actually supplied. A problem statement in a brief can support a test of evaluating that formulation. To test formulating the problem, use work in which the learner still had to frame it. An earlier working record can supply that evidence. Apply the same test when the task is to construct a disciplinary model. Inspect which unit, identity criterion, correspondence or decision rule was already given. A worked answer can show how the learner applied it. For independent construction, establish which model choices the learner made and whether the resulting model serves the assigned use. When the learner must also justify those choices, examine the grounds they supplied. If a completed form could be copied, check the result itself and keep attribution open until there is evidence of the learner's work. E.23.CDI:4.2.1 guides the separate decision about how a holder can acquire and demonstrate a capability under its working conditions.

**Keep the explained subject and its example distinguishable.** When teaching a Method, identify the reusable way, the actual or stipulated performance that illustrates it, and the material on which that performance works. Show which choice or action in the example enacts which operation and why its result is usable next. Use E.7:4.1 at the transition into the example and back. A quotation, table or diagram used on its own needs enough of that introduction for its reader to tell whether to follow a procedure or examine it for a possible error.

**How can I choose an example that distinguishes two rules?** Identify when each rule applies. A case covered by one alone can teach where to use it. Where both apply, respect their shared assumptions. Try an answer one permits and the other excludes, then reverse the comparison. When each rule determines one quantity on the same input and subtraction is meaningful, find when their difference can be nonzero under the shared assumptions ([§5.4](21-e-8---fpf-authoring-conventions-style-guide.md#e854---what-should-a-reader-be-able-to-choose)). If a rule allows several answers, two different values can both meet both rules. One answer permitted by only one rule suffices to disprove equivalence. Work back to the facts or choices that would account for the difference. Look for a case where they can occur together (F.19 §4.3.1). If they always agree within the intended range, a comparison of their answers cannot teach which to use. Look for a difference that matters to the choice, including what it takes to apply each rule. Explain how the reader’s purpose selects the relevant difference.

Make the common claim, its scope and its grounds available in Solution, through a derivation or an accessible source where needed. State what may vary and which conditions make the relation or operation applicable.

If the text calls the example a stricter model, compare the two models for the same inquiry under B.5.MR.

**What helps whom?** The method helps the practitioner make and justify the choice. Locate the step a reader may find hard to follow. Use [E.7 §4.1](20-e-7---archetypal-grounding-show-how-a-practitioner-can-apply.md#e741---show-which-things-and-relations-instantiate-the-rule) to show what the illustration helps that reader understand and what the passage also establishes as proof, evidence or refutation. If you shorten the passage, preserve that reasoning. A clear step needs no further illustration.

**Choose meaningful variety.** Which differences in objects, relations, evidence or purposes change the work? Changing numbers in a derivation leaves open how to explain a cause from uncertain evidence or recommend a course under competing purposes. Show what holds across the applications and what changes on subject grounds.

To teach a distinction, vary what could mislead a learner while preserving the grounds. Then vary what should change the judgement. A learner can discriminate before stating a complete rule. For further instruction see HCD.5:4.2.1 and HCD.6.1:4.2.2.

**When to change the case.** Continue it when an earlier choice determines what remains possible. Establish which resources the first use consumes and which results remain usable. If a new question needs other objects or a relation the case cannot show faithfully, change the case or give the reasoning directly.

**Check the promised use.** Can the reader get from the rule to the work and return with a justified decision under the material variations in scope? Vary the work, including differences inconvenient for the author’s chosen setting. Restore a missing operation or its available source. Revise the demonstration when a correspondence remains obscure. Use F.19's evidence and coverage conditions for a claim about what readers recover.

##### E.8:4.2.2 - Package-form and neighboring-pattern reference discipline

FPF package-form words and neighbouring-pattern references carry stable meanings. State the relation the sentence asserts, and use the governing subject pattern when that relation is not recoverable from ordinary wording.

For an ordinary neighbouring-pattern reference, state the concrete contribution and cite the PatternID. Distinguish a source for what this passage says from material the reader is directed to apply, using E.8:4.2.2.2. An identifier or locator only helps the reader find that content; it does not declare this purpose. Identify an exact claim-bearing episteme, `ClaimGraph`, edition, or relation assertion only when a named later use depends on that identity.

A local `...PatternLocator` field may remain where a schema already uses it as a non-semantic convenience, but ordinary prose and entry cues do not require one. It never substitutes for the cited content's concrete contribution or, when the stronger identity branch is active, for the exact claim-bearing content.

Changing only a locator without changing what it resolves is a representation change; changing the defining content or exact assertion may reopen the semantic object whose receiving use depends on it.

Keep the following package and relation words distinct:

- **pattern reference** = a reference to pattern content whose contribution and purpose in the referring passage are stated; citing that content as a source and directing its application are different uses;
- **specialization** = an exact relation in which the child carries the required parent content plus an explicit child delta and use boundary;
- **overlay** = a cross-cutting reading or review projection over stated source content; it adds no authority or obtaining relation by name;
- **profile** = a declarative bounded-use or review projection from stated source content, not a replacement pattern or actor;
- **family** = a recurring class of cases under an explicit membership rule, not a hidden common owner;
- **bundle** = a packaged set of defaults, allowances, or coordinated members whose actual relations remain explicit;
- **cluster** = a navigation or reading-order grouping, with no semantic relation by grouping alone;
- **suite** = a coordinated set whose suite-level membership and coordination semantics are stated;
- **pack** = an editorial, source, review, or delivery grouping, not semantic authority;
- **kit** = a reusable coordinated publication or boundary-description package with exact kit-level membership and use;
- **record** = a case, report, assertion, representation, or review record under its own identity;
- **umbrella** = a provisional review head spanning possible subfamilies before an exact membership rule and the relevant claims and relations are settled.

These words are not interchangeable and do not stand in for a missing relation. Say `specialization of … with delta …`, `profile projecting … for use …`, `overlay reading …`, `bundle containing … under membership rule …`, or another exact formulation.

A source-defined position name may be reused when the cited content defines that position and the current assertion uses it in that sense; otherwise recover the meaning through `E.10.ROLE` and do not improvise near-synonyms for stylistic variety. The preceding receiving-use discriminator decides whether exact claim-bearing content must also be identified.

###### E.8:4.2.2.1 - Precision-restoration placement discipline

When a pattern or companion text is drafted from `E.10` or `E.10.ARCH`, distinguish three authoring objects:

* **`semanticArea`** is the Part-F semantic unit for a wording-use restoration row: one Concept-Set row, one UTS row, or an explicitly bounded row-set. It is declared with `semanticAreaBaseConcept` and `semanticAreaSenseFamily`.
* **`ontologicalNeighborhood`** is the applicability neighborhood around that named `semanticArea`: nearby primary `EntityOfConcern` kinds, relation kinds, claim records, content that defines or constrains the current use, non-use boundaries, and remaining reader use that can carry the recovered meaning after the wording is repaired.
* **`pattern nest`** is the publication and specialization placement of a pattern under a declared family or membership relation.

These are not synonyms. A precision-restoration pattern is placed in the pattern nest whose primary `EntityOfConcern`, relation record, or claim record it repairs. Its `semanticArea` states the Part-F semantic unit it repairs, while its `ontologicalNeighborhood` may name several direct relations and pattern content that defines or constrains the asserted uses.

Use the relation to locate the affected assertion. Give the remedy where the reader has to decide what the assertion means. See [§5.5](21-e-8---fpf-authoring-conventions-style-guide.md#e855---keeping-addresses-and-explaining-references).

Affected patterns should use a thin pointer when the first-stage wording repair belongs elsewhere. The pointer names the selected restoration pattern and the condition that triggers it; it does not copy the trigger registry, the full `E.10.ARCH` recovery algorithm, or a second local architecture for the same repair. The affected pattern then keeps its own subject matter: the characteristic, structure, view, episteme, relation, evidence, assurance, gate, work, decision, or adequacy question it already governs.

If a draft proposes a new precision-restoration pattern, the authoring claim must show the repeated wording failure, `semanticAreaBaseConcept`, `semanticArea`, `semanticAreaSenseFamily`, the recovered primary `EntityOfConcern` kind or relation/claim record, the intended pattern nest, the neighboring governing relations, and the admissible action left after repair.

A new pattern is not justified merely because a word appears often, because a local checklist wants a bucket, or because a campaign needs a tidy grouping.

###### E.8:4.2.2.2 - Make the purpose of a reference clear

A reader should be able to tell whether a reference gives the source of an explanation already supplied or points to material they are being asked to use. Express that difference in ordinary prose:

- A **citation** identifies the basis of a claim, definition, quotation, comparison or explanation. Make clear what is taken from or justified by the source. When the quoted or explained material is sufficient for the present work, its citation adds no obligation to open the source before using it.
- An **application reference** asks or invites the reader to use the named material for a contribution to the current work. Say what to obtain or do there and how it bears on the present question. Keep any condition and the force of the advice clear: a required dependency, a conditional next move and one possible way are different. This is an explanation, not a set of fields to add to every sentence.

Prefer wording that makes the purpose clear. A conventional citation attached to the claim or an explicitly identified source column can establish the basis of the claim. For an application, state the work the reader needs to do with the cited contribution. Do not prefix an already clear instruction with another label.

Short `Source:` and `Apply:` cues are available when they help distinguish otherwise ambiguous entries in a compact list or table; they are not mandatory markup. Keep the address or ordinary Markdown hyperlink unchanged. No new link protocol, suffix, HTML attribute or address separator is needed.

The purpose belongs to this use of a reference, not to its destination. A pattern can be a source in one passage and material to apply in another; an external paper can also describe a Method to use.

When both purposes matter, explain both contributions rather than leaving the reader to infer an instruction from a citation. Do not hide an operation or use-changing condition that the reader still needs behind a source citation. If it must be obtained elsewhere, say so and explain the return to the present work.

A sentence, list introduction or table heading can establish the purpose for a clear group. A generic `Relations`, `Solution`, `Rationale` or `See also` heading does not decide it. Separate mixed uses where their difference changes what the reader should do.

Pure navigation, declared identifiers, address examples and addresses that merely name participants in an explicit relation need no source or application cue. In “X specializes Y”, Y names a participant; it is not automatically a citation or an instruction. But “X supplies comparison” at a step needing a comparison can leave the needed action unstated. Say what the reader can use here. A source may already compare the alternatives in question, or it may give a Method for comparing them. If the decision requires another party’s assessment, identify what counts as receiving it.

See [§5.5](21-e-8---fpf-authoring-conventions-style-guide.md#e855---keeping-addresses-and-explaining-references) for both uses of a single source. Neither form settles truth, authority or sufficiency. Inspect a cited source when its meaning, assumptions or evidence need examination for the present reliance. Do not make that an automatic extra reading. For an application, an adequate existing result or already understood Method can suffice without rereading or repeating the work. Check what the commission leaves to you. A suggested method may be replaceable. If the assignment or an applicable rule calls for using that method, reading a particular edition, repeating the work or obtaining an independent assessment, check which of those actions have been carried out for this use and which are still due. An application reference cannot make unavailable material available, excuse an unexplained connection or establish that the promised result has been obtained.

Read a proposed destination far enough to establish that it supplies the contribution the referring text promises. If it does not, change the direction or develop what is missing rather than merely changing its wording.

Judge the connected passage as prose for its intended reader: can they tell what is available here, what they are being invited to obtain elsewhere, and what happens next, without decoding labels? When an extract loses a heading or introduction that supplied this meaning, retain the necessary purpose and condition in the extract. Use E.11.PUA:4.1.1 when deciding how to follow such a reference.


##### E.8:4.2.3 - Intended-reader discipline for pattern prose

The intended user is the agent that uses the pattern. Write for the work it supports, such as organising thought, investigating a question, changing a system, publishing a description or reviewing a result. One agent may apply the pattern while another performs the work it describes.

**Check which system the claim concerns.** Try the operation with a different performer. What capabilities, access or authority does it require? Use the action or role in the general instruction. Name the particular performer when the evidence depends on who performed the work.

**Which assignments must still work?** Take the next use of the result and find who needs what from whom. Which roles can one agent hold? What requires different agents? When a supplier and a customer use the same service, trace each act, from sending an order to acknowledging it, to the authority it requires. Does the service relay the message or act for either party? What may the service commit each party to? If the same agent represents both parties, what may it carry from one assignment into the other? When several agents share a decision, establish how their contributions combine under the rule for making it. Can each obtain and use the necessary information in time? At each choice group the possible histories by what the decision maker can tell then. Two histories that an earlier participant could distinguish may now look alike. For a guarantee, show how their rules for acting on those grounds work together through every outcome. Derive the result for the assignments the work admits. A common argument can cover several. Say where it depends on a particular allocation, capability or relationship ([A.13 §4.1](../07-cluster-a-v---constitutional-principles-of-the-kernel/12-a-13---the-agential-role-agency-spectrum.md#a1341---the-core-definition-agential-participation-through-an-exact-system-role-assignment)).

To check a claim about a decision or a capability, hold the result fixed. Could the same result have come from another agent’s judgement? If that would change what the evidence establishes, identify the agent whose contribution matters and the conditions under which it was made.

Distinguish who may decide, who supplied the judgement and whose capability is in question. Show how to establish what help reached the agent before each choice and what the agent decided. To judge capability, an earlier performance under comparable conditions can suffice. If a consequential doubt about present ability remains, ask what another performance could establish. Where needed, examine one that leaves the relevant choice open. To attribute a past decision, look for evidence from that occasion. See [§5.4](21-e-8---fpf-authoring-conventions-style-guide.md#e854---what-should-a-reader-be-able-to-choose).

The pattern’s sections explain the described subject, the user's action and result, costs, and grounded boundaries that change use. Public architectural explanation belongs here when it helps the reader understand, select, combine, or adapt the Methods.

Explain why a profile specializes one step but reuses another, how a combination makes its next result possible, or when an alternative would be better. State the relations that apply in `Solution` and explain their reasons in `Architectural Rationale`. A whole language and its profiles use the same content functions through `E.11.PFP:4.7`.

`E.8` reader and reviewer wording is framework-authoring wording. Project-side publication readers, explanation readers, comparative review units, and participants in named project-side review relations are governed by the patterns that name those units and relations, such as `E.17`, `E.17.ID.CR`, `E.17.EFP`, `A.10`, `A.15.4`, `A.20`, or `A.21`.

Keep the development history of the current pattern version in its DRR, companion, review, or release material. This includes current arguments for promoting a draft, authority-reference or naming freezes, merge and landing state, and review correspondence.

When a development decision contains a durable reason that changes practitioner use, publish that reason with the necessary explanation and source return; retain the dated decision and its evidence in the development record. Users need enough reasoning to understand the choice without reconstructing that record.


##### E.8:4.2.4 - Human-facing fit beyond intended-reader correctness
What difficulty would lead a reader to this pattern? An author who needs to decide where a new rule belongs already has an architectural question. A practitioner trying to use a supplier’s result needs to know which question the supplier answered and whether its answer holds in the receiving work. That difficulty is recognizable across fields before the practitioner has identified the local result, its assumptions or its recipient. Use the opening to bring that question into view. Introduce the framework’s categories where they help the reader work it out.

When a broader umbrella name and a narrower operative branch are both used, the recognition text should also tell the reader how the branch fits under the umbrella, what it governs and which action and predicate apply, as described in §4.2.1 rather than leaving that reconstruction to a later declaration block or companion note.

**P-2 epistemic precision check.** When the E.10 criteria call for epistemic precision restoration in pattern prose, the first admissible action-guiding move must survive as remaining admissible reader use or be replaced by a neighboring FPF rule whose content now defines or constrains that claim application. `E.2` `P-2` and `E.12` require this.

Intentional didactic metaphors and vivid Plain recognition lines are admissible when they are ordinary recognition aids or when their claim kind or admissible-use boundary maps back to Tech under `E.10:6.2`. A precision-corrected rewrite that leaves the recognition text inert is still under-authored.



For method guidance, explain in `Solution` what the performer should attend to or compare when it can change the next move: conditions needed for the operation, consequences expected from it, and whether the obtained result serves the receiving work. Give a reachable continuation when a condition is unmet, unknown or the result leaves the original concern unanswered.

`B.5.PI` develops an opening into inquiry; `B.5.EA` helps when the concern cannot yet be expressed, and an early cue can remain unresolved. Put these connections where they change use, including in first authoring.

Do not add a compulsory monitor, extra form or copied “watch for anomalies” paragraph to every pattern. A known adequate result can still end the work directly.


Use the recognition and assurance functions in §4.2.1. Put the working situation and first useful result in `Problem frame` and `Solution`; add candidate-pattern comparison cues when a question about finding the right pattern remains under E.11.

**Entry-cue authoring rule.** Start a cue with what the user can already recognise, before a PatternID, card, template label or internal category. Where they already have a question, use their terms. A direct statement of the difficulty can do this too. Otherwise show how to start from a task or observation and develop a question (§4.2.1.1). Try the cue with different material that calls for the same method (E.7 §4.1). Which question would the reader take to it? In the cue itself name what the method lets them do or establish and how to begin, cite the pattern ID and give the smallest result usable now with its stop or return condition.

Add a tempting overread only when the `F.19` plausible-reader test finds independent local grounds and a consequence for the reader’s understanding, judgement or action. Name an exact episteme, `ClaimGraph`, or edition only when a later use depends on that identity. The cue guides reading; it does not by itself constitute a result or relation.



Compact candidate-pattern comparison belongs in `E.11`-distributed entry material. Longer first-entry comparisons belong with E.11's bounded-comparison explanation; `E.11:5.7–5.14` supplies worked examples.



Keep a claimed breadth visible at first reading and preserve the same claim as the assurance text develops it, under §4.2.1.

For a repair that brings the choice into the problem frame, see [§5.5](21-e-8---fpf-authoring-conventions-style-guide.md#e855---keeping-addresses-and-explaining-references).

##### E.8:4.2.5 - Design-time and run-time referents stay separated in pattern prose

Pattern prose keeps the referents needed by its declared subject and use recoverable. Authoring, review and publication are valid governed subjects; state their actions and rules directly. Distinguish design-time, run-time and normative-publication referents when that distinction changes the claim. Where readers will both design a practice and investigate its operation, use [§4.2.1](21-e-8---fpf-authoring-conventions-style-guide.md#e8421---recognition-text-and-assurance-text) to determine what each can have when the work begins.

Apply §4.2.3 to place this edition's drafting, review and landing history in its development carrier. Retain any durable reason that changes the user's action, choice or boundary in the public explanation.

If a pattern or example claims **autonomy**, name the admitted `U.System` whose freedom of action is being evaluated and use the current `E.16` pattern that defines or tests the claim. Add another relation only when it is current under its own governing pattern.

Admit dated Work under the A.13-first and independent A.15.1 rule in `E.8:0.3`. Use evidence about the organization when its performance as a whole is claimed. Trace an individual or joint contribution when the account attributes that part of the work. Add `F.6` only for precise assignment-bound attribution. Add autonomy apparatus or a vignette only when it helps the reader use that claim. Apply `F.19` after recovery; if the corpus supplies no direct governor, return `A.6.RCD missing-governor`.

### E.8:5 - Archetypal Grounding

#### E.8:5.1 - Turn a framework outline into a usable common account

An author has three short chapters about selecting a source, reusing a rule and refreshing a decision. The commissioned introduction must explain how readers can keep source-based decisions justified as their sources change.

The draft says: "Find a source. Record its title and date. Apply the rule. Review the decision whenever a new edition appears." Its sequence names the activities but leaves their connection unexplained.

The author follows the required decision back through the material. A source is useful here because a particular claim, under stated conditions, contributes to the decision. Its title and date enable recovery of that claim. A later edition matters through a change to that contribution. This dependence gives the common account its organizing ground. The author writes:

> Begin with the question the decision must answer. Work back to a step that needs support. Identify what would justify it and look for a passage that supplies that ground. If a claim has already been cited, locate the first step that relies on it. Check what the source assumes and what is known about this job. For a rule, check whom it covers and when it applies. Show what follows for the decision and which choices remain open. Keep enough source identity to recover that basis. When the source changes, compare the used claim, its conditions and limitations. Reconsider the decisions whose grounds are affected. An already adequate source or unchanged contribution can continue to serve its existing use.

That paragraph changes the organization of the three chapters. Selection now returns a qualified contribution to a question. Reuse explains how that contribution enters the decision. Refresh follows the resulting dependence, returning to selection when a usable source is lost or to application when its conditions change.

Each chapter can still serve an independently arising question. Their common account explains how their results connect.

The author distributes the remaining content by function. The Problem explains why a title and date can coexist with an unsupported decision. The Solution supplies the operations and their returns.

The Rationale compares dependence-based refresh with redoing every source-based decision after any edition change, including the cost and the risk of overlooking an affected use. Grounding shows how the decision depends on a source claim; the Conformance Checklist asks whether the used claim, applicability and affected decision can be recovered. These functions guide what is written, rather than providing places for repeated assurances that the account is complete.

In the constructed case, a handbook's rule sets a maximum reporting interval of seven days, and a team has chosen weekly reporting on that basis.

When a new edition changes the chapter title while preserving the rule and its conditions, the team retains weekly reporting and updates the reference. When the applicable maximum drops to five days, seven days would violate it. The team must revise its decision. By varying what changed in the handbook, the author helps readers distinguish revising a reference from revising a decision.

Suppose the commission expands to recommendations whose suitability also depends on the recipient's preferences. The current source account leaves that additional ground implicit.

Return to the case with the seven-day limit. The team checks that the reporting schedule meets that limit. The analyst prefers one Friday report to save preparation time. The dispatcher uses it to plan on Monday. Suppose the dispatcher starts taking bookings on Wednesday and needs figures from that morning. The Friday schedule still meets the interval rule. Last Friday’s report cannot supply figures from Wednesday morning. Try adding a Wednesday update or giving the dispatcher access to the figures as they change. Check when each arrangement would supply the figures, whether the dispatcher could use them in time, what each arrangement would cost and which each participant prefers. Even if both work, the dispatcher may prefer one Wednesday update to checking the figures throughout the morning. If the team promised a Friday report, compare arrangements that still provide it unless those entitled to change the promise agree otherwise. The author now revises the general advice in the introduction. For a recommendation, compare how the options that meet the rule and keep the promises serve those involved or affected. Whose preferences count? Explain how they affect the recommendation. Return to that comparison when a use, a preference or a promise changes, even if the handbook rule stays the same.

#### E.8:5.2 - Keep expression, organization and evidence in their roles

The date-conversion repair in §5.3 shows how to preserve an operation, its conditions and a return to fuller explanation when changing the reading arrangement. Use that case for the form-and-access question and section 5.1 for construction of a common account and its constituent explanations. Their different contributions follow the authoring work the reader needs.

Small subject sentences can illustrate density without jargon: "The pump casing seals at this face" names the relevant action and location; "The claim states its predicates explicitly" names an epistemic subject and its property. Their role is to illustrate expression. The organizing explanation and performed authoring choices in section 5.1 carry the larger construction.

An individual pattern uses the canonical sections and required `:End` sentinel. A whole-framework account uses the publication arrangement in E.11.PFP:4.7 while answering the relevant content questions. For a claim about **F (Formality)**, use C.2.3 and state the expression-rigor criterion it satisfies.

#### E.8:5.3 - Which interpretation must travel with the data?

**Choosing the form of a date-conversion instruction.** Apply §4.2.1.1. To choose between the two readings of the ambiguous date below by using the supplier’s rule, the reader needs the order that applies to that row. Which source supplies it? For the files at issue, supplier North guarantees month/day/year and South guarantees day/month/year. The intended reader can run a converter given a date order. The author's task here is to choose an expression that makes the selection, its reason and its limit usable.

Begin with the tempting two-column arrangement:

| Raw text | ISO date |
| --- | --- |
| `03/04/2026` | `2026-03-04` or `2026-04-03`? |

The cell exposes an unresolved interpretation; selecting one output by appearance would invent information. The author asks what differs between the two legitimate conversions. The supplier guarantees distinguish the two interpretations. Rework the comparison:

| Source of this row | Raw text | Interpretation supplied by the applicable guarantee | Converter result |
| --- | --- | --- | --- |
| North | `03/04/2026` | month/day/year | `2026-03-04` |
| South | `03/04/2026` | day/month/year | `2026-04-03` |

The unchanged raw characters and different results remain adjacent. The table expresses the source-to-interpretation relation which the two-column prototype lost. The surrounding explanation shows how the applicable guarantee determines the date order and why guessing from the characters is invalid.

`Source` designates the supplier for this row; the interpretation is an input to conversion derived from that supplier's guarantee, not a newly observed property of the date. Neither the interpretation nor the output must be manually recopied by every user.

The table puts both rows in view together. Separate cards would need a way to display the two rows together for that comparison, and this task requires no rearrangement. A dependency diagram can explain the same selection when its connections become the difficult part, but adds no needed distinction to these two rows. The table and its short explanation therefore serve this example.

For experienced users, “use the applicable source order; do not infer it from an ambiguous date” is a recall cue with a return to the explanation. It does not replace that explanation for someone learning the selection.

To teach the first choice, the author tries converting a row with no order marked on the form. Trace the row to the file it came from. Use the supplier’s guarantee if it covers that file and row. If the order is still open, check whether the export instructions for the supplier and version in use specify it. If they do not, look for an entry such as `17/04/2026`. With valid dates and only the two orders in the table, 17 cannot name a month, so this entry uses day first. Before using that finding for `03/04/2026`, establish that one date order applies to both entries. A single export under a rule that uses one order throughout would suffice. If that rule is in doubt, check the exporter’s settings and whether it converts dates from every input or copies some dates as supplied. If rows can use different orders, ask for the original entry with the month written out or check that event against an independent dated record. “Which order applies?” can now remind the converter’s operator to do something they know how to do (§4.2.1.2).

Now change the receiving use. A work session contains only North files under one applicable guarantee, and the converter receives that fixed order from the session's qualified configuration. A repeated source and order entry in every manually completed row supplies nothing further to this session's conversion. Remove those repeated inputs from the local working view; retain the scope statement and its return to the guarantee. The two-column raw/result view is sufficient there.

If a row is later exported alone or South material enters the session, that contextual supply no longer suffices: recover what establishes the date for that row before relying on the conversion. For this ambiguous entry, find its source and the applicable guarantee or verify the date independently. A separate request for the source or order still requires that information. This is a conditional removal, not a claim that source identity never matters.

In a different change, South starts using mixed orders and supplies no row-level interpretation. Preserve North's results and the earlier qualified South results. Mark the ambiguous new South row as unresolved; neither a fuller form nor running the converter twice chooses its meaning.

For that row obtain trustworthy information about the order or a verified date. Where at least one interpretation fits and all that fit give the same date, the date can be settled even if a separate request for the source order remains open.

The raw/result prototype, the source-qualified comparison and the reduced single-source view expose why different forms support the same conversion in different conditions. They illustrate the choices. With the two original guarantees, 03/04/2026 by itself admits two different days. Knowing which supplier issued the row settles the date. In the North session the configuration already supplies that distinction. For a claim about actual performance, compare evidence from similar work with comparable preparation and help, allowing for other causes of a difference.

**When does the clock start?** A request to “choose a suitable measure” can leave exactly as much work unexplained as “Which measure would you choose?” To measure one customer’s wait for service, follow that person from joining the queue until service begins. Look for a record of each event for that person. Before using the printed time, find out which event sets it. Check the instructions for the machine as configured or follow the recording process. If the event is still unclear because the customer joined the queue just as the ticket was issued, compare the printed time with both events on an occasion when they were far enough apart to tell. Compare times on a common clock or allow for differences between clocks and for recording error. If issue followed entry, a lower bound on the interval from issue to service is also a lower bound on the wait. For the full wait, look for evidence of when this customer joined. This move from the activity to the record can be the very thing a new reader needs to learn. For a check on how long service itself took, the same customer’s wait will not do. Find when service began and ended.

**How much to carry into a short reading?** The author of a portfolio-comparison pattern works one choice in its grounding section. A common application can carry the longer calculation and the changes of conditions. The author points to the alternatives and checks that the application actually gives the calculation for those choices.

A reminder to reuse an earlier evaluation needs to tell the reader when it still answers the question and what might have undermined the evidence. Put that advice where the reader will decide whether to rely on the evaluation. A reader adapting the converter needs to know why each converted date denotes the day recorded by its supplier. Establish which days each input can denote under its source rules. At each import, conversion or export, interpret the output by the rule available at the receiving end. Show why each unambiguous date still denotes the original day and each unresolved date admits exactly the readings the evidence still allows. When rows share one unknown date order, keep that link too. With only the two orders above, `03/04/2026` and `04/03/2026` from one such group must denote different days. Storing two independent sets of possible dates would let someone assign both to the same day. If one row later settles the order, the recipient can then apply it to the others covered by the same rule. This is the invariant the revised process needs, including when the order changes. An experienced operator using the unchanged converter may need only a brief reminder.

#### E.8:5.4 - What should a reader be able to choose?

**What does each reader start with?** An author explaining both the design of an admission rule and a verdict under it has to supply two different starts. To design a rule for admitting work, start from the result the work should secure and any promises already made. Suppose you accepted a proposed job. Trace what it would take to finish it alongside the work already accepted. Look for a step where accepting the job could leave too little time or capacity for the new job or earlier commitments. Base the rule on what the agent admitting the job can find out in time. For a guarantee, try admitting the job only if there is a plan the participants can follow that will deliver the intended results and keep the promises in all cases consistent with that information. Allow each participant to act on later information as it reaches them. Try two requests the admission service could tell apart but the dispatcher sees only as “accepted”. If the dispatcher cannot tell them apart when a start must be chosen and no start works for both, the guarantee fails. Even when every pair has a common start, those starts could differ. For each group of requests still indistinguishable then, find one start that works throughout the group. Follow the plan through every possible outcome (§4.2.3). If necessary, pass on the missing distinction in time or revise the rule. Check which jobs the rule would admit, what could still fail and which feasible jobs it would turn away. A verdict on a particular planned job needs the applicable rule and the facts about that job. When a pattern offers both uses, give the starting materials and sufficient result for each. Carry the conditions for the particular verdict into checks of that verdict. Judge the rule design by the work it must cover.

**When is a further explanation useful?** Take an editor deciding whether to add a pattern about explaining correspondences. For two terms already agreed to be interchangeable within one catalogue, the catalogue entry lets the editor use either name. A worked case that just calls this a rename can be replaced by a reference to the entry when the comparison needs no illustration. Now consider a teacher writing that returning to an unresolved question is like a path returning to its initial state. F.9 can establish the correspondence for the return. Does the analogy also let the learner conclude that the next steps must repeat? The teacher can use F.9.1:5.4 to explain the return already observed. To predict the path’s next step, inspect the successors allowed by the model. To predict what the speaker will do next, establish which continuations are open to the speaker and whether the correspondence covers them. For a comparison of the two observed returns, the editor can use the existing source descriptions. Investigating possible continuations is worth the effort when the intended inference concerns what happens next. Judge any other coverage promised by the publication in turn.

**Would a title give the choice away?** “Test a method” cannot distinguish obtaining trial observations, checking description coherence, judging fit in another situation and comparing practical worth. A method that first decides whether further evidence is worth obtaining can finish with an existing answer. “Design experiments” would hide that first result. Name whether and how to experiment when both questions belong to the method. A quotient method can pair a phrase about treating objects as the same with *quotient*.

**Which field facts connect a part to the whole?** “I’m choosing the duty pump as a subsystem of our cooling station. The user needs 10 m³/h at the outlet. At this duty 2 m³/h returns through the bypass. Those are the only branches, with steady flow, no losses and volumes on the same basis. I need a pump that supplies 12 m³/h at the required head and fits the station’s connections.” E.7:5 gives a worked change of register.

A guide can return to that judgement later. Could a pump test establish delivery at the outlet? To assess a promise, compare the flow at the agreed delivery point with what was promised. For the user’s question, work back from where the flow is needed to where it was measured. Check that the test covers the proposed operating point. Trace any inflow, diversion or accumulation between the two points. What does the balance establish where the user needs the flow? The same question about an attendance total leads the reader from the advertised session back to an entrance serving several sessions. Local arrangements determine what evidence is needed. Credit learners for the links they find themselves.

**How can we select a revealing comparison?** Consider how to choose a case that lets an analyst see why equal weight per person and equal weight per group can give different overall means. Take two nonempty groups partitioning the people, with sizes $n,m$ and group means $a,b$. Equal weight per person gives $(na+mb)/(n+m)$. Equal weight per group gives $(a+b)/2$. Subtracting the second from the first gives $(n-m)(a-b)/(2(n+m))$. The means differ exactly when both the sizes and the group means differ. The explanation designer can now choose a case that makes the difference visible, or use the derivation itself for an audience that can read it. To choose the weighting, recover whose mean is wanted. For the mean over all people, each group contributes its total, obtained by multiplying its mean by its size. For the mean of the two groups’ means, each contributes its mean once. If the commission leaves that unit open, give both readings or settle the intended use before choosing. When teaching how to choose between rules, give the reader the grounds for the choice as well as a case in which the results differ.

**When would the next step change?** One strength test can destroy the only specimen. To explain what two analyses can share, distinguish that specimen from a record of its dimensions. Both analyses can use the record if it applies to the material and conditions each concerns. To ask whether the second analysis can still proceed, the author keeps the first test in the story and asks what the second analysis actually requires.

**Example of separating the authority to decide from the ability to judge.** An engineering role may be open to a person, a technical system or a division. A robot measures the diameter of a part. Under the contract, the customer’s inspection unit decides whether to accept the part. The unit accepts it. It could have relied on the supplier’s report that the diameter was within tolerance. An inspector in the unit could also have compared the reading with the limits on the drawing. The decision alone leaves open who made that comparison and whose judgement the unit used.

Now suppose we want to know what a trainee in the unit can do. Look at the job as it reached the trainee. The form supplies the applicable limits. Who compared the reading with them, and with what help? To find out whether the trainee can select the limits, look for work in which the trainee had to choose among limits on the drawing. Which limits did the trainee use, how did they find them and what help did they have?

Here the form leaves comparison open and supplies the choice of limits. Assess each ability on work that still calls for it.

#### E.8:5.5 - Keeping addresses and explaining references

**Adding a section.** Under a pattern such as `A.2`, headings progress by one level from `## A.2 - …` to `### A.2:2 - …` to `#### A.2:2.1 - …`. When a new explanation is inserted between existing sections `4.1` and `4.2`, an available `4.3` can name the insertion while `4.2` still names its former explanation.

**Kind and force.** The header can declare a pattern Architectural or Definitional. A heading may carry a reminder such as `(informative)` or `(non‑normative)`. For a named predicate, compare `RA‑1 (Locality)` and `RE‑3 (Method gate)`. A predicate such as “every selected interval lies within the declared qualification window” can hold or fail. A requirement to check the predicate addresses the author or reviewer.

**What does this address name?** `STR.Reference:1` returns to the Strategy Architectural Reference. It does not declare a pattern named `STR.Reference`. Similarly, `Engineering.Reference:2.1` returns to a section of the Engineering Suite Reference without declaring a pattern or a framework named `Engineering.Reference`. Once FPF Core is identified, C.39:4.1 is sufficient. Use FPF C.39:4.1 when the document qualifier is needed.

**Which text supplies the remedy?** Quality-term repair lives in the `C.16` characterization nest, even though its neighbouring relations can include relation construction, action invitation, evidence, assurance, source-use assignment, engineering quality bundles, pattern-quality evaluation, or mathematical-lens use.

**Is the reference a basis or an instruction?** “This distinction follows X” cites a basis. “Use X to compare these arrangements” directs an application. Compare the two references below.

- This account distinguishes Work, capability, means and authority following C.32.MWA.PP:4.3. Authority to allocate a task does not by itself supply the capability to perform it.
- When those contributions must be allocated differently, use C.32.MWA.PP:4.3–4.8 to construct and compare complete arrangements. Bring the feasible alternatives and their combined demands back to the present choice.

**How can the opening help someone choose the right pattern?** A revision under §4.2.4 brings the test for a mixed claim into the problem frame.

Old pre-template top:

```text
Start here when the dominant question is API, protocol, SLA, published boundary, or compliance wording.
First output: Claim Register.
Neighboring pattern relations and entry-recognition reclassifications: A.6.B, A.6.C.
```

Repaired Problem-frame recognition signature:

```text
Use this pattern when boundary-facing language - API, protocol, SLO/SLA, compliance clause, or other published boundary description - mixes guidance or check clauses, admissibility gates, duties, and evidence into one sentence or published boundary description.

If missed, runtime behavior, governance, and evidence are treated as one undifferentiated promise.

Do not use this pattern merely because the text mentions an API or boundary description. For an unstable cue, keep the passage or observation that prompted the concern. Use B.5.EA when the participant cannot yet express the distinction needed to continue; use A.16.1 when preserving the cue itself is the first useful publication.

Start with what the reader has to decide. Find the clauses that bear on it. For each, ask what would settle it. Separate a definition, a condition for proceeding, a duty and a report of what happened wherever they require different grounds (A.6.B §4.4). For example, delivering evidence can fulfil a reporting duty while the service itself falls short.

The reader can now tell which claims need checking and where to find their grounds. Keep material dependencies explicit by claim ID or canonical location (A.6.B §6.1). Use a Claim Register when reuse, a decision, audit or citation across presentations requires one.
```

### E.8:6 - Bias-Annotation
Lenses: **Gov**, **Arch**, **Onto/Epist**, **Prag**, **Did**. Scope: **Universal** for the authoring conventions in this pattern.
A recurring form can lead an author to postpone a premise until a lesson or repeat a proof in every application. Give the argument once in the explanation. At each dependent choice, state what can change the decision, direct readers to the argument and show which conditions they must establish afresh.

### E.8:7 - Conformance Checklist

**CC style (canonical).**
Conformance Checklist items are authoring checks: they test whether the pattern guidance has been applied and written correctly in a pattern or companion text that claims conformance. They do not replace `Solution`, do not make the pattern a control form, and do not state deontic obligations about the modeled world.

A CC clause of the form “X SHALL …” is to be read as “In a conforming pattern or companion text, X SHALL …”.

Passing a Conformance Checklist supports the selected conformance claims, not a claim that all anomalies were excluded or that the result answers every receiving use. A.15.11 explains how relevant checks can become an execution aid with an actual occasion, inspectable conditions and a continuation for unresolved items. Preserve the difference between that aid, the method's Solution and inquiry into a concern that the list does not cover.

**Preferred wording for new or edited CC items:** start with an explicit conformance subject (e.g., “Authors …”, “Reviewers …”, “A conforming implementation …”, “A validator …”). If a CC item is enforcing an admissibility predicate, it **SHOULD** cite the predicate’s identifier (from a `Definition:` / `Invariant:` / `Well-formedness constraint:` block) rather than restating the predicate as “X MUST …”.

Follow each offered use from its ordinary entry, including any short working card, to its result and read the applicable criteria together (§4.2.1). Could a sound result for that use be rejected because a different use needs an extra fact? Name the claim that calls for that fact. A rule can be ready for use before there is a particular occurrence to record.

For boundary/interface/protocol/declaration patterns, prefer A.6.B-scoped claim IDs (L/A/D/E) or cite an existing Claim Register (A.6.B:7) instead of restating mixed prose.

| ID | Requirement | Purpose |
|----|-------------|---------|
| **CC-SG.0 (Heading discipline).** | Pattern and subsection headings **SHALL** follow **H-1 … H-9** (FullId prefix, reserved punctuation, heading levels, ellipsis discipline). The Footer marker **SHALL** follow **H-9**. | Makes chunks self-contained and reduces ambiguity between author elision and retrieval truncation. |
| **CC-SG.1** | Every new pattern **SHALL** follow the section order defined in the Canonical Template (Title block -> … -> Footer marker). | Guarantees structural comparability. |
| **CC-SG.1a (Initial pattern draft shape).** | The first non-empty authored version of a pattern **SHALL** use the canonical section frame (Title block -> Footer marker). Authors **MUST NOT** start from a pre-template opening memo and promise to backfill canonical sections later. | Prevents large late-stage structural rewrites and keeps drafting aligned with `E.8` from the first substantive pass. |
| **CC-SG.2 (Grounding required).** | Every pattern **MUST** work through an application in *Archetypal Grounding* (E.7, §4.2.1.3). Keep examples out of *Solution*. Set the illustrations aside. Show how readers can make and justify each choice across the claimed range from the stated preparation, *Solution* and its accessible sources. Then check which step each illustration helps them take. | The application shows how to use the rule. Readers can recover what warrants the rule beyond that application. |
| **CC-SG.3** | The *Bias-Annotation* section **SHALL** state the material result of the five-lens examination under E.5.4, including any justified weighting or scope limitation. For an intended use in another discipline, give or refer to the grounds for applying the rule there. | Lets the recipient decide which conclusion holds in their practice. |
| **CC-SG.4** | Deontic normative sentences **MUST** use only RFC-style keywords (see **H-8**); RFC keywords **MUST NOT** appear inside `Definition:`/`Invariant:`/`Well-formedness constraint:` blocks. When enforceable, admissibility/validity predicates **SHOULD** be referenced by id from the Conformance Checklist (rather than duplicated as “X MUST …”). Informal deontic verbs are prohibited in normative clauses. | Prevents ambiguity between obligation language and model validity; improves auditability. |
| **CC-SG.5** | Pattern prose **SHOULD** demonstrate adherence to Style Principles **S-0 … S-19**; reviewers are empowered to request revision when clarity or didactic quality suffers. | Embeds common narrative voice without rigid policing. |
| **CC-SG.6 (SoTA-Echo required).** | Every pattern **SHALL** include a **SoTA-Echoing** section. It names the practice question and either gives the smallest adequate best-known comparison or states the source gap. Architectural patterns **SHALL** use the full comparison contract below. A definitional pattern can give a shorter comparison. It still names the ambiguity or terminology question and the serious default, gives the grounds for the selected answer’s place on the front and shows where the pattern changes. Internal coherence, official status, or a current edition is not a substitute. | Keeps source use tied to the pattern's working problem and prevents an empty mandatory section from becoming a prestige shelf. |
| **CC-SG.7 (Current-best, by-value SoTA).** | Every positive SoTA use **SHALL** state the `practiceQuestion`, `bestKnownLine`, `seriousAlternativeOrDefault`, `defectOvercome`, `patternMutation`, `sourceRolesAndLimits`, and `reopenCondition` in ordinary readable prose. Compare the serious answers at comparable application effort, show what supports membership of the selected line on the current front (§11), explain any further choice among the qualifying alternatives, and mark each material move adopt, adapt, or reject with its receiving locus. | Makes the best-known-line judgement and its practical consequence independently replayable. |
| **CC-SG.7a (Typed source roles; no currentness laundering).** | Authors **MUST** distinguish best-known-line candidates, serious current rivals, failure or counterexample evidence, official or popular comparators, lineage-only sources, and identity/currentness-only sources. Official, popular, maintained, canonical, highly cited, recent, or academically praised status supplies no positive evidence of SoTA rank. These are roles in one comparison, not permanent source classes: an official or widely used source may be the best-known-line candidate only when its substantive answer has grounds for inclusion independent of that status. Keep lineage-only and identity/currentness-only roles outside the pattern body; keep an official or popular default as comparator only when its named defect is necessary and changes a governed locus. If no adequate best-known comparison is available, state the gap instead of substituting a catalogue page, standard, or fresh paper. | Prevents source identity, prestige, prevalence, and freshness evidence from masquerading as the current best answer without excluding a source whose answer qualifies alongside others. |
| **CC-SG.8 (Actual cross-local or plane relation).** | When SoTA-Echoing uses an obtaining semantic Bridge, it **MUST** identify the two exact F.17 local senses, the F.9 relation, and a separate bounded-use claim; `CL` remains optional evidence shorthand. A ReferencePlane use cites its applicable plane relation. Any penalty cites a named current policy and its applicability; none follows from context, plane, Bridge, or `CL` alone. | Safe, auditable reuse without fictitious relations or automatic penalties. |
| **CC-SG.9 (Lexical hygiene).** | Authors **MUST** state what a mapping relates and which rule governs it. When a reader will apply the mapping to a job, show how to identify its participants there and check the relation the inference needs (§4.2.1.1). Ordinary mathematical mappings remain available; use a specialized `Map` or F.9 `Bridge` only when its defining conditions apply. | Preserves relation meaning without replacing a mathematical mapping by a semantic Bridge. |
| **CC-SG.10 (No keyword soup).** | `SoTA-Echoing` entries **MUST** state complete claims. Labels, bullets, and table cells may structure those claims but **MUST NOT** replace the practice question, selected answer, comparison, and pattern consequence with a noun catalogue. | Keeps source structure readable without forcing artificial sentence form on labels or values. |
| **CC-SG.11 (Anti-patterns).** | Every pattern **SHALL** include a **Common Anti-Patterns and How to Avoid Them** section grounded in observed misuse, a text-invited misreading by a plausible intended reader, or an ordinary non-use boundary that changes application. An already established boundary may be referenced. Apply `F.19` to the proposed contrast; neither an invented error nor a placeholder saying no anti-pattern applies supplies a useful case. | Makes relevant misuse and application boundaries recoverable without inventing an opponent or repeating a warning solely to fill the section. |
| **CC-SG.12 (Boundary claim discipline).** | If boundary-facing prose mixes the logical jobs identified by A.6.B, authors **MUST** separate and classify the claims and preserve material dependencies by claim ID or canonical location. A clear local claim may remain ordinary prose; add a Claim Register or separate publication form only when reuse, decision, audit or cross-face citation needs it. | Keeps definitions, admissibility, deontics and evidenced results distinct while retaining ordinary use. |
| **CC-SG.13 (Didactic sufficiency).** | New patterns and substantial revisions **MUST** be usable from the publication and its available sources (§4.2.1.1). For a new named family, profile, specialization or substantive borrowing, identify the governing contribution or give its kind and reference by value. Show how the relation changes the reader’s judgement on this subject and what warrants it. Demonstrate the changed use where the existing grounding leaves it unclear. Explain a difference between ordinary and FPF wording when it affects interpretation. | Readers can make the promised choice without private project notes or an invented missing step. |
| **CC-SG.14 (Controlled prose, not free shorthand).** | FPF-governed prose **SHALL NOT** rely on bare relation words or planning shorthand whose relation or cited-pattern contribution is left implicit (e.g., bare “species”, “branch”, “flow”, or API-like “input/output” language). When that relation matters, authors **MUST** name it—for example, `specialization of … with delta …`, `profile projecting … for use …`, or `overlay over …`. When a neighboring pattern supplies a definition, constraint, test, method, or lookup needed by the sentence, state that concrete contribution and cite its id. | Keeps pattern prose precise and self-identifying without inventing a universal locator relation. |
| **CC-SG.15 (Package-form and relation-word discipline).** | When a pattern names a package form or a relation within a family (`primary carrier`, `specialization`, `profile`, `overlay`, `family`, `bundle`, `cluster`, `suite`, `pack`, `kit`, `record`, `umbrella`), the chosen word **MUST** match the intended ontology and **MUST NOT** be swapped for stylistic variety or left to implication. Any cited neighboring pattern **MUST** be accompanied by its concrete contribution. | Prevents semantic blur while keeping family, membership, projection, and related-pattern relations auditable. |
| **CC-SG.16 (Intended-reader discipline).** | Every pattern section **MUST** remain user-facing. Architectural reasons that explain or change the user's Method choice, combination, adaptation, or use belong in the public account. Current development and review history belongs in its companion carrier. A Part E pattern may govern authoring, review, evaluation, entry, or publication; its body teaches that work rather than narrating development of the same pattern version. | Keeps the usable explanation and its reasons together. |
| **CC-SG.16a (Referent-index discipline in pattern prose).** | Pattern sections **MUST** keep design-time, run-time and normative-publication referents distinct when they change the claim. Truth conditions **MUST** concern the declared subject and use; authoring, review or publication can themselves be that subject. Keep this edition's drafting, review and landing history under §4.2.3, separately from reusable rules and use-changing reasons. | Prevents development history from replacing user guidance without excluding authoring practice. |
| **CC-SG.16b (Quality or projection carrier separation).** | Pattern text **MUST NOT** report development, review, evaluation, projection, assembly, or landing evidence as practitioner guidance. Keep those facts in their own carriers unless that work is the pattern's declared `EntityOfConcern`, or rewrite the supported result as the user's action or boundary. | Prevents package evidence from masquerading as pattern content. |
| **CC-SG.17 (Recognition text and assurance text).** | A canonical pattern **MUST** expose recognition text before its heavier assurance text, and the latter **MUST NOT** silently change the recognized claim. The recognition text states the working situation, first move, payoff, grounded non-use boundary, and primary `EntityOfConcern` in plain user-facing terms; the assurance text supplies the typed detail and checks needed for the same claim. A claimed universal or transdisciplinary reach **MUST** have grounds covering its stated uses. Authors **MUST** show how the method and its grounds follow from the explanation, its available sources and the stated preparation without the illustrations (E.7:4.1). Show the relevant differences where a receiving use depends on them. | Keeps the first reading usable while preserving assurance depth. |
| **CC-SG.17a (Problem-frame recognition signature and E.11 boundary).** | Authors **SHOULD** put the working situation, primary governed object or claim, first move, payoff, and ordinary non-use boundary in `Problem frame` rather than in a separate navigation block. Add entry-disambiguation cues only for a problem finding the right pattern under `E.11`; keep expanded cases with E.11's bounded-comparison explanation. Local `Start here`, `First output`, or neighbouring-pattern blocks **SHOULD NOT** replace `Problem frame` and `Solution`. | Keeps recognition in the canonical pattern frame without turning it into a navigation catalogue. |
| **CC-SG.17b (Epistemic precision repair preserves action guidance).** | A `C.2.P` repair **MUST** preserve the first admissible action-guiding move or name the neighbouring pattern that now carries it. Plain or didactic wording maps back to the governed Tech reading when it carries an FPF-governed claim or use boundary; otherwise engaging ordinary prose remains admissible. A type-correct rewrite that leaves the reader's move unrecoverable is still under-authored. | Prevents precision repair from making guidance inert. |
| **CC-SG.17c (Action-changing expectations and return).** | Authors of method guidance **SHOULD** show in `Solution` what the practitioner can expect, how to establish what the operation depends on and when to reconsider it, including a way to continue when a premise fails or stays unknown, or to retain or pursue a consequential concern the listed checks leave open. Adequate direct use may stop without extra inquiry; no generic monitoring section is required. | Connects method execution with its receiving use without treating conformance as comprehensive adequacy. |
| **CC-SG.17d (Reader preparation and sufficient connected reading).** | Authors **MUST** preserve the content required for the pattern's declared uses in the publication and its available suppliers, while qualifying a compact reading by its intended use and preparation. A condition that changes the current action **MUST** be available before that action; a needed fuller explanation **MUST** have a usable return. Apply §4.2.1.1 without imposing full reading, a fixed length or parallel audience versions. | Separates sufficient content from the amount read on one occasion; a capable reader's invention cannot backfill a missing explanation. |
| **CC-SG.18 (Precision before relaxation).** | Every changed FPF-governed natural span **MUST** pass the current `F.19` connected reading before a Plain, didactic, or coarsened rendering is accepted. If a head, qualifier, relation, or admissible-use boundary remains unresolved, the author **MUST** take the applicable `E.10`, `E.10.ARCH`, or subject-pattern route and keep the recovered reading available. `E.8` adds no rival sentence algorithm. | Keeps simplified prose precise without duplicating the shared language method. |
| **CC-SG.18a (Semio-Echoing auxiliary placement).** | `Semio-Echoing` or comparable material **MUST** remain auxiliary to the pattern's positive `EntityOfConcern`, first move, result, and boundary. Add it only for a grounded wording-use overread that affects the reader’s understanding, judgement or action (§4.2.4), route any unresolved claim to the subject pattern that governs it, and omit a generic counterreading catalogue or row-atomic conformance form. | Prevents a guard inventory from replacing constructive method guidance. |
| **CC-SG.18b (Positive subject content and precision-restoration profile control).** | A conforming pattern's first substantive `Problem frame` and `Solution` content **MUST** state its positive `EntityOfConcern`, first useful move, practical delta, and the boundary on the reader’s judgement or action. Apply `F.19` as the common precise-language pass and cite a neighboring pattern only for its concrete contribution. Ordinary PatternID use remains ordinary. Keep current development, review, quality, and projection evidence outside practitioner prose; publish the subject's architecture and use-changing reasons under `E.8:4.2.3`. | Keeps precision restoration auxiliary to the pattern's own work. |
| **CC-SG.18c (Kind-preserving wording repair).** | After words or syntax change, authors **MUST** apply `F.19` to the changed passage and follow any affected reasoning through the uses that depend on it. For a method return to the task the reader was given. What can the reader now work out and justify from the available materials, stated preparation and agreed help (§4.2.1.1)? The pattern's `EntityOfConcern`, practitioner judgement or action, first result, and boundary must remain recoverable, and every live kind, relation, use, scope, and action-changing detail must pass the shared kind/loss comparison or an accepted change decision. No per-facet form or authoring ledger is required. | Prevents wording cleanup from becoming ontology or use drift. |
| **CC-SG.19 (Use-value carry-through in material revisions).** | For a materially changed edition, authors **MUST** apply `E.8:4.1.2` once to the actual predecessor and candidate: preserve or deliberately replace useful action, result, boundary, and effort; give candidate-only use an accepted basis; keep positive guidance before optional assurance; and repair every determinate discovery cue and direct consumer of a changed interface. Each changed natural span, including a list, **MUST** pass the connected `F.19` reading. A clean comparison requires no card, score, or row per idea or list member. | Makes source preservation and plain-language repair executable without a per-idea ledger or second enumeration algorithm. |
| **CC-SG.19a (Distinctness is not worth).** | Under `E.8:4.1.3`, a difference in what readers can establish, justify or do **MUST NOT** by itself justify keeping or merging a contribution. The changed action, result, boundary, or saved reconstruction **MUST** also be warranted and useful for the declared reader, use, and scope under the applicable domain, evidence, currentness, affordability, and architecture checks. A distinct but wrong, stale, unsafe, unsupported, incompatible, or needlessly burdensome contribution is repaired, rejected, or left as an explicit gap. | Prevents a specificity test from preserving harmful novelty while keeping ordinary comparison proportionate. |
| **CC-SG.20 (Publication-token use discipline).** | Authors and publication tooling **MUST** apply H-10's seven-class inventory. A `PatternRef` **MUST** use a PatternID whose surrounding text identifies the framework and **MUST** resolve in the publication being checked to one complete addressable body; a reference selecting the body published in one edition **MUST** also name that edition. Authors **MUST** keep `PlannedCatalogEntry` mentions explicitly future-facing, preserve complete `SectionRef` and declared local or alias scope, use `<base>.*` for family selectors, and keep `NonReferenceToken` explicitly non-referential. A checker **MAY** verify and report these facts but **MUST NOT** decide pattern identity, status, or authority. | Lets people and deterministic tooling resolve the same token without treating identifier shape or current position as pattern meaning, inventing missing semantics, or hiding failed references. |
| **CC-SG.20a (Part publication boundary).** | An assembled FPF publication **MUST** satisfy H-11 for every compact ToC Part label and corresponding body Part heading, including blank table/label separation and exact ASCII-separator/title agreement; it **MUST NOT** add an empty compact table merely for a reserved body Part. | Keeps Part boundaries portable across readers and Markdown/RAG parsers without duplicating the structural Part view. |

### E.8:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Why it fails | How to avoid / repair |
|-------------|---------|------------------------------|-----------------------|
| **Template cargo-culting** | Headings exist, but the section is fragments, decorative bullets, or a table with no governing claim. | Satisfies Uniformity but loses Readability and Didactic Primacy. | State the governing claim and its practical consequence in ordinary prose; introduce a list or table only when that structure improves the reader's work, and apply `F.19` to its contribution and load. |
| **Un-grounded abstractions** | The reader can repeat the rule but cannot recover which participants, relation and conditions warrant its use. | Breaks teachability and makes misuse likely. | When an attempted instance helps expose the missing connection, trace what made the step work. Explain why that relation holds across the declared range or state the supported range and the unresolved use in Problem, Forces and Solution (§4.2.1.3). Do not promote incidental case features into general conditions. |
| **SoTA name-dropping** | SoTA-Echoing lists sources or adopt/adapt/reject labels but never names the practice question, serious alternative, defect overcome, or changed pattern locus. | The reader cannot recover why the selected line is best for this question or what changed in practice. | Supply the complete compact comparison from CC-SG.7, or state the source gap. |
| **Currentness laundering** | An official registry entry, publication date, maintained status, latest release, citation count, or widespread default is verified and then reported as evidence that the source is SoTA. | The check establishes source identity, availability, or currentness, not the best-known answer or its advantage over a serious alternative. | Give the status check only the role it supports. If the source also offers a solution, compare it with the serious alternatives on what each delivers (§11). Establish whether the solution belongs on the front or say what still prevents a decision. What does the comparison change in the pattern? |
| **Incidental tool-bound normativity** | A rule about an abstract subject requires an unrelated vendor tool, file format or execution command. | Introduces an implementation dependency into the concept. | Move that machinery to Tooling/project profiles. Retain exact syntax only when the rule governs that publication form, protocol or grammar and names its edition/use boundary under E.5.1. |
| **Hidden trade-offs** | A material cost or limitation is omitted from Consequences. | Hides information needed to judge adoption or applicability. | State the decision-relevant cost or limitation and a mitigation when available. Consequences may state only gains when no such cost or limitation is known. |
| **Skeleton-only pattern** | The template is present, but the pattern gives only a compressed definition and scenario labels. | The reader lacks the grounds to proceed in the situation the pattern addresses. | Work through the intended use from the reader’s starting material. Supply the missing distinction, inference or method of making a choice. Point to a neighbouring contribution if it already gives the reader that ground. |
| **PatternID read as definition or order** | A numeric or mnemonic segment is treated as the pattern's meaning, title, current position, dependency, Method relation, or semantic parent. | The address becomes a hidden claim and ordinary reordering threatens reference continuity. | Use the PatternID only as an address together with surrounding text that identifies the framework. Show title and current position separately, state relations directly, and use the applicable product-authoring rule to decide continuity across editions. |
| **Project-context leakage** | A reader needs architecture memos or planning notes to understand the pattern. | The publication leaves essential reasoning in material the reader cannot obtain. | Restore the premise or decision those notes supplied to the accessible explanation. If a worked account in the notes is what makes that decision intelligible, carry its relevant reasoning into the pattern. |
| **Repeated content, reference, and architecture boilerplate leakage** | The body repeats a guard, definition, reference, or placement rationale without adding a local action, case, evidence value, or recognition need. | Repetition hides the positive `Solution` and turns the pattern into an architecture note. | Cite the existing source or use the proper discovery or architecture carrier; keep one local boundary only when it changes use. |
| **Quality-carrier leakage** | The pattern body reports development, review, projection, assembly, or landing evidence as if it were practitioner guidance. | The reader sees why the text was processed rather than what to do. | Keep the evidence in its own carrier and retain only the user action or boundary that it supports. |
| **Apparatus overwrap** | Process, status, role, carrier, or quality language displaces the pattern's object and move, or a polished caveat introduces an unsupported relation. | The prose can be true and still force the reader to solve the wrong problem. | Apply the connected `F.19` reading, return the positive practitioner path, and route only an unresolved FPF value to the pattern that governs it. |
| **Unresolved wording kept as local style doctrine** | `E.8` locally restates generic-head, qualifier, comparison, or implicit-relation rules instead of resolving the sentence. | The authoring pattern grows a rival precision-restoration algorithm and encourages checklist prose. | Apply the connected `F.19` reading; use `E.10` only as a cue or route, and take an unresolved FPF kind, relation, comparison, or admissible-use question to its governing pattern. |
| **Package-form and neighboring-relation drift** | Package-form words are varied for style or used without their declared relation. | The reader cannot recover membership, projection, navigation, or another relation. | Use the matching term from `E.8:4.2.2`, state the relation, and name any cited content's concrete contribution. |
| **Intended-reader leakage** | Pattern sections narrate the current draft's promotion, freeze, review, or safest landing form. | The reader must reconstruct development history to find the Method and its reasons. | Keep that history in companion records; explain the user's Methods, costs, alternatives, boundaries, and use-changing architectural reasons in the public account. |
| **Editorial/development self-instruction leak** | The pattern starts saying things like `this draft should …`, `later authoring will …`, or `that is the opening this draft must hold`. | The text stops addressing the working reader and starts narrating the current editorial or drafting process. | Move the sentence to the authored-slice carrier or handoff, or rewrite it as one user-facing claim about the primary `EntityOfConcern`, boundary, or practical consequence. |
| **Intended-reader-clean but pragmatically foggy** | The pattern addresses the right reader, but the first reading still hides the working situation, payoff, governed object, or first move. | Correct audience alone does not make the guidance usable. | Put the working question and first useful move earlier, gloss necessary technical terms, and supply the explanation the reader needs. Add or move a worked case when its specific contribution resolves the difficulty; connect explanatory `SoTA-Echoing` to the guidance it changes. |
| **Hybrid audience blob** | One main narrative tries to serve engineers, managers, auditors, architects, and researchers at once with no primary working reader or concern. | The wording accommodates all the audiences without telling any reader which concern governs the first passage. | Identify who needs to do what and which contributions the promised work needs together. Preserve the grounds for any joint decision. Give role-specific guidance where each reader can act separately. |

### E.8:9 - Consequences

| Benefits | Trade‑offs / Mitigations |
|----------|-------------------------|
| **Predictable structure** – the same named sections locate the problem frame, forces, and criteria. | Limits author freedom in macro layout; mitigated by flexibility inside the Solution subsection. |
| **Cohesive voice** – S‑principles give authors common guidance for explaining their contributions. | Reviewers must judge readability as well as semantics; the checklist identifies recurring conformance questions. |
| **Grounded explanation** – The reasoning in Solution and the grounding chosen under E.7 connect the rule to its application. | Patterns may become slightly longer; retain only material that improves comprehension or use. |

### E.8:10 - Architectural Rationale
The common structure and style principles serve:

* **P‑1 Cognitive Elegance** – uniform, minimal surprises.
* **P‑2 Didactic Primacy** — narrative flow and grounding in the kinds and relations the reader’s work requires.
* Guard-Rails 1 & 2 — abstract definitions remain portable; the heading grammar keeps the exact syntax needed for its own conformance conditions, and expressions retain E.5.2 interpretation and mapping.

A unified template supplies a local address. Within the identified framework a chunk containing `A.2:<n> - Bias‑Annotation` remains self‑identifying even when parent headings are missing, and the required footer marker tells the reader whether the pattern’s end is present. An excerpt can include that end and still omit material needed for the task.

The ASCII space-hyphen-space separator in H-2 keeps heading entry inexpensive: authors can type it directly on ordinary keyboards, and readers can reuse the same characters in search and plain-text tools. Typographic dash variants require an extra input or conversion step while adding no information to the boundary between an identifier and its title. Where a prose dash is useful, `--` is a keyboard-accessible option; the identifier/title separator remains the one shown in `<FullId> - <Title>`.

The **Conformance Checklist** groups the criteria for judging a pattern that claims conformance.

### E.8:11 - SoTA-Echoing *(normative; typed comparison to contemporary best-known practice)*

**Canonical definition and contract.** For a named practice question, the **state of the art (SoTA)** is the current [Pareto front](../09-part-c---kernel-extension-specifications/34-c-18---open-ended-search-archive-and-front-stewardship.md#c1844---front-and-archive-are-different-returns) of the defensible solutions known for that use. Several ways of doing the work may qualify together. F.1 helps find the sources. E.21 assesses the pattern. This section governs the SoTA comparison.

**What exactly would a practitioner choose?** Recover the problem, conditions of use, date and available means. Would the practitioner choose a method, a design, a principle for excluding designs or a rule for switching methods? Compare answers to that question. A paper may supply several answers. An answer may depend on contributions from several sources. Find what the practitioner could actually achieve with each answer, including what has to be committed before later information arrives. Use a combination of results and costs that one such choice can deliver together. For a proposal to combine the strengths of different methods, explain how to obtain the combination and include its costs.

What must a solution achieve to qualify? Trace each limit to the task, the means available or an applicable rule or agreement. If a solution misses someone’s preferred target, does that exclude it or affect how they would rank it? Which characteristics matter among eligible answers, on what scales and in which direction? Include the effort of applying the answer. If a standard is binding, its requirements can change eligibility. Its official status gives an eligible solution no advantage in rank.

**How can an answer qualify?** Look for an eligible rival at least as good on every characteristic and better on at least one. Such a rival dominates it. An eligible answer belongs on the front when no eligible rival dominates it. Beating the usual practice establishes one comparison. Where else has someone overcome the limitation that remains? What did they give up? Establish which alternatives could change the conclusion (F.1 §4.2). For each rival, what could rule out its dominance? First check eligibility. For an eligible rival, look for a characteristic on which the rival fails to do at least as well. It may do worse, or the two results may be incomparable under the agreed rule even with complete evidence (A.19.CPM §4). A tie on every scale also rules out dominance. For missing evidence, use the joint comparison below. A bound that holds for a whole family can do this at once. Check what the collection could omit. Start from the result required of a solution. Who else can produce it, perhaps by changing the division of work or combining existing methods? Return to the grounds for each exclusion. Did it rule out the whole family or just one way of doing the work? If the inquiry covers only a particular collection, limit the conclusion to that collection. To claim the entire front, establish that each member qualifies and that every other solution in scope is ineligible or dominated. Keep solutions distinct when they attain the same values and the difference matters in later work.

A gain on one characteristic and a loss on another can leave both answers on the front. To recommend one, explain whose needs or priorities settle the trade-off. If the evidence is incomplete, compare the [joint possibilities](../09-part-c---kernel-extension-specifications/34-c-18---open-ended-search-archive-and-front-stewardship.md#c1844---front-and-archive-are-different-returns) consistent with it. Check that at least one joint account fits. For a firm place on the front, the answer has to qualify in every such account. Where the verdict varies, identify which comparison remains open and what would settle it. A recent report can reveal a promising method while still leaving its cost uncertain.

**Has the front advanced?** Hold the problem, resources and comparison fixed. What previously unattainable combination can practitioners now obtain? Show how one solution can deliver it, establish its place on the new front and rule out any earlier eligible solution at least as good on every scale. This establishes a gain there. To claim that all former opportunities survive, also find a way to retain or improve each one. A method that matches an existing point on the front may offer another way to achieve it. To claim a new advantage, name the additional benefit, when it matters and what the revised comparison establishes. The front of attainable values on the old scales may be unchanged. A newly discovered limitation, better evidence or a change in conditions can also change the front we report. Say which occurred and reconsider the affected choices. Use C.18 §4.4.1 to reuse comparisons where their grounds still hold.

A `SoTA-Echoing` section earns its place by explaining why to choose, change or limit a contribution to the pattern (§11, `patternMutation`). A source can settle a choice about how to teach the step. In that case, say what a reader needs to understand and why the proposed explanation helps. Distinguish this from a change to the method being taught.

**An original answer can be the selected line.** A `bestKnownLine` may be an original semantic or methodological synthesis developed in FPF or a DPF. It need not occur whole in an external publication. State the unresolved problem, the limitation of the serious alternatives, the new distinction or constructive move, and the useful consequence it makes possible.

Support that consequence at the scope claimed, with its cost, limits and reopening condition. Originality permits consideration; comparison supports selection.

For example, a new connection can show why two people can use the same result independently. Trace each use to what the recipient needs from the result. Try moving one person’s deadline to a point before the result can arrive, or vary another condition of that use until the result no longer serves that person. Check whether the other person can still obtain and use the result in time and on the same grounds. Try the reverse dependence too. For a claim across a range of changes, establish this for each direction and all changes covered, including any shared demands that can arise together. Work through the change and compare what readers could establish from the best available alternative.

A conceptual construction or conditional derivation can support that bounded result; empirical effectiveness or practitioner learning requires its own evidence. Neither an external publication with the same answer nor a publication date later than all rivals is required. One such gain establishes no ranking of the entire framework.

**Source roles in plain wording.** Classify each retained source by what it can do for the question:

- a **best-known-line candidate** supplies or critically synthesizes an answer with a defensible claim to a place on the front;
- a **serious current rival** supplies another answer that could change the selection;
- **failure or counterexample evidence** shows where an answer breaks or does not transfer;
- an **official or popular comparator** exposes a default worth comparing but gains no rank from authority or adoption;
- **lineage only** explains history without supporting the current selection; and
- **identity/currentness only** identifies a source, edition, date, or maintenance state without supporting its truth, adequacy, or rank.

Only the best-known line, serious rivals, failure evidence, and a necessary explicit comparator belong in `SoTA-Echoing`. A single source can serve different roles on different questions. An official standard, widely used practice, or university-endorsed line can be the best-known-line candidate on the merits of its proposed solution. A recent report may be worth examining first. Judge the practice on what it achieves under the relevant conditions. A binding requirement can affect eligibility. Check what the requirement covers.

Lineage-only and identity/currentness-only material stays in source records, notes, or evidence carriers outside the pattern body. An official or popular default stays as comparator only when its precise defect is needed to explain the selected answer and changes a governed pattern locus.

**Positive comparison contract.** Every positive SoTA use states, in readable prose or one compact table:

1. `practiceQuestion` — the exact working question;
2. `bestKnownLine` — the solution or solutions that qualify on the current front for this use, with grounds for any further selection,
3. `seriousAlternativeOrDefault` — which rivals or defaults could change the answer, what the comparison covers and how it rules out dominance,
4. `defectOvercome` — the defect, limit or trade-off the selection addresses and how it affects the practitioner’s judgement or action;
5. `patternMutation` — the exact Solution, boundary, case, check, relation, evidence, stop, or reopen locus affected and the choice the comparison warrants there;
6. `sourceRolesAndLimits` — the exact source edition or stable locator, why it has this comparison role, and what it does not establish; source identity supports replay, not rank; and
7. `reopenCondition` — the smallest new evidence, rival, failure, or use change that would require comparison again.

For each material source use, name the claim, distinction or method being considered and mark its disposition `adopt`, `adapt`, or `reject`. Distinguish those uses from any newly constructed move. The origin of the selected answer and the disposition of its sources are different questions: an original answer can retain a source's premise, adapt its method and reject its proposed generalization.

For a proposed improvement, explain which limitation it overcomes at comparable application effort and what it costs elsewhere. For a retained or selected line, show why it belongs on the front for this use and explain any trade-off accepted. If you claim the whole front, account for exclusions as well as for the answers you retain (C.18 §4.4). More sources, a later date, a wider deployment, institutional praise, or a longer review cannot replace that comparison.

**Source gaps and the lightest sufficient evidence.** If the sources leave a gap, identify the rival, counterexample or support still needed. If the comparison is decisive only for a narrower purpose, state what qualifies there and what remains open elsewhere. Do not fill the section with a current standard or recent paper. Use `F.1` for a sufficient question-relative cut and its SoTA-specific role branch. Use `F.0.2` only when the conclusion needs cross-source synthesis. Use a broader `G.2` pack only when repeated refresh or a wider claim justifies that cost.

**Evidence and relation discipline.** Reuse an existing `G.2` pack's exact ClaimSheet, corpus-ledger, Bridge rows, and source roles instead of forking a second narrative. Inherit non-conflicting comparison content from an accepted `DRR` and its source materials while keeping the `DRR` as the decision and placement record.

For an obtaining semantic Bridge, identify the two exact `F.17` local senses, the `F.9` relation, and a separate bounded-use claim; otherwise leave that relation unasserted. Keep numeric comparison under its applicable ComparatorSet or CG-Spec without hidden scalarization.

**Writing guidance.** Lead each row with the practice question and practical choice. Name the selected line and serious alternative, state the defect and pattern change, then give source roles, limits, and reopen condition. Complete sentences are preferred to tag lists. External terminology or tooling stays out unless the comparison itself needs it.

#### E.8:11.1 - SoTA alignment for this pattern (E.8 self-echo)

**What do these comparisons establish?** Take the choice of a way to test a claim about the current front. Billy Vaughn Koen, *Discussion of the Method* (2003, pp. 42–43, 46–48, 57–58), distinguishes the heuristics an engineer has from the state of the art and discusses how engineers choose heuristics. We adopt the need to examine the practice available at the time of the choice. The comparison on several scales in §11 is an FPF construction (A.19.CPM §4, C.18 §4.4).

For a finite set of eligible answers with settled comparisons, we want to retain every undominated answer and exclude every dominated one. How far will a comparison with one eligible benchmark take us?

* Reject only answers the benchmark dominates. Every rejection is justified, so every undominated answer survives. Two survivors may still differ enough for one to dominate the other.
* Start again and keep only answers that dominate the benchmark. This can discard an undominated answer that offers a different advantage at a cost. It can also keep an answer dominated by another survivor.

Both shortcuts can retain a dominated answer for the same reason. Suppose a first improvement dominates the benchmark and a second dominates the first. Under the same transitive comparisons the second dominates the benchmark too. Both improvements pass either test against the benchmark. With the rule in §11 each rejected answer has a dominating rival and every retained answer has been shown to have none. Comparing every pair would give the same result. To check a single proposed member, we can often stop sooner. One dominating rival settles a rejection. To establish membership, rule out dominance by each rival. There is no need to rank the rivals against one another.

The result covers the set compared. An eligible answer missing from a collection may itself belong on the front or may displace an apparent winner. Reopen the comparison when the question, available solutions, effort or evidence changes.

The rows below explain choices among the approaches named in each row. They give the limits of the sources and the places where the argument changes the pattern. They leave open whether a further teaching or writing method could achieve the same result with less effort.

| Practice question | Proposed practice | Serious alternative or default | Defect overcome and pattern mutation | Source roles and limits | Reopen condition |
| --- | --- | --- | --- | --- | --- |
| How should a pattern text remain teachable while retaining a stable reusable shape? | Iba's practitioner pattern-writing line is the best-known candidate here. Start from a recurring problem, forces, a usable solution, illustration, and consequences, then make the sequence readable as a whole. | A form-only template that rewards headings and compressed bullets is the serious default. | The default can be structurally complete yet unusable. **Adapt:** `E.8:4.1`, Archetypal Grounding, recognition text, and `CC-SG.2/13/17` require the reader to be able to recognise and justify a first action from the explanation. Work through an application that helps the reader follow the reasoning (E.7 §4). | Takashi Iba, *How to Write Patterns: A Practical Guide for Creating a Pattern Language on Human Actions* (PLoP 2021), supplies practitioner writing guidance, not FPF ontology or evidence that one skeleton fits every pattern. E.8's extra checks and typed boundaries are FPF-local adaptations. | Reopen if a stronger current pattern-writing comparison shows a lower-effort form that preserves the same recognition, action, grounding, and consequence value. |
| What evidence should distinguish pattern validation from a favorable review or folklore count? | Riehle, Harutyunyan, and Barcomb's 2025 handbook method is the best-known candidate for the bounded pattern-discovery and validation question because it makes claims, research methods, cases, and evidence limits explicit. | Ad hoc expert approval and the rule of three are the serious defaults. | The defaults hide what was tested and overstate a small positive history. **Adapt:** E.8 separates a canonical seed from maturity, requires worked grounding and explicit evidence use, and routes quality claims to independent `E.21` results; **reject** a universal research programme for every small pattern. | Riehle, Harutyunyan, and Barcomb, [*Pattern Discovery and Validation Using Scientific Research Methods*](https://doi.org/10.1007/978-3-662-70810-1_6) (2025), supplies a rigorous validation branch but does not validate E.8. It is neither an admission decision nor a universal minimum case count. | Reopen if stronger current validation practice changes the evidence needed for a maturity claim or demonstrates a cheaper method with equivalent limits and replayability. |
| When does a narrower or domain-specific contribution deserve a separate pattern or framework boundary? | Combine evidence of a difference in use with the 2022 systematic comparison of product-line scoping approaches. Compare use in the same situation, reusable contribution, what the family promises, organisational conditions, evidence and maintenance. | Label-only specificity and a full software-product-line process are the serious alternatives. | A label can mint empty specialization, while the full process adds software-specific machinery before value is known. **Adapt:** `E.8:4.1.3` tests the same situation at comparable effort and routes a material family change to `E.4.DPF.DA`; **reject** feature ontology and action change as sufficient proof of worth. | Marchezan de Paula et al., [*Software product line scoping: A systematic literature review*](https://doi.org/10.1016/j.jss.2021.111189) (2022), is the scoping synthesis; Riehle et al. (2025) supplies actual-use pressure; Chuprina et al., [*Towards an Approach to Pattern-based Domain-Specific Requirements Engineering*](https://arxiv.org/abs/2404.17338) (2024), is bounded proof-of-concept evidence, not a universal grammar. | Reopen if current scoping or pattern-validation evidence changes the action test, the family-boundary variables, or the evidence needed for warranted retention. |
| How much explanation should a prepared or less-prepared reader receive for one use? | Preparation-sensitive assistance for human learning, combined with use-bounded access to a complete account. For AI work, selective loading is a current engineering option whose adequacy must be checked for the actual task. | A short problem–solution pair for every reader, or requiring every reader to consume the complete body. | **Adapt:** §4.2.1.1 develops missing instructions by following required results back to their supplying operations, makes the reusable connection available in the form the audience can use and examines a consequential variation when the commission includes adaptation, and preserves that contribution in a sufficient connected reading. Action-changing conditions stay available before reliance, and successful reconstruction is qualified by its actual inputs. The synthesis is an authoring rule, not a demonstrated universal optimal length. | [Tetzlaff et al., 2025](https://doi.org/10.1016/j.learninstruc.2025.102142) supports preparation-dependent assistance in human instruction, with population and domain limits. [Anthropic, 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) supplies selective-context engineering guidance, not a validation of this rule or a guarantee of lossless compression. Human results are not transferred to AI by analogy alone. | Reopen when a shorter path loses a required relation, a return fails before consequential use, preparation changes, or a tested alternative preserves the same use at lower total burden. |
| When should an example, including a continuing case, shape the explanation? | Choose the required relation and reader operation first; select explicit correspondence and consequential comparison with preparation and task in view. | A familiar running case used for every new question, or replacing that default with compulsory variation. | **Adapt:** §4.2.1.3 makes continuation conditional on its contribution, restores general scope after case-led discovery and tests the promised account rather than case presence. **Reject:** a universal preference for one continuing example or a universal example count. | [The 2025 problem-selection experiments](https://doi.org/10.1016/j.cedpsych.2024.102328) found that ambiguous single examples can reinforce misconceptions even alongside explanations in short factorial-design and h-index lessons. [Cao and Carvalho, 2026](https://doi.org/10.1007/s10648-026-10169-w) found that initial instruction changes the comparison between retrieval and worked examples; varied worked examples did not outperform repeated ones in their artificial-rule tasks. Neither tests a universal running-case policy or AI authorship. This is a bounded authoring synthesis, not a measured learning guarantee. | Reopen when the reader recovers only the story, a necessary relation cannot fit the case, or comparable use shows another arrangement preserves the content with less burden. |
| What work should a question leave to the reader? | Help learners explain a step they can investigate. Compare with a worked explanation on its own. | Turn each gap noticed by an expert into a question for the learner. | **Adapt** the guidance in §4.2.1.2. Work out how to get and use the answer before deciding what to ask. Let the learner attempt an assigned discovery before showing it. | [A review of mathematics learning](https://doi.org/10.1016/j.jmathb.2024.101192) distinguishes immediate gains from more limited evidence for later transfer. [Barbieri et al.](https://doi.org/10.1007/s10648-023-09745-1) found a smaller advantage for worked examples in studies with prompts for self-explanation. That comparison between studies cannot predict the effect of one prompt in a particular passage. | Revisit the choice when readers can answer the question but cannot find the occasion to use the method on their own, or when the prompt displaces needed instruction. |
| How should a title support first selection while retaining a working vocabulary? | Descriptive topic/purpose cues combined with a familiar technical name when the intended audience uses it. | A solution-evoking name alone, or a universal problem-shaped rename. | **Adapt:** §4.1.5 derives the title from the whole working question and Solution, compares neighbors, and preserves an open first choice and expert finding. A sufficient title is retained. | [W3C headings and labels guidance](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels.html) supplies the descriptive cue function. [Meszaros and Doble, Evocative Pattern Name](https://people.cs.pitt.edu/~chang/231/8pattern/LANGUAGE/C3.html), is a historical anchor for conversational vocabulary and unfamiliar-reader interpretation. Neither measures an FPF title effect. | Reopen when actual selection or re-finding loses a useful distinction, or a cheaper cue preserves it. |

### E.8:12 - Relations

E.8.ML constructs a problem-first language for connected Methods: independently useful bodies, their result dependencies, alternatives and returns, and the explanation of their combined use. Its direct-description exit avoids making a language where one adequate account is sufficient. E.11.PFP continues to govern public arrangement.
* **Coordinates with:** `E.9.DA` when an authored pattern body is drafted from a concrete `DRR` and the blocker is whether the `DRR` selected, distributed, carried source use, carried accepted decisions, or supplied a first drafting action sufficiently for that authoring use. `E.8` still governs the pattern body; `E.9.DA` is not a mandatory authoring section, review card, or substitute for writing the Solution.

* **Builds on:** E.6, E.7
* **Constrained by:** Guard‑Rails E.5.1–E.5.4 (lexical firewall, notation independence, etc.)
* **Coordinates with:** `E.21` when one authored FPF pattern version is evaluated as a scoped pattern-quality claim. `E.8` governs authoring shape, recognition text, action guidance, worked cases, SoTA grounding, and conformance material; `E.21` governs the pattern-quality evaluation, required coordinate values, `PatternQualityStatus`, and stop condition. Do not import `E.21` as a mandatory authoring section or full review card.
* **Coordinates with:** `E.23` when an authored FPF pattern body is being improved through repeated passes. `E.8` still governs the authored pattern body; `E.23` governs the repeated quality-improvement method; the object-under-improvement evaluation such as `E.21` or `E.9.DA` supplies value meanings and stop meanings.
* **Coordinates with:** `E.13` when an authored pattern claims practical payoff or uses a visible quality value, metric, checklist result, review result, or release posture as if it were the intended value. `E.8` keeps the payoff in user-facing prose; `E.13` repairs proxy-to-value substitution.
* **Coordinates with:** `E.4.DPF` for choosing a DPF reference code, PatternID plan, continuity across editions, and reader return after split, merge, replacement, or retirement; and `E.11.PFP` for current Part, position, public order, and citation display. `E.8` owns only the common identifier grammar and reference wording; identifier form and checker success decide none of those authoring or publication questions.
* **Coordinates with:** `E.11.PUR`, which supplies the recommended-pattern-use decision for a current concern, and `E.10.MOVE`, which disambiguates whether move-like wording names pattern-use recommendation, direct work, plan, gate, transformation, publication, source, architecture, call-planning, or language-state material. These references state concrete contributions; an exact assertion, claim-bearing episteme, or `ClaimGraph` is added only when the named receiving use depends on that identity.


* **Constrains:** All patterns. `E.9` defines the DRR decision kernel and decision-inspection content blocks.

### E.8:End
