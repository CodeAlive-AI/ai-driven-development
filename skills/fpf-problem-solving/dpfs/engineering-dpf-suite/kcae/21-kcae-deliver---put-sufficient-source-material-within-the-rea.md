## KCAE.DELIVER - Put Sufficient Source Material within the Reader's Reach

> **Type:** Method pattern
> **Status:** Stable

### KCAE.DELIVER:1 - Problem frame

**Use this when** a found contribution must reach another recipient or remain usable on a later occasion, and its source conditions may not survive that crossing. A brief search excerpt is enough to choose what to open; it may be insufficient to use the method safely or explain its result.

Give the reader the material, context and access needed for the intended contribution. When the reader already has and understands a sufficient source, use it directly without building a packet. Do not require exhaustive source delivery when a bounded result with recoverable grounds meets the receiving use.

### KCAE.DELIVER:2 - Problem

Source retention, a correct citation and a successful tool call do not establish that the recipient received enough. Truncation can remove a condition, a summary can remove a countercase, and a model can spend its remaining window on candidate listings before reaching the selected method.

### KCAE.DELIVER:3 - Forces

More source context can improve recoverability while increasing cost and distraction. Different readers have different preparation and tools. A compact result can be ideal for one recipient and misleading for another. Some runtimes support isolated readers or controlled history reconstruction; others only return another message into the same accumulating context.

### KCAE.DELIVER:4 - Solution

#### KCAE.DELIVER:4.1 - Specify the receiving contribution and reader

*What must the recipient find, decide or do for themselves? Which evidence and connections do they need together? What can they still consult? What will fit in time? What reached them, and what did they use?*

Identify what the recipient will do. Must they choose a source, understand an explanation, perform a method, check a conclusion or maintain the access service? State the preparation already available and the operations the runtime supports. For a human, available time, domain competence and access permissions matter. For a model, include current instructions, model capability, tool access, residual window and output limits. Total historical tokens consumed and free space in the active context are different resources.

Work back from the contribution entrusted to each participant. If a service searches and inspects records on someone’s behalf, establish which records it may inspect and what it may disclose. An authorized finding can settle the recipient’s question even when the underlying record is closed to them. For a recipient’s own judgement, give them the original question, sufficient permitted evidence and the freedom to report whatever that evidence warrants. They may confirm the finding, correct it or leave a question open. A named passage with its qualifications can suffice to judge its meaning. Reviewing the coverage of a search also requires grounds for detecting material the search could have missed. For an unaided search, let the recipient select material from the permitted corpus before disclosing another reader’s choices. A request to verify a specified passage can name it at the outset.

A search packet can contain a candidate's identity, edition, brief reason for relevance and source address. An application packet usually needs the method's recognition conditions, required inputs, consequential exceptions, operating instructions, stop conditions and any joining operation not already known to the reader. Derive the necessary material and the space it requires from the intended use and inspected source.

#### KCAE.DELIVER:4.2 - Recover the required reading closure

Start with the selected passage and follow dependencies needed to interpret or apply it: definitions, qualifications, tables, footnotes, named prerequisites and relevant adjacent exceptions. Expand across documents when a release note or external criterion changes the meaning. Stop expansion when the intended reader can obtain the receiving result without guessing an essential relation; unrelated background need not travel.

Keep original passages distinguishable from the engineer's explanation. A generated contextual prefix is discovery support, not a quote from the author. A translated passage is a translation with a stated role, not automatically the governing edition. If a missing source dependency prevents adequate delivery, return that specific limitation.

**Which parts must travel together?** For each consequential choice, start with what the recipient already knows. Add the proposed delivery and the other information they can obtain and use together by the decision. Allow for the effort and permissions needed to obtain and read it all. Check that at least one situation fits. If none does, resolve the conflict before relying on the conclusion. Try to change the warranted conclusion while keeping all that information fixed. A surviving difference tells us what the delivery or the return to the source still has to distinguish. For an action, try to defeat each permitted move in some situation that still fits. If that succeeds for every move, no one instruction can serve throughout. For a positive result, show how to obtain the conclusion or to find and carry out a suitable move from those same materials using the preparation in §4.1. Where the recipient must choose among alternatives, show how to recover those alternatives and the grounds for choosing. Work back to [what to obtain before access ends](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange45---handle-deletion-and-permission-change-explicitly).

A finding can be enough to choose an action and still leave an assigned reading or an independent judgement outstanding. Supply the grounds and access those tasks require. If the recipient must learn to design the arrangement, give them the receiving need, source conditions and constraints while the design choices are still open. Let them choose first and trace what the next reader can do. If they get stuck, return to a choice the next reader must make. Show how to change an omitted condition while holding the excerpt fixed (§4.2), then let them select material on a new request. Use [KCAE.EVAL §4.3](25-kcae-eval---compare-access-arrangements-by-useful-results-an.md#kcaeeval43---observe-the-complete-useful-result-and-full-cost) to distinguish earlier capability, help supplied and gain attributable to teaching. [Try changing who has to check the source](21-kcae-deliver---put-sufficient-source-material-within-the-rea.md#kcaedeliver5---archetypal-grounding).

#### KCAE.DELIVER:4.3 - Read complete bounded units through a pinned sequence

When source reading is paginated, the reader needs an edition or snapshot identifier, a bounded unit, a continuation token or explicit next position, and a completion indication. Pin the edition for the sequence. Record which portions were returned, and detect a gap, duplicate or changed generation before combining them. A source hash can confirm the obtained bytes. Check separately which portions were available to the reader.

Use the interface’s output limits. Compare the bounds of the portions the recipient can actually read with those of the required unit. Mark any uncovered span even if the request completed successfully. Resume at the first uncovered position. Request a smaller portion if necessary, verify the continuation boundary and continue until the needed unit is complete. If the interface reports no usable boundaries, obtain a return with verifiable coverage or state the remaining uncertainty. [What if the source was saved in full?](21-kcae-deliver---put-sufficient-source-material-within-the-rea.md#kcaedeliver51---room-for-the-qualifying-note)

A method can span more than one call, provided the recipient can retain or revisit the dependencies it needs. Very long sources may require an external notebook of source-addressed intermediate results and selective rereading. The notebook can omit distinctions in the original. Preserve the exact return path and reread the relevant original when its omitted distinction becomes live.

#### KCAE.DELIVER:4.4 - Choose a delivery arrangement the runtime can perform

**Direct complete reading** is suitable for a manageable dossier and a capable recipient. **Retrieval followed by selective reading** spends context on material selected for the current use. **An isolated reader** can inspect a larger or private portion and return a bounded result, provided the platform creates an independent context and the result retains enough grounds for its consumer. **Controlled history reconstruction** can retain current instructions and selected state while removing obsolete search output, but only when the runtime exposes that operation.

Derive what the runtime promises to retain, free and isolate from its documented operations and configuration. For a claim about the installation, inspect the available evidence and test an unresolved dependency where the result matters. An instruction to disregard earlier information leaves open whether it was removed. A short answer from a tool leaves open whether it used another context. Where isolation is unavailable, keep search material outside the main dialogue as far as the interface allows, use smaller returns and plan the necessary reading before filling the window. Where a fresh context is used, explicitly supply its governing instructions, source permissions, question and necessary prior results.

Separate conversation contexts can still share a filesystem, credentials, tools or network access. Before assigning a private dossier to another reader, check which resources the contexts share and what access each permits. Context separation alone is neither a permission grant nor a security sandbox. Supply only the authorized material and capabilities needed for the bounded contribution.

A cached long-context source can be a credible alternative when the platform supports it and the workload amortizes cost. Cache storage does not guarantee reliable attention to every needed item. Compare its delivery performance on the workload and the provider’s current charging rules with selective reading. A cache holding an old edition remains an old edition.

#### KCAE.DELIVER:4.5 - Budget discovery, application and explanation together

Reserve room and time for the selected source, necessary connections, answer and uncertainty before spending the entire allowance on candidate discovery. Include the cost of parallel calls and external readers in total work, even if they save main-context space. A cheaper main dialogue can conceal a much more expensive service.

Use a runtime observation of remaining capacity where available. When it is unavailable, label the estimate and leave a margin for interface overhead and output. Cumulative billed tokens across calls do not reveal the active window's remaining space. Cached, repeated and external-reader input can be counted differently.

**When can we release space?** For a fixed reading order, mark the first time each contribution must be available and the last time it is needed. Which of these contributions must stay in the active window throughout? Count a shared passage once only if the same retained copy serves all those uses. At every step add the space needed for what must remain, the incoming material, working space, output and overhead, without counting any part twice. The largest simultaneous demand is a lower bound on capacity. It also suffices for space if the sizes account for all retained material and the runtime can release each part exactly as planned.

If the peak is too high, try a different permitted order, an earlier release with a verified return path, or a smaller account that still serves the later use (§4.2). Count the time, permissions and cost of a second reading. Check the new peak throughout the revised plan. If the runtime only appends, earlier material continues to occupy space after its last use. [How much can we spend on discovery?](21-kcae-deliver---put-sufficient-source-material-within-the-rea.md#kcaedeliver51---room-for-the-qualifying-note)

Check data boundaries on every transfer, including what the provider can retain or log. Determine which parts may leave the site and what the recipient can establish from them. If removing a decisive condition blocks assessment, obtain a permitted local finding or seek a decision on access. Recheck whether an external finding would discharge the recipient’s own obligations.

#### KCAE.DELIVER:4.6 - Confirm receipt and expose what remains to be done

Return the contribution at the level the recipient needs. Include the conclusion, grounds, conditions and next operation as required. For execution, distinguish a recommended action from an action already performed. For later use, include sufficient edition and dependency information to detect staleness. For human adoption, a readable explanation or small first useful exercise can reduce the burden. Check what the recipient would have to read to reach the next choice.

Confirm receipt at the point named in the commission. Who acknowledged what, at which point in the chain? For a claim about inspection or use, look for the relevant passage in the recipient’s notes, reasoning or instructions at that time (KCAE.ASSESS §4.2). A copy can attest to access. To establish use, trace a premise or a step to the passage, allowing for other sources of the same answer. Where receipt or use remains unobserved, give the conclusion that the available evidence supports. If the recipient cannot recover a needed distinction, repair the representation, preparation or access implicated by that failure. [What does a service acknowledgement establish?](21-kcae-deliver---put-sufficient-source-material-within-the-rea.md#kcaedeliver51---room-for-the-qualifying-note)

### KCAE.DELIVER:5 - Archetypal Grounding

A search excerpt says that CedarBench supports automatic resend. The needed manual unit also contains a protocol condition and links to a compatibility-table footnote. The assistant opens the pinned manual section and table, obtains the missing protocol from the authorized local configuration service, and gives the analyst a conditional result. For v1 it explains the manual reconciliation route and the absent automated prerequisite. The excerpt alone could have prompted a wrong instruction. The table shows that v1 lacks the duplicate suppression required for automatic resend. Under v2 the footnote limits duplicate suppression to a stable batch identity, so the version alone still does not authorize the operation. For v2, check batch identity, accepted-ID receipts and duplicate suppression together ([§4.2](21-kcae-deliver---put-sufficient-source-material-within-the-rea.md#kcaedeliver42---recover-the-required-reading-closure)).

Suppose the configuration record can be opened only on site. Suppose the analyst only needs to schedule reconciliation. The authorized finding about v1 can settle that decision. Now keep the configuration and the answer fixed, and commission the analyst to check the advice independently. Supply the governing section with its table note and an authorized basis for establishing the installed protocol. The analyst can then test whether the service applied the rule correctly. If a personal inspection of the configuration record is required and the analyst cannot open it, the service’s finding remains available for scheduling and the personal check is outstanding. A service engineer building the integration additionally needs the receipt-ID mapping and the access-generation contract. If the inquiry starts at a public service, an authorized question about the manual can go there while local facts stay with the local assessor. Check what the wording and the result themselves reveal.

When explaining the design, work back from what the analyst must check. Where may the configuration be read and what may reach the analyst from there? A local finding suffices for scheduling here. Personal inspection requires access to the record. To assess learning, compare designs the engineer produced independently before and after teaching. If a further attempt is needed, supply the request and constraints while leaving those choices open. Being able to use the proposed arrangement leaves that earlier ability open.

#### KCAE.DELIVER:5.1 - Room for the qualifying note

Suppose a tool saved the whole manual section but displayed only its beginning. The missing end contains a reference to the compatibility note. A successful command cannot tell the analyst what the omitted passage says. Open the same edition from the last verified boundary and follow the reference ([§4.3](21-kcae-deliver---put-sufficient-source-material-within-the-rea.md#kcaedeliver43---read-complete-bounded-units-through-a-pinned-sequence)).

In an append-only context, reserving 7,000 of the remaining 12,000 tokens for reading sources and explaining the result leaves at most 5,000 for discovery before overhead. To fit 9,000 tokens of candidates, revise the estimate with grounds or obtain more capacity. Otherwise narrow the discovery output, use another reader or return a narrower justified result. Telling the reader to “forget the preceding search” would not free space. If the runtime can instead release candidate text and open the selected passages again, the peak depends on what must survive the switch. Ignoring overhead, 9,000 tokens of discovery followed by 7,000 of reading and explanation fit if we can reduce the retained discovery material to 5,000 tokens or less before the second stage, provided the reduction itself fits. Restore overhead at each step and include space to perform the reduction ([§4.5](21-kcae-deliver---put-sufficient-source-material-within-the-rea.md#kcaedeliver45---budget-discovery-application-and-explanation-together)).

An acknowledgement from the receiving service can establish delivery to that service. A trace showing that a service account opened the note leaves open whether the analyst read it. Display on a shared screen still leaves open whether the analyst used it. To check use, follow the protocol restriction into the analyst’s choice ([§4.6](21-kcae-deliver---put-sufficient-source-material-within-the-rea.md#kcaedeliver46---confirm-receipt-and-expose-what-remains-to-be-done)).

### KCAE.DELIVER:6 - Bias-Annotation

Authors and powerful models may fill missing connections from their own knowledge and mistake that for sufficient delivery. Trace each step to the supplied material, assumed preparation or an aid available in time. Omit or replace the passage and repeat the derivation. Does another route still supply the step? If the remaining evidence fits two cases requiring different conclusions, the excerpt and aids alone cannot settle the question. For the effect on performance, look first for records of comparable work. If a further comparison matters, vary the passage across comparable first attempts with the same preparation and other aids and examine how each answer was reached. Conversely, excessive precaution can overload a simple use. Ask which omitted distinction can change the result before adding another source bundle.

### KCAE.DELIVER:7 - Conformance Checklist

Is the receiving use explicit? Does the material contain the consequential conditions and joins? Are source text and interpretation distinguishable? Has the necessary reading completed without a generation change or hidden truncation? Does the runtime support the assumed isolation or history control? Are total cost, residual window and permissions treated separately? Is receipt or comprehension claimed only where observed?

### KCAE.DELIVER:8 - Common Anti-Patterns and How to Avoid Them

A citation without obtainable text does not supply the method. A summary of a summary can inherit the very omission that defeated retrieval; return to the source. A success flag is not a reading-completion marker. A request to forget is not a runtime operation. A fixed small packet cannot satisfy every reader and use; derive its content from the receiving contribution.

### KCAE.DELIVER:9 - Consequences

The arrangement can save main-context capacity while moving some reading work elsewhere. Source closure and privacy checks add effort, but make the basis of the result inspectable. Some tasks return a delivery limitation or a request for a prepared reader.

### KCAE.DELIVER:10 - Architectural Rationale

In C.2.8, what a reader can recover from a representation depends on their preparation and available help. Here, for example, can the analyst tell from the returned excerpt and the sources they can open which destination can suppress repeats, and under what conditions? This construction turns that distinction into source expansion, bounded reading, runtime choice and receipt checks. Discovery and application packets differ because they support different operations.

### KCAE.DELIVER:11 - SoTA-Echoing

Anthropic's context-engineering account motivates selective runtime access; Gemini's long-context documentation makes caching a serious alternative while retaining multi-item retrieval limitations. These capabilities are developed in KCAE.Profiles:3. The method adopts both as conditional means and requires runtime support for history or isolation claims. Requalify delivery when a model, tool-output cap, caching interface or reader population changes.

For Cochrane intervention reviews, a shared set of search results can supply the full reports from which at least two people independently judge final eligibility. A qualified specialist can review the search strategy before it runs. Checking the strategy, finding a report and deciding whether the study qualifies are distinct contributions. The evidence needed depends on which of them was entrusted to the reviewer. [Cochrane Handbook, chapter 4, §§4.2.2, 4.4.8 and 4.6.4](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04)

### KCAE.DELIVER:12 - Relations

KCAE.SOURCE supplies exact reading units and addresses; KCAE.ASSESS and KCAE.COMPOSE determine what the contribution requires; KCAE.CHANGE preserves edition coherence; KCAE.EVAL tests actual receiving use. C.2.8 supplies reader-relative recoverability and C.11.DUA supplies the burden question. Neither is replaced by a token count.

### KCAE.DELIVER:End
