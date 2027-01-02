## KCAE.INDEX - Build Complementary Ways to Find Unknown Material

> **Type:** Method pattern
> **Status:** Stable

### KCAE.INDEX:1 - Problem frame

Use this when repeated questions concern a large corpus and the useful source, phrase or contribution is often unknown. Design a reusable retrieval arrangement with indexed units, the grounds for selecting candidates, query operations, a way to combine results and independent access to the sources. The result is an implemented or implementable design that can expose material a single representation would miss. The source reader and workload must be available. If direct reading of a bounded dossier already supplies the result at acceptable cost, it is a sufficient rival.

### KCAE.INDEX:2 - Problem

A lexical system can miss another profession's vocabulary. A dense embedding can blur negation or a rare identifier. A summary tree can exclude the only branch containing an exception. Adding a second endpoint over the same summaries preserves the same omission. The engineer needs to combine their strengths, provide for the cost of maintaining the routes and preserve a route to material they all miss.

### KCAE.INDEX:3 - Forces

Prepared views reduce recurring work but cost construction and refresh. Several views increase discovery opportunities and duplicate results. Early filtering saves work and can exclude the unknown answer. Rich context improves interpretation but lowers the number of candidates that fit a fixed budget. Choose the arrangement for its usefulness and maintenance cost on this workload.

### KCAE.INDEX:4 - Solution

#### KCAE.INDEX:4.1 - Specify the retrieval operations and their source units

*Take a request as the enquirer would give it. Try reaching a description of the needed result in the source’s terms as well as the enquirer’s (KCAE.SEARCH §4.1). Compare the routes you could build for that request (§§4.1–4.2). Trace a passage the reader needs through exclusions, ranking, combination and delivery. At the first loss, try another route or change how far the service reads (§§4.3–4.5).*

Start with the question families from KCAE.USE and the addressable units from KCAE.SOURCE. Define what each route returns. Include the source edition, unit identifier, matched text or span, route and query used, ranking value with its local meaning, and a way to open the reading unit. Preserve version, permission and authority metadata independently of the score. The first interface is a candidate-finding operation. Assess separately whether the material supports the user’s action.

Build an exact reader and an inventory enumerator even when semantic retrieval is the primary discovery route. The enumerator lists the permitted units in a selected snapshot without requiring a relevance match. It enables update validation and a direct original scan. A source corpus that cannot be enumerated can still be searched through its provider, but the independent-scan promise is then bounded by what that provider actually exposes.

Choose retrieval units by the distinctions the queries need. Index whole source bodies through bounded units, including examples, appendices and footnotes where they can matter. Index titles, controlled vocabulary and summaries as additional fields or views. Keep their source spans and derivation separate so that a hit from an explanatory prefix cannot be misquoted as original text. KCAE.SOURCE supplies the expansion from a small hit to its enclosing conditions.

#### KCAE.INDEX:4.2 - Construct views with different selection grounds

For an exact/lexical route, choose the normalization rules and fields. Preserve exact identifiers and error codes even if a second field lowercases, stems or expands terms. Decide how the languages in the corpus are tokenized. A BM25-style inverted index ranks term matches; a raw-text search remains useful for newly changed or unusual strings that the index does not yet represent. Follow the normalization of an identifier, an inflection or a negation that matters to the query. If the distinction disappears from every field searched and no other evidence reaches the ranker, the score cannot depend on it. Preserve a route to the original wording. Full-text relevance and exact equality are different operations.

For a dense route, select an embedding model whose language and domain behaviour can be examined on the workload. Embed source units, not only cards. Use the compatible query encoding and similarity operation; record model, dimensions, preprocessing, normalization and unit-generation versions. Keep independently built spaces separate until compatibility has been established. Comparing a new query embedding with vectors from an incompatible earlier model yields a numerically computable but uninterpretable score.

An approximate nearest-neighbour index trades search work and storage for approximation. How close must the result be to exact search? Suppose a query calls for exactly the first k eligible neighbours, with k positive and at least k available. Check the count, eligibility and distinctness of the hits. Sort them by the agreed distance and tie rule. If order matters, did they arrive in that order? The set is correct just when no omitted eligible candidate ranks ahead of the last hit. Any such candidate would displace a hit. Otherwise all k come first. Use a lower bound on distance to set a whole group aside if even that bound exceeds the last distance. If the bound equals the last distance, rule out an earlier tie before omitting the group. Compare any remaining candidates or leave exact agreement open. To estimate how often the index misses neighbours, choose queries that represent the workload. Compare both searches for each query on the same eligible corpus and settings. Reducing the corpus can remove the very vector that would displace a hit. Agreement on the smaller corpus then settles only that comparison. Separately judge whether the model ranks the needed source distinctions. A high approximation recall cannot repair an embedding that never captured the relevant condition. Token-level late interaction is another candidate when finer matching earns its additional representation and query cost; KCAE.Profiles:1 explains how ColBERT developed this approach.

For a structural route, trace a step of the work back to the passage that supplies its meaning or conditions. To reach a qualifying note from a cell, for example, compare note marks, row and column scope and the note itself. Extract the relations the source or a qualified analysis establishes. Store relation kind, basis and target identity. Compare the relation sought with the one the route retrieves. A link can lead directly to its declared target. To infer that the target contributes to the receiving result, check the contribution itself ([§5](16-kcae-index---build-complementary-ways-to-find-unknown-materi.md#kcaeindex5---archetypal-grounding)).

For broad corpus questions, consider summaries or entity/community views at several scales. They can expose themes that local nearest-neighbour retrieval scatters. Retain source membership for each summary and permit leaf/original retrieval independently of the hierarchy. Distinguish finding a useful contribution from accounting for a whole collection. [KCAE.SURVEY §4.2](18-kcae-survey---report-what-a-collection-of-documents-says.md#kcaesurvey42---decide-what-to-bring-back-from-each-reading) shows how to build an answer with that coverage. KCAE.ASSESS checks both its individual claims and the scope of the aggregate. Use the view to find material for that work.

#### KCAE.INDEX:4.3 - Make selection filters explicit

Apply access restrictions before material can reach an unauthorized component. For other exclusions, establish that nothing removed could affect the required answer. Choose editions by the scope and time of the claim and the applicable authority rule. Treat an inferred topic as a search preference while its coverage remains in doubt. Keep a route open outside it.

**How far must a post-filtered search go?** Suppose an authorized service can examine a fixed ranking of distinct candidates, including a fixed rule for ties. We need the first k eligible candidates (k ≥ 1), with at least k available. Each ineligible candidate preceding the kth eligible one costs another position. A window of k + b suffices if at most b such candidates can precede it. A smaller window cannot guarantee the result if the full b can precede it. Without a useful bound, ask for successive portions until k pass or the list is exhausted. A fixed cutoff can leave the question open.

A native filter can help. Compare its actual coverage, ranking and cost. The position calculation applies to the original ranking. It gives no guarantee that a new search under a filter will preserve that ranking or recover the material the question needs. [Which passage would the cutoff hide?](16-kcae-index---build-complementary-ways-to-find-unknown-materi.md#kcaeindex51---what-a-shortlist-can-hide)

A route can fail because the useful document is absent, its extraction is incomplete, the model missed its meaning, the approximate search lost it, a filter excluded it, or the candidate window was too small. Preserve enough route information to distinguish these causes during evaluation. Otherwise every failure invites another model while the source never entered the index.

#### KCAE.INDEX:4.4 - Combine candidates without inventing a common probability

Use the same edition and access conditions. Decide what competes for a place. Preserve distinct claims and editions. Where overlapping hits should open one passage, group by source occurrence and reading span across routes. One way to rank these passages is to take their first appearances in each list and renumber without repeats. Retain which routes found each passage.

Raw lexical, vector and graph scores usually have different meanings. A simple candidate-combination baseline is rank fusion. Reciprocal rank fusion assigns a candidate the sum of 1/(c + rank) across lists in which it appears. It uses order without assuming that raw scores share a scale. The positive constant c controls how much top ranks dominate. For ranks r and s with r < s, the earlier appearance weighs (c + s)/(c + r) times as much as the later one. Increasing c brings this ratio closer to one and gives the number of appearances more influence. [RRF source](https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf).

Where a passage can supply an indispensable contribution, ask what else could take its place. If a useful candidate appears on only one route, calculate what would displace it from the combined list. With a fixed order including ties, its place is one plus the number of distinct candidates ahead of it. Compare that place with the reading window ([§5.1](16-kcae-index---build-complementary-ways-to-find-unknown-materi.md#kcaeindex51---what-a-shortlist-can-hide)). A high rank in one list alone cannot settle the comparison. Try reserving places for contributions unique to a route. If they cannot all fit, compare allocations of the remaining places. Treat paraphrases from one model as related attempts. Agreement on rank supplies no independent evidence for the source claim. For known lists, compare which sufficient sets each policy keeps within reach. If the choice depends on performance on unfamiliar work, use results on held-out questions (KCAE.EVAL §4.2). Keep a change when the gain justifies its cost.

Choose candidate-window size from downstream reading capacity and error costs. If the sets of candidates that suffice together are unknown, start with what the reader must do. Trace the required contributions back to passages that can supply them and check their connections (KCAE.COMPOSE §§4.1–4.3). One such set within reach can suffice. When the reader can set aside other hits, consider every sufficient set to find the shortest prefix containing enough material. If nothing more is needed, stop before the first hit. Otherwise, for a fixed order, where does the last member of each such set appear? Take the earliest of those positions. Reading that far supplies a sufficient set. Any shorter prefix misses a member of every sufficient set. A claim that no shorter prefix contains enough must cover all alternatives. Can the reader tell when to stop? Hold everything visible up to that position fixed, including the information about coverage. If a permitted continuation could overturn the answer, keep reading or obtain grounds that exclude it. If the reader cannot set other hits aside, test the reply with those hits present too. If the candidates contain no sufficient set, revisit access, representation or the routes themselves. If enough material is present but too costly for the recipient to inspect, assess and expand in the search service or with a separate authorized reader. Deliver the supported result through KCAE.DELIVER.

#### KCAE.INDEX:4.5 - Provide an independent original-text route

Implement a route that can inspect source units without passing the same relevance filter. Enumerate permitted units from the snapshot, divide them into bounded reading batches, include their source addresses and necessary local context, and screen for what the enquiry needs. Turn one still uncertain premise into a test that includes qualifications and contrary evidence. For a rule governing a retry, keep a block that changes the rule’s effective date even if it never mentions retries. Follow pointers whose contribution depends on another block. Preserve the unprocessed extent and batch outcomes. The examiner may be a person, a generative model or a qualified typed assessor. The route can be used initially for a rare novel question, as a complement to indexes, or after a consequential suspected miss.

A first pass can ask whether a block contains a potentially useful condition, explanation or method. A second expands promising blocks into reading units. A later pass can search for an unresolved relationship across the retained sources. A single winner from each batch is unsafe where several contributions are needed. Allow multiple candidates and an explicit no-candidate/unknown outcome. Scores normalized inside different batches are not globally comparable probabilities. Reassess finalists together or use separately qualified pointwise criteria.

A large corpus makes complete inspection expensive. Schedule by source order, strata or a declared sample that is independent of the failed selector; use affordable partial coverage when that can answer the current question. A stratified sample is a diagnostic route, not an exhaustive scan. If the route first chooses batches by the same summary classifier that failed, its independence has been lost. If the examiner reads all blocks but misses a cross-block relation, byte coverage has increased without semantic completeness. KCAE.SEARCH preserves both limits in its return.

#### KCAE.INDEX:4.6 - Join the routes to maintenance and evaluation

Publish each view with its source generation, covered subset and build configuration. Define readiness per operation and relation. Which questions can be answered while one view is incomplete? KCAE.CHANGE supplies coherent switching, partial readiness and deletion handling. Decide how new or changed units enter current queries while expensive views catch up.

Work back from the required contributions to the paths that could supply them (§4.4). Vary what the searcher knows in advance, how the source names the required contribution, where it appears and which views preserve it. For each promised start, follow a route the searcher can select with that knowledge. A source inventory and inspection of an exact lookup may already settle a bounded coverage question. For performance in use, consult records or, if needed for the decision, use cases independently drawn up from the work. Measure sufficient contributions recovered within the recipient's budget, not just union size. Before retiring routes together, check access with only the routes that will remain. Each route alone can look redundant if the other supplies the same material. Add or replace a route when a repeated consequential gap exposes a different required distinction. [Try removing one route and then the other](16-kcae-index---build-complementary-ways-to-find-unknown-materi.md#kcaeindex51---what-a-shortlist-can-hide).

### KCAE.INDEX:5 - Archetypal Grounding

A corpus-access engineer must make material findable even when the customer knows the symptom and the manual uses another name. Compare ways the missing material could be reached. An exact identifier may lead straight to the source, while a description of the work can bring in candidates whose wording differs. Keep enough source context to distinguish the candidates for the customer’s actual question. Here is how that choice plays out as a support collection changes.

CedarBench has a hypothetical snapshot of 6,000 documents and 32,000 retrieval units. Many support requests use customer vocabulary absent from the English manual. The engineer builds a lexical field preserving product identifiers, a dense field from complete source units, structural parent/reference relations and an exact reader. The query “our analyst removes double reports every morning” yields a throughput article lexically and a receipt-reconciliation note semantically. The pool retains both and opens their conditions.

A section link can take the engineer to the definition of a symbol when a qualified parser has established that relation. The definition need not explain why reports were duplicated. Use section containment, table ownership, source references and edition succession to recover the conditions of the proposed remedy. The current protocol governs a new resend. To explain the old incident we also need the edition in effect then. If the question becomes “What are the main objections across this corpus?”, finding one objection no longer establishes coverage ([§4.2](16-kcae-index---build-complementary-ways-to-find-unknown-materi.md#kcaeindex42---construct-views-with-different-selection-grounds)).

If a new supplier note arrives before its embedding is ready, find it in the current inventory and open it directly. Report the lag in dense coverage. An independent block pass can examine the new units. For a short historical dossier, consider reading the whole dossier once.

#### KCAE.INDEX:5.1 - What a shortlist can hide

Suppose lexical order is A, B, C and dense order is D, A, B. Use the value c = 60 from the 2009 study cited in [§4.4](16-kcae-index---build-complementary-ways-to-find-unknown-materi.md#kcaeindex44---combine-candidates-without-inventing-a-common-probability). Then A receives 1/61 + 1/62, B receives 1/62 + 1/63, and D receives 1/61. C receives 1/63. With this value of c, each of the two sums exceeds the best single contribution, so A and B take the first two places. D, found only by dense search, disappears from a two-item shortlist. The engineer needs to allow for a late exception written in a different language, filed under a rare identifier the question omits, and absent from every summary. Before reading D, try reserving one slot for the highest dense-only hit and using the other for the fusion leader. Here that gives A and D. Compare this rule with taking A and B and with reserving a lexical-only slot when a rare identifier may matter. Keeping A and both unique candidates C and D would take three places. Check usefulness in the source. Suppose D supplies the only applicable exception and A the procedure it modifies. With these scores the order is A, B, D, C. Simple fusion needs three places. Reserving a place for D alongside A supplies both in two. Removing the dense route loses D even if A is always found. Removing the lexical route loses C, which might be required for another question. With neither route left, neither A nor B enters from these two lists. Can direct reading or a third route still supply them in time?

Keep this ranking fixed. Suppose the edition rule excludes B alone. To find the first two eligible passages, a service applying that rule after taking the first two would return only A. It must read at least three positions to reach D ([§4.3](16-kcae-index---build-complementary-ways-to-find-unknown-materi.md#kcaeindex43---make-selection-filters-explicit)). A service able to examine a pool of 100 hits need send the principal agent only what its work requires. Ask whether the recipient needs the answer, its grounds or an independent reading of the passages.

### KCAE.INDEX:6 - Bias-Annotation

Queries derived from titles favour title-based systems. Test vocabulary and relationships supplied by real work. Correlated retrievers can create apparent agreement; preserve provenance and inspect route-unique gains. Majority-language averages can hide important minority-language losses.

### KCAE.INDEX:7 - Conformance Checklist

Does the design explain source units, encoding, filters, candidate combination, source expansion and maintenance? Can the independent route reach material the principal selector excludes? Are scores interpreted locally? Can a known loss be attributed to ingestion, representation, filtering, approximation, pool size or later assessment? Has the chosen arrangement been compared at the actual reading budget?

### KCAE.INDEX:8 - Common Anti-Patterns and How to Avoid Them

Calling several searches over one card store “independent” hides a shared bottleneck; add an original-body route. A product of scores can order candidates. A probability interpretation needs separate grounds. A graph of document mentions is not a graph of necessary method relations; interpret the receiving relationship through KCAE.COMPOSE. A failed lexical trial is not required to justify engineering a semantic route for a forecast workload.

### KCAE.INDEX:9 - Consequences

Readers can reach material one route misses by searching on different grounds. An indispensable passage may surface on only one route and still drop out of the combined list. Check what reaches the reader within the reading budget (§4.4). The service can also show what remains unsearched. The design increases storage, update and evaluation work. If a consequential omission becomes apparent, an independent route can help investigate it.

### KCAE.INDEX:10 - Architectural Rationale

Common source addresses let prepared and on-demand searches contribute to one answer. To replace one with another, check that readers can still recover the needed material within their budget. Compare costs at the expected query volume.

### KCAE.INDEX:11 - SoTA-Echoing

The current practice question concerns hybrid, graph, multiscale and agentic retrieval under a changing corpus. KCAE.Profiles:1 compares their constructions, including the historical ColBERT, HyDE, GraphRAG, RAPTOR and LazyGraphRAG lines with current source/view studies. This pattern adopts multiple candidate grounds and exact source return, adapts fusion to preserve useful unique findings, and rejects a technology-independent winner. Code-domain findings remain code-domain evidence. Reopen the selection after a changed query family, model, update regime or measured loss.

### KCAE.INDEX:12 - Relations

KCAE.SOURCE supplies units and reading expansion. KCAE.SEARCH operates the available routes for a developing question. KCAE.ASSESS decides contribution after retrieval. KCAE.CHANGE maintains source/view correspondence, and KCAE.EVAL tests marginal and whole-use value. CMP.10 can supply the underlying data-structure and operation-cost reasoning.

### KCAE.INDEX:End
