## KCAE.SOURCE - Prepare Addressable Sources without Losing Their Context

> **Type:** Method pattern
> **Status:** Stable

### KCAE.SOURCE:1 - Problem frame

Use this when documents must become searchable or machine-readable, when a hit cannot be opened reliably, or when extracted text can lose a decisive relation. Link each extract or segment to the place it came from in the exact source edition and to the reading context you can obtain. The result is a source inventory and reader that can return that context with known fidelity limits. You can use a clean, fully addressable source directly when it suffices for the intended use.

### KCAE.SOURCE:2 - Problem

Correctly copying a file preserves its bytes. A reader using the extracted text can still miss a decisive condition. Flattening a table into lines can assign a permission to the wrong model. Optical character recognition (OCR) can drop “not” and a translation can omit an exception. Even a correctly copied heading can lead to several places. An embedding of the extracted text alone cannot restore a distinction lost in extraction.

### KCAE.SOURCE:3 - Forces

A short hit can locate a topic precisely while leaving its conditions elsewhere. Opening more material costs attention. Does it bring those conditions into view? Normalization can improve matching and erase exact identifiers or their provenance. Readers need to recognise a passage after it moves and to tell when its edition changes.

### KCAE.SOURCE:4 - Solution

#### KCAE.SOURCE:4.1 - Preserve the source and describe its provenance

What must the recipient be able to find, read or compute? Trace that operation back to the source. For instance, hold the words or values fixed and vary which item a condition applies to. Would the answer change? If it would, preserve how the source conveys that relation or give the reader a way to recover it in time. If the recipient needs to act on a source claim, also check its grounds and applicability (KCAE.ASSESS §4.2).

Obtain an immutable source edition or make a permitted snapshot before extracting it. Record the publisher or collection, document identity, edition, effective interval where relevant, access class and original format. Use a content digest to detect byte changes. Retain source identities separately so that identical text in different documents remains distinguishable. For a corpus snapshot, record the set of editions. A branch name can point to a different set tomorrow.

For a mutable collection, first capture a coherent set through a source-system snapshot or an approved procedure for freezing and copying the collection. A manifest computed while files are changing can describe an impossible combination. If the source system cannot provide a coherent snapshot, use version histories or periods of confirmed validity to check whether the relevant contents could have held together at the requested time. A possible match need not establish that they did. Use separately dated readings when the question allows them, or give only conclusions supported across the remaining possibilities. KCAE.CHANGE explains how to serve current and historical editions.

#### KCAE.SOURCE:4.2 - Extract the relationships needed for reading

Choose the extraction method for the source format and the intended use. Markdown and HTML can expose headings, lists and links. For a PDF, check column boundaries and reading order even when you can copy the text.

For a scan, do readers need to find a page, read its wording or use particular fields? An index of page images or a catalogue entry can take a reader to a legible page. For searchable text, transcribe it or use OCR. Check the result against the image, especially decisive glyphs, tables and notes. For calculation, map values to the right fields and units. If the source itself is illegible, seek another copy or identify what cannot be read.

Give audio and video transcripts time offsets and a way back to the segment when tone, a demonstration or a visual relation matters. Preserve the schema, units, meaning of nulls and provenance of machine-readable data. Keep the original alongside the extraction where permitted.

Start with a small set of passages that could expose errors in the relations needed for the work. Try a negated exception, columns with separate reading orders, repeated headings, merged table cells, a footnote or a cross-document reference as appropriate. Before showing the rendering, try assigning the extracted conditions to the entries they govern. If a second assignment would give a different answer, check whether anything in the extraction rules it out. Check that reading against the rendered source, including what remains uncertain. Random sampling can reveal wider problems. An uninspected passage still needs checking if the answer turns on it. Mark unverified regions and allow direct visual or specialist reading where needed.

For a table, preserve the title, row and column identities, units, cells spanning several rows or columns and the notes that qualify each entry. From an indexed cell give the reader access to those relations and the original image or native table. For the effect of losing a heading or a note, see §5.

If OCR leaves two entries indistinguishable, mark the extraction as uncertain. When the distinction matters, check the same entry in the source image or native table, or have an authorized reader do so. Leave the condition open if both readings still fit.

Distinguish faithful extraction from an authored interpretation. A generated explanation attached to a passage may help someone find it. Mark the explanation as derived and keep the source wording separately accessible. For a translation, keep the source language and edition, preserve important negations, numerical units and scope, and ask a competent translator or the source owner to check a consequential reading where the use requires that assurance. An old translation can be a search aid or historical artifact without being the current operational authority.

#### KCAE.SOURCE:4.3 - Separate finding units from reading units

Segment by intelligible source structure before imposing a token ceiling. Keep enclosing headings and nearby conditions. Preserve which material belongs to each paragraph, list, table or figure, and where explicit references lead. Split an oversized section into bounded retrieval units while leaving its reading unit intact. Overlap can preserve wording at a boundary. Provide a link for a definition too far away to appear in the overlap.

For each unit, record the document and edition, a local locator, the precise source span where available and how to open its reading context. For positions, specify what you counted and in which version. Character positions in normalised text can differ from the offsets in the original bytes. When two searches find the same words, compare the occurrences and what each hit opens before grouping them. Merging different occurrences can hide a condition. Returning the same reading twice can crowd out another source the recipient needs (KCAE.INDEX §4.4).

Keep retrieval text, structural metadata and generated context in distinguishable fields. Record which enclosing passages or definitions contributed to the generated text. A changed heading can invalidate a description of a paragraph even when the paragraph stays the same.

What question will users ask and what will they do with a hit? Use both to choose the size of the search unit. A section summary may help find a broad research theme. A protocol exception may warrant a separate entry for a paragraph or cell. Offer a way to search the original material independently of those summaries. Where the provider restricts inspection, state what can still be reached (KCAE.INDEX §4.1).

How much must readers be able to open from each hit? Start with the evidence needed for the answer. For each definition, note or applicable amendment that could change it, show how the reader can recognise the need and reach the right occurrence from the hit with the knowledge and access assumed. A route that requires knowing the missing text in advance leaves that step unexplained. Stop when the answer follows from what can be obtained together in time. If the relevant source is unavailable or leaves the issue open, show what remains unresolved (KCAE.DELIVER §4.2).

A passage and the subject it describes can have different parts. A table cell may identify a component, while its heading names the assembly and its footnote limits the configuration. If those relations determine the answer, preserve a way to recover all three from a hit on the cell. A question that asks only for the component's printed identifier may already be settled by the cell and its heading.

#### KCAE.SOURCE:4.4 - Implement and test the source return

An exact reader takes the source edition and a locator. To reopen one occurrence, use the position saved with the original hit or enough of its surroundings to distinguish it. The same heading and words can introduce different tables. If several occurrences fit, return the permitted candidates for discovery. For one particular occurrence, ask what distinguishes it or report the ambiguity. If nothing matches, check the edition, locator and access conditions. Report what is missing or unavailable. State that an occurrence was removed only when the source history establishes it.

Within the permissions established in KCAE.USE §4.2, return the material, its enclosing structure, the edition served and any continuation instructions. Identify any gap that affects the use. Interpret a line number within its edition. For pagination, bind the cursor to the edition and requested unit. Expose an end marker or show how much remains so that the reader can detect a truncated response.

When a heading moves, a stable identifier for the document and section can help locate it again. For historical reading, open the requested edition. If sections split or merge, record the links between earlier and later sections. A close match can suggest where to look. Check what the linked passages say and where they apply before carrying an earlier judgement across.

Build, save and reload a test collection with additions, deletions and headings that move or repeat. Search it and compare each result with the actual source occurrence. Can the reader still reach the right note? Verify that an ambiguous address is reported and that the reader gets an explicit response for a removed section even when another section now occupies its address. Keep the test result with the version of the extraction where the installation needs it. Use KCAE.EVAL to find out what recipients can establish with that access.

### KCAE.SOURCE:5 - Archetypal Grounding

Can CedarBench repeat an export automatically? An extractor returns “v1 v2 No Yes” and loses the note. An engineer checks both rows against the revision 7 compatibility table and indexes each with its column heading, any qualifying note and an address on the source page. Opening the v1 hit now shows that duplicate suppression is absent. For v2, footnote 2 limits duplicate suppression to one stable batch identity. If the repeat carries a new batch identity, it falls outside that assurance.

What else must readers be able to open from the table hit (§4.3)? They need the installed protocol and batch settings to select the procedure. Link the v1 entry to the revision 7 prohibition on automated resend and to `exports/manual-reconcile` for supervised reconciliation. From v2, make `exports/resend` reachable. It requires receipts identifying accepted exports. Can a reader obtain the complete set of IDs accepted for this batch at reconciliation and subtract it from the intended IDs for the same batch? A partial list could omit an accepted export. Check that authorized readers can reach the records and rules they need to identify the missing IDs, verify permission and establish suppression of repeats under the same batch and export identities even for late or simultaneous arrivals (KCAE.COMPOSE §5, KCAE.Application §§1.2–1.5).

If only pagination changes, update the page locators and check that both hits still open the right entries with their qualifications. Keep the old locators for authorized historical reading.

### KCAE.SOURCE:6 - Bias-Annotation

Clean text collections make extraction seem trivial. Include poor scans, minority-language material and awkward tables when the workload contains them. Generated context may select one reading of an ambiguous passage. Mark it as derived and preserve the alternatives the source leaves open.

### KCAE.SOURCE:7 - Conformance Checklist

Can readers get from each decisive hit to the right occurrence, edition and reading context? Can they recover the relation the work needs? Are source and generated text distinguishable? Were characteristic extraction failures inspected against the original? Can readers tell when an address is ambiguous, material is inaccessible or truncated, or a correspondence is uncertain? Can they still open the same occurrence after saving and reloading the collection and any index?

### KCAE.SOURCE:8 - Common Anti-Patterns and How to Avoid Them

A summary can lead to a detail it omits if readers can open the source from it. Keep an independent search of the originals for questions that would never lead to that summary. Content hashes alone can conflate distinct occurrences. Preserve provenance. Returning a table cell without row, column and note can leave its meaning open or lead to a false claim. Expand the reading unit. Check the reading that relies on OCR against the original, including any sign or note that changes the answer.

### KCAE.SOURCE:9 - Consequences

Readers with continuing access can reopen the source and reuse an extraction within its checked limits. This takes storage and verification work. Some formats still require visual or expert reading. Marking uncertainty tells the next reader where to check before attributing a claim to the source.

### KCAE.SOURCE:10 - Architectural Rationale

Keep a source occurrence identifiable independently of the unit used to find it. You can then change the segmentation or the embedding and still reopen the same occurrence. Recording each unit’s source dependencies helps you find what to recheck when a source changes. Before reusing a result, check its other inputs, the operation that produced it and the scope examined (KCAE.CHANGE §§4.1–4.2). A new exception can overturn a finding even when the cited passages are unchanged.

### KCAE.SOURCE:11 - SoTA-Echoing

How much context should travel with a search hit? [Anthropic’s Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval) (2024) adds a generated explanation to each passage before indexing it. Keep that explanation separate and record the material it depends on. Compare indexing whole sections with finding small passages and opening their surroundings. Opening a whole section can save a second lookup within it and still leave a qualification elsewhere unread. Compare what each choice finds and how much the reader must inspect on the intended workload. Anthropic’s reported gains concern its own tests. Reconsider the units when a missing qualification changes the answer or opening more material takes too long.

For visually structured documents, [ColPali](https://proceedings.iclr.cc/paper_files/paper/2025/hash/99e9e141aafc314f76b0ca3dd66898b3-Abstract-Conference.html) (Faysse et al., 2025) indexes page images. [MIDR](https://aclanthology.org/2026.emnlp-main.1731/) (Mahata et al., 2026) derives searchable text fields from rendered pages. Compare these with transcription for your workload, including preparation and storage. On your sources, trace a search to the page, recover the relation from the retained layout or fields and follow the entry’s reference to the qualifying note on another page (§§4.2–4.4). If the representation permits two assignments that change the answer, a retrieval gain alone leaves the reading unresolved.

The [W3C Web Annotation Data Model (§§4.2.4–4.2.5)](https://www.w3.org/TR/annotation-model/#text-quote-selector) describes two ways to select text. One uses a quotation and its surroundings. The other uses a range of character positions. A quotation can still match several occurrences. A position can shift with an edit. Use the edition and evidence of the intended occurrence (§4.4).

### KCAE.SOURCE:12 - Relations

KCAE.USE supplies the source roles and allowed use. Use the retrieval units in KCAE.INDEX and the reading units in KCAE.DELIVER. KCAE.CHANGE maintains the identities and dependencies of both. When changing representation, use A.6.3.RT to compare what each form expresses. Use NOT.5 to check whether a change of notation preserves the operation and lets the recipient recover its answer. Successful parsing alone establishes neither result.

### KCAE.SOURCE:End
