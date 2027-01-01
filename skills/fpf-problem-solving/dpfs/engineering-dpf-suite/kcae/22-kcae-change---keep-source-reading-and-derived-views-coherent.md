## KCAE.CHANGE - Keep Source Reading and Derived Views Coherent through Change

> **Type:** Method pattern
> **Status:** Stable

### KCAE.CHANGE:1 - Problem frame

**Use this when** changes to sources, extraction, permissions, representations or cached judgements could affect what someone can read or do. A search hit and its opened passage can each be valid in isolation and form an invalid pair. Even if access ends for good after one reading, can the recipient [still use the answer](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange45---handle-deletion-and-permission-change-explicitly)?

Can we supply the current edition, go back to an identified earlier edition or offer only part of the service? Which results can the recipient still rely on? For a single fixed dossier, establish its source basis and the terms for later use. More machinery becomes worthwhile when concurrent readers, several stores or repeated updates make that basis hard to preserve.

### KCAE.CHANGE:2 - Problem

Updating one index does not atomically update sources, vectors, summaries, permissions and stored recommendations. A content hash catches a changed block but can miss a changed parent heading or governing exception. A completed update job does not by itself prove that the searchable collection matches a fresh construction or that the result is still applicable.

### KCAE.CHANGE:3 - Forces

Availability competes with coherent switching. Rebuilding everything can be wasteful; selective reuse can retain hidden stale dependencies. Immutable generations simplify reading but consume storage. Source currency, model compatibility and permission currency can change at different rates.

### KCAE.CHANGE:4 - Solution

*Start from a result someone needs to use. Follow it back to what was read, selected or ruled out (§4.1). Check which changes affect that basis, what the reader can still obtain in time and what needs to be supplied before access ends (§§4.2–4.5). Recheck the affected uses (§4.6).*

#### KCAE.CHANGE:4.1 - Detect changes at the relevant dependency boundaries

Maintain a source inventory that can distinguish addition, deletion, content change, relocation, replacement and a change in role or authority. Identify editions and membership from the source system or a captured snapshot. A directory scan of a changing tree is not automatically a snapshot: obtain source locking, immutable revisions, a stable export, or detect concurrent mutation and retry the affected acquisition.

Establish how a change becomes observable. Can you rely on an authorized event feed, revision query, periodic poll, supplied export or explicit owner notification? Record the last successful observation and the coverage or freshness interval it supports. Detect a broken subscription, failed fetch or missed sequence where the source permits it. “No change event received” supports currency only under a functioning channel with the required coverage. After an unexplained gap, recover the current inventory or mark currentness unknown. A periodic full reconciliation can find missed additions and deletions that an event-only path would retain indefinitely.

Track the dependencies used to derive a result. A retrieval unit can depend on its bytes, enclosing heading, table structure, contextual prefix, linked definition, extraction version and model configuration. An assessment additionally depends on the case facts, criterion and source-role basis. A recommendation additionally depends on burden and the receiving opportunity. Remember the scope examined as well as the sources cited. A new candidate can displace the highest-ranked one. A new exception can defeat a negative finding without changing a single cited passage.

Which parts of the derivation can survive unchanged? For each use, recover the inputs that matter to it, including context, permissions and any selection among alternatives. A computation can be reused if these inputs and the operation still give the required result. Check separately whether the premises it helped establish still hold. [What if only the heading changes?](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange5---archetypal-grounding)

#### KCAE.CHANGE:4.2 - Construct a candidate generation without disturbing readers

For a repeated service, assign a generation identifier to a coherent source snapshot and the derived views prepared against it. A manifest identifies source membership, editions, extraction and representation configurations, and each view's ready, unavailable or limited status. It need not duplicate the complete data, but it must resolve exact reads and state what a route can search.

Build new or changed units, remove deleted membership, update structural links and recompute context-dependent units. Reuse an embedding only when the required source/context and embedding-space conditions still hold. A change of model, preprocessing, vector dimension or comparison convention can require a new compatible index. Mixed spaces do not become comparable because their numeric dimensions happen to match.

Persist the candidate. After closing it, open a fresh instance, query it and follow each required kind of return to the source. This can reveal missing files, omitted metadata and incompatible serialization. Check required view membership, exact return addresses and representative changes. If a view fails, work back from the promised results. Which can the remaining routes establish in time? Make only those routes selectable and state what they cover.

#### KCAE.CHANGE:4.3 - Publish and read one coherent generation

Determine which updates the reader must see together. If a single transaction can cover all the data and keep the reader on the selected state throughout, use its isolation and commit guarantees. Across stores, find what prevents a reader from seeing only some of those updates. Listing a coherent set in a manifest still leaves open when its members can be read together.

One workable construction uses immutable generation-specific objects and namespaces. Build and durably store all objects needed for a declared route. Check that a reader can resolve them. Then atomically change a small catalogue pointer to the new manifest using a store that supports that operation. Protect the selected generation against collection when acquiring the pointer, or acquire protection and verify availability before use, retrying on loss. Pass that generation through search, open and pagination. Use that choice throughout the read. Fetching “latest” afresh can join an old search result to a new passage. This claim depends on immutable names, durable objects, an atomic pointer operation and preserved objects during a read. Test these assumptions in the chosen stores.

Use an expected previous pointer or equivalent compare-and-swap when concurrent publishers are possible. A publisher that loses the race must reconcile its source basis. Blindly installing its older candidate can regress currency. Preserve old objects while readers still hold them, through bounded read leases, reference tracking or a declared retention interval with an explicit expiry response. Garbage collection must not silently break an in-flight read. [Try a reader who spans the change](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange5---archetypal-grounding).

If those facilities are unavailable, a maintenance interval with unavailable service during installation is a legitimate simpler construction. State that availability tradeoff. Do not claim atomic continuous service merely because the individual store updates usually finish quickly.

#### KCAE.CHANGE:4.4 - Separate historical coherence from current authority

Could a reader search one edition and open another? [Check which materials must stay together throughout the read](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange43---publish-and-read-one-coherent-generation). A perfectly consistent historical collection can cease to govern today’s action. Is the reader explaining an earlier decision, making a current recommendation or comparing editions? Check which version applies at each relevant time. If the basis for acting has changed, [reconsider the uses that depended on it](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/08-a-10-1---revalidate-affected-uses-when-a-relied-on-source-ch.md#a10144---confirm-direct-reliance-before-following-reach). Tell readers who could still rely on an old answer where it ceases to apply and what they can use instead, if known.

If a view fails, find another route to the evidence for the current answer. Work back from the reader’s question to the evidence this route must deliver and when the reader needs it. Check who may obtain and pass it on, and which sources or services must still be provided under the agreement, if any. Advertise the route’s scope. If no adequate current route remains, return an availability limitation. Keeping an old generation online restores a service. [Which rule governs the action?](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange5---archetypal-grounding)

If users edit sources while the prepared view lags, either construct a new snapshot before serving those edits or expose a delta layer: exact current additions and changes plus tombstones for removed old material, with an explicit combined membership and conflict rule. The merge must remove obsolete hits and open the selected current edition. A silent mixture of edited files and an old index is not an incremental profile.

#### KCAE.CHANGE:4.5 - Handle deletion and permission change explicitly

Source deletion can mean removal from current membership, withdrawal of a claim, retention expiry or access revocation. Obtain that meaning from the source policy. Keep authorized historical material only when retention permits it. Purge or quarantine prohibited copies in indexes, caches, summaries, logs and memory according to that policy. Removing one search row is not a complete deletion procedure.

Where a provider removes index entries eventually, enforce current membership and permission at result release and source opening as well as at query filtering. A stale candidate identifier must not expose withdrawn content. Overfetching and post-filtering can change recall and latency. Measure that cost. Rechecking permission still leaves a time-of-check/time-of-use question. Use the source service's enforcement at the read or action when immediate revocation matters, and state any remaining race rather than claiming universal instantaneous revocation.

A permission cache has its own allowed age. Pinning a source generation fixes what the request refers to. Check the reader’s current permission separately for each operation, even on a retained historical object.

**May we still use an answer already delivered?** Check the terms for the particular acts. Can the recipient keep the finding, rely on it for this decision, show it to someone else or obtain another reading? Which of these does the task require? Losing access to the source can leave an earlier finding usable. Permission to keep a copy alone settles none of the other questions.

**What must we obtain before access ends?** Start at the later decision. Which situations could the recipient still face? Include changes between the last permitted reading and the decision. Group situations by everything the recipient will be able and permitted to tell apart then. For a definite answer, look for two situations in a group with different answers. For action, identify the permitted moves that would work in each situation. Is there one common to the entire group? Different pairs may each allow a common move yet leave none for the group.

Where the evidence falls short, work back to the last opportunity to get more. If an enquiry changes only what the recipient knows, which distinctions must it supply? For a finite choice with no common move, take one situation ruling out each move. Any adequate request must prevent all those situations from still looking alike at the decision. What if the [reply can open another way to act](../sie/29-sie-9---connect-a-receiving-use-through-a-semantic-interface.md#sie951---when-does-the-desk-need-the-certificate) or the delay can close one? Establish the available moves afresh for each possible reply before ruling out the enquiry. For simultaneous enquiries about fixed facts, try the permitted combinations. Test every possible joint reply, including silence where possible. Regroup all outcomes by what the recipient can tell at the decision, including what they may learn of the reply. Test each group together even if the enquiry returned different replies that look alike to that recipient (§5.1). A request that splits one troublesome group can leave another intact. It suffices to settle the required answer or leave a common action in every resulting group, provided the recipient can establish it, the decisions are independent and the remaining work is assured. [How much must the source reveal?](20-kcae-compose---connect-contributions-to-a-feasible-whole-res.md#kcaecompose42---establish-the-connection-not-just-the-adjacency)

For successive decisions, a later recipient can miss a distinction the earlier reader could make. At each decision use one rule based on what the recipient can tell. Check that the rule works in every situation still possible on those grounds, even across different earlier replies. Check the instructions together, including what happens if an enquiry changes access or uses up the time to act. If circumstances can still change without warning, try to secure a guarantee covering what the recipient will rely on through the time of use. Check what could still defeat that guarantee and whether the recipient can obtain it in time and rely on it under the applicable rules. Other options are to arrange an authorized later check or find a move that works through every change still possible. [When could a confirmation suffice?](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange51---what-to-obtain-before-noon)

Check the recipient’s obligations, including any requirement to examine the source again. If the source must stay open to satisfy one, secure that access or report the unmet obligation. Before a fresh delivery, [recheck the uses that depend on what changed](../sie/33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie1347---reopen-changed-reliance-and-reconnect-the-result).

#### KCAE.CHANGE:4.6 - Test update, recovery and dependent use

**Before removing a selection rule**, recover what it admitted and what it kept out. For a selection that admits exactly the items passing all the filters, find the full set of tests each item failed. With the tests unchanged, an item passes the remaining filters exactly when every test it failed has been removed. If the old search stopped at the first failure, establish the outcomes of any remaining tests that still matter. Dropping one test at a time can therefore miss additions that require a joint change. If conditions change as well, apply the new rules together to the source population. If places are limited, which old or new results could now displace one another? Check also what the old selection caused someone to observe or retain. Can a later inquiry still obtain that evidence under the new arrangement? [Try the return to the source](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange52---what-the-old-search-left-out).

For each promised result, vary a premise it needs. Change source membership, content, context, unit boundaries, availability and permission separately and in combinations that can affect the result. Locate the operation that switches readers to a new generation. Interrupt on either side of it, reopen from persisted state and read across the switch. Which generation, service and source should each reader get? Choose the failures to test from the actual architecture.

Compare incremental and fresh construction on a stable input. For deterministic representations, compare exact membership and expected values. For stochastic extraction or approximate retrieval, compare the intended semantic and retrieval properties with recorded variation. Byte inequality is not automatically a defect, and job completion is not equivalence. Repeat questions whose answers depend on the change and unchanged controls that should retain their result.

Follow both the recorded dependencies and any change in the set searched or compared into cached assessments, composed relations, deliveries and episode memory. For each dependent result, which grounds still hold for the required use? If a different derivation supports the same answer, check whether the task also requires the original evidence or fresh work. Before counting two supports as independent, trace them back through the selections, observations and rules they used. Repeat affected work or withdraw what no longer has adequate support. Tell previous recipients which choices to reconsider while they can still act. [What if two reports used the same match?](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange52---what-the-old-search-left-out)

### KCAE.CHANGE:5 - Archetypal Grounding

**Which rule may the operator use?** CedarBench revision 8 adds a destination-certification condition to automatic resend, relocates the procedure and removes an old workaround. Even the table whose wording survives has a new heading. Moving an unchanged clause from “general availability” to “obsolete compatibility” would leave its block hash unchanged. Recheck the clause’s scope and recompute representations that use the heading. A vector computed from the clause alone might remain reusable with the same model and settings while the address and the recommendation both change ([§4.1](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange41---detect-changes-at-the-relevant-dependency-boundaries)).

Suppose CedarBench stores the source objects, lexical index and vectors in separate services. Revision 8 passes its checks for source reading and lexical search. Vector construction fails. If exact and lexical search meet the service obligations, publish those routes and make the vector limitation explicit. For a use they cannot serve, check whether an authorized direct scan or a verified unaffected subset can supply the required evidence in time. Say which questions still lack timely evidence and which service obligations, if any, remain unfulfilled even where the reader received an answer. A revision-7 vector hit cannot authorize revision-8 operation. Recheck any pending advice about automatic resend. Revision 8 makes it conditional on destination certification ([§4.4](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange44---separate-historical-coherence-from-current-authority)).

Suppose publication stops after the new index is written but before the catalogue changes. New readers still open revision 7. After the switch they must find the promised routes to revision 8 even if the publisher stops immediately. A reader who started a search on revision 7 can follow its results to that same revision while the read is protected and still permitted. After expiry, stop the read or start it anew. Returning the new paragraph for an old result could silently change its conditions of use ([§4.3](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange43---publish-and-read-one-coherent-generation)).

A historical analyst can request revision 7 if retention and permission allow it. Its exact reader remains valid for that named inquiry. If the source store forbids retained copies after withdrawal, do not rely on such a copy. Check whether a permitted source can still provide a fresh reading. If none can, report the access limit even for the historical request. If one analyst alone loses the right to read it, deny that reading even while others may continue. See the [change to the service](26-kcae-application-1---constructing-access-for-cedarbench-supp.md#kcaeapplication16---a-changed-source-and-a-failed-view).

#### KCAE.CHANGE:5.1 - What to obtain before noon

Suppose the revision 8 operator can consult the certification register until noon and must decide on a resend at four that afternoon. All other conditions are met. Suppose the procedure accepts a confirmation that guarantees certification through four and lets the operator keep and use it. Obtain that confirmation for the specified destination before noon. A report that the destination qualified at eleven would leave open a later withdrawal. If the procedure requires a fresh check at dispatch, even a confirmation covering the day leaves that check due. Arrange an authorized check at four or withhold the automatic resend.

Suppose instead that the decision passes to the next shift. Whether the register gave the operator a lasting confirmation or just a reading, the operator may pass on only the register entry as of eleven. The next shift sees the same entry in both cases. It has no other information about certification, even about whether anyone obtained a guarantee. Can the next shift rely on continued certification? A withdrawal after eleven and continued certification can still look alike to that shift. Arrange for the register to give it a usable confirmation in time. If the order permits a supervised procedure in either case, that can settle how to proceed while the question about certification stays open ([§4.5](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange45---handle-deletion-and-permission-change-explicitly)).

#### KCAE.CHANGE:5.2 - What the old search left out

An audit now covers provisional as well as final receipts and accepts both local and destination identifiers. The old search required a final receipt and a local identifier. A provisional receipt bearing only a destination identifier failed both tests. Neither change on its own would find it. Reopen the source population under both changes. If the system discarded provisional receipts, try the issuing desk. A wider search of the retained list cannot recover them. Finding a provisional receipt can also leave final acceptance open.

The dispatch log and the auditor’s report both name the same missing item. Both used one table to translate the destination’s identifiers. A correction may exchange two entries in that table. Recheck both accounts and the search that had found no matching receipt. Suppose we can still establish independently that the destination accepted exactly two distinct items from this batch of three by the deadline. One item was missing then. To decide which, seek the original association between the two identifiers for each disputed item or a receipt independent of that table. A permitted repeat of the entire batch with effective duplicate suppression might complete the delivery without identifying which item was missing at the deadline ([§4.6](22-kcae-change---keep-source-reading-and-derived-views-coherent.md#kcaechange46---test-update-recovery-and-dependent-use)).

### KCAE.CHANGE:6 - Bias-Annotation

Successful happy-path refreshes can hide cross-store races. Test interruption and denied access as ordinary states. Desire to avoid rebuilding can make dependencies artificially narrow; inspect contextual changes outside the unchanged block. Conversely, invalidating everything can make maintenance unaffordable; retain results on a sufficiently specific surviving basis.

### KCAE.CHANGE:7 - Conformance Checklist

Is the source snapshot stable? Are contextual and configuration dependencies included? Can a freshly loaded instance read the prepared generation? What operation makes it selectable, and which store guarantees it? Does one reader remain on one generation? Can historical coherence be distinguished from current authority? Are deletion and permission enforced at the relevant operations? Have dependent judgements received dispositions?

### KCAE.CHANGE:8 - Common Anti-Patterns and How to Avoid Them

A manifest is not a distributed transaction. A hash of one block is not a hash of its meaning. A successful refresh is not proof of fresh-build equivalence. Rollback does not reinstate superseded authority. Deleting an index entry does not necessarily delete provider-held content or prevent eventual stale hits; enforce the source policy throughout the data lifecycle.

### KCAE.CHANGE:9 - Consequences

The service can remain useful during partial refresh without hiding its limits. Generations and retained dependencies cost storage and engineering effort. Small installations can choose a frozen snapshot or a maintenance interval instead. Coherence and currency remain separate properties across every profile.

### KCAE.CHANGE:10 - Architectural Rationale

Immutable content plus a controlled selection operation reduces a many-store consistency problem to a smaller publication boundary, under explicit assumptions. Dependency-specific invalidation preserves affordable reuse. Separate permission enforcement prevents an otherwise useful historical snapshot from extending a revoked grant.

### KCAE.CHANGE:11 - SoTA-Echoing

CodeNib's versioned code-corpus construction and update experiments motivate separate checks for source/view identity, persistence and fresh-build comparison; its code results do not establish correctness for another corpus. SQLite documents guarantees within its own database. OpenAI's retrieval documentation distinguishes asynchronous ingestion and eventually consistent removal. KCAE.Profiles:3 uses those bounded capabilities without extending one store's guarantee across a composition. Reopen this construction when the source or provider changes its durability, deletion, namespace or transaction semantics.

### KCAE.CHANGE:12 - Relations

KCAE.SOURCE supplies source identity and context dependencies; KCAE.INDEX supplies view configurations; KCAE.DELIVER consumes pinned reading; KCAE.MEMORY consumes invalidation; KCAE.EVAL compares changed behavior. The receiving domain supplies the authority policy that determines what governs current action.

### KCAE.CHANGE:End
