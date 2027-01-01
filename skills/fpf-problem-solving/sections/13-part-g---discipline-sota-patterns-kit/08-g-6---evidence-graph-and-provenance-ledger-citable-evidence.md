## G.6 - Evidence Graph and Provenance Ledger: Citable Evidence-Provenance Paths

> **Type:** Evidence and provenance pattern
> **Status:** Stable
> **Normativity:** Normative where conformance rows say so; examples and SoTA rows are informative guidance.

### G.6:1 - Problem Frame

Use this pattern when even one recipient needs a stable reference to a chain of facts, such as a measurement, an acceptance judgement and a decision. Start with the conclusion that user wants to check. Follow the reasoning back to its premises. For a decision based on observations, trace what was actually observed, how it was judged and what the decision maker used. A request about one step may need only part of this account.

**Primary `EntityOfConcern`.** G.6 concerns an addressable provenance representation: one `EvidenceGraph`, its `PathId` or `PathSliceId`, and any ledger entry that makes the path replayable. G.6 governs path identity, slicing, citation and refresh of the representation. The represented facts remain governed by their subject patterns.

**First useful move.** Identify the claim being relied on or the particular use to check. Read the cited reason, find the observation or earlier conclusion it uses and follow the account back to its source (§4.3). If there is no citation, start from the activity that could have supplied the result and check what reached the user. List the exact object refs and direct relation refs needed to replay the claim or use. For each relation, identify the rule that governs it and cite the claim that it holds. Only then draw the path. Keep an unresolved relation as a gap; do not turn it into a graph edge asserted as obtaining.

**What goes wrong if missed.** Reading a graph as proof of the facts it depicts can make an unperformed method look like Work, a co-listed System or entity look like a participant or Work performer, a carrier look like a produced result, a measurement or verdict look like generic evidence, or a provenance edge look like the world-side relation itself.

**What this buys.** A downstream user can cite one path and recover its supporting facts, their qualifications and the direct relations that connect them. A changed premise can be traced to every dependent path within the established coverage.

**When to use a different pattern.** For a missing fact or relation, use the subject pattern in §4.1. A request to show where the evidence stops can end with the supported part and the gap. Use A.10 alone for a local source-to-use account that needs no addressable chain.

Here `path` means a path in a descriptive provenance graph, not an action route.

### G.6:2 - Problem

Large projects often need to cite a chain that crosses measurement, evaluation, aggregation, production, publication, and later use. Relying on the chain can lead to a wrong conclusion if a reader takes the graph as grounds for a fact that its subject rule has not established.

The common failures are:

1. **Edge-to-fact inversion.** A drawn edge is treated as proof that work, participation, production, measurement, evaluation, or use occurred.
2. **Generic relation fallback.** Labels such as `verifiedBy`, `validatedBy`, `measuredBy`, `producedByWork`, or `evidences` replace the exact direct relation and its governor.
3. **Result collapse.** Subject result, result episteme, carrier, outcome, assurance, and later decision become one generic result node.
4. **Declaration-to-runtime collapse.** A `MethodDescription`, operation signature, policy, clause, or plan is read as an actual run and its bindings.
5. **Hidden crossing.** A path silently crosses context, reference plane, edition, source order, or currentness window.
6. **Incomplete refresh reach.** A changed premise prompts a global rerun or a repair of only the first located slice because its actual dependent paths have not been identified.

### G.6:3 - Forces

| Force | Tension this pattern resolves |
| --- | --- |
| Compact citation versus the represented facts' governing rules | One path is easy to cite, but each represented fact and relation must remain with its exact governor. |
| Graph readability versus ontic force | Nodes and edges make a chain legible; their presence cannot make any represented relation obtain. |
| Result continuity versus result collapse | A path may connect measurement, evaluation, aggregation, and decision while preserving every local result and result episteme. |
| Reusable declaration versus performed occurrence | Methods, descriptions, policies, and clauses may be cited, but dated work and actual bindings remain separate. |
| Cross-context reuse versus hidden loss | Bridges, editions, time windows, source order, and currentness remain visible at the path slice that depends on them. |
| Refresh locality versus stale reliance | One changed premise may affect several paths; complete dependency coverage excludes unrelated paths without losing a dependent use. |

### G.6:4 - Solution — cite independently governed objects and relations

Create an `EvidenceGraph` only after the relied-on claim or bounded use and its supporting objects have been recovered. In this declarative, addressable representation, each node record cites one independently governed object. Each asserted edge record cites one independently established direct relation. `PathId`, `PathSliceId`, and the provenance ledger add citation and refresh locality, not world-side facts.

#### G.6:4.1 - Subject-pattern map

| Represented claim or object | Subject pattern before G.6 represents it |
| --- | --- |
| Reusable method, generic participants, parameters, effects, and conditions | `A.3.1` for the exact `U.Method`; `A.3.2` for its `U.MethodDescription` |
| Dated Work, contributions attributed to particular Systems, enactment, resources and participation | `A.15.1` for independent Work admission. Use `A.13` for each System credited at the scale of the performance claim. Use `F.6` and `A.2.1` when the path attributes a contribution under a stated assignment. Cite the direct participation or resource relation and `A.6.1` for operation-application bindings as applicable. |
| Production or inception of an entity or episteme | one exact local A.15.PROD claim when its entry condition is met, or a direct subject predicate under its own pattern |
| Measurement result and its measurement-specific basis | `C.16` |
| Acceptance-clause application or other runtime evaluation result | `G.4` or the exact formal, conformance, diagnostic, causal, comparison, selection, gate, or decision governor |
| Work-resource aggregation result | `B.1.6` |
| Durable episteme that states a local result | `C.2.1`; it remains distinct from the domain result |
| Outcome, later action, acceptance, gate passage, permission, or decision | its exact work and domain governor, including `C.11` or `A.21` when applicable |
| Source publication, carrier, copy, extraction, or publication occurrence | `E.17` for a source-backed face and source return; `E.24.PUB` for an obtaining publication occurrence; the direct rule for each copy, extraction or source relation |
| Representation correspondence | `C.29` for a mathematical representation. To check what a reformulation lets a reader recover, compare the two accounts under `A.6.3.RT.OE.LR` §4.4.1. |
| Correspondence, loss or transfer | `F.9` for source-local meanings, `C.3.3` for kinds, `G.7` for calibration. Check the inference under the rule for the receiving use. |
| Transformation-flow structure distinct from performed work | `E.18` and `E.18.2` |
| First evidence/status use, provenance and bounded reliance, currentness, or assurance | `A.2.4`, `A.10`, `B.3.4` or `B.3` respectively. Use `G.11` for refresh. |

If the subject pattern or relation cannot be recovered, record an unresolved gap in the path and leave the edge unasserted.

Do not add a local `U.EvidenceRole` or turn proof, measurement, benchmark, source, or status labels into system-role kinds. For any claim that a producer, verifier, laboratory, issuer, or maintainer participates, recover the exact direct relation, the participants it declares, and the place each actual participant fills. Other nearby facts—for example, a local system-role kind, assignment, Work occurrence, responsibility, authority, or permission—are separate and may be cited only when they independently obtain; none establishes participation. Do not infer that a passive laboratory or produced entity performs Work merely because the path cites it.

**Work recovery and compact citation.** Cite dated `U.Work` on its independent A.15.1 admission. Identify under A.13 the System or Systems credited at the scale of each performance claim carried by the path. A dated record can establish a shift’s inspection while the identity of the member who inspected a page remains unknown. If a required attribution is unresolved, record that gap and retain the independently established Work node and the uses it supports. If the occurrence itself lacks sufficient grounds, record the Work gap. Include an assignment occurrence and obtaining F.6 relation when the path attributes a contribution under that assignment. G.6 uses these subject results without re-admitting the Work or retesting the assignment’s identity, holder, classification and interval coverage. Co-listing an assignment and a Work occurrence supplies no ground for attributing one to the other.

#### G.6:4.2 - EvidenceGraph as a representation

An `EvidenceGraph` is a typed directed graph used for provenance citation and replay. It can show just the part needed for a claim, including everything on which that part relies (§4.3). Check how each relation is represented. If a judgement uses a measurement of a particular batch under a particular revision of a procedure, keep those participants together in the same assertion. Separate lists of batches and revisions can suggest combinations nobody used.

Minimal graph fields:

```text
EvidenceGraph:
  EvidenceGraphId
  ReliedOnClaimOrBoundedUseRef
  BoundedContext
  ReferencePlane
  RepresentedNodeRecords
  RepresentedRelationEdgeRecords
  TimeWindowOrPolicy
  SourceCurrentnessRefs
  BridgeOrLossRefs
  EditionOrPolicyRefs
  GraphPathAddressingRule
  C29RepresentationRefs
```

A node record is a projection:

```text
RepresentedNodeRecord:
  GraphNodeId
  RepresentedObjectRef
  ObjectKindAsGoverned
  SubjectPatternLocator
  ContextEditionOrTimeQualification?
  RepresentationRef
```

Node records use the object kinds and subject patterns in §4.1. Each cited Work occurrence uses its independently established A.15.1 reference. Include the A.13 references for the contributions credited on this path and F.6 references for any claimed performance under a particular assignment. Co-listing creates no relation among the cited objects.

An asserted edge is also a projection:

```text
RepresentedRelationEdgeRecord:
  GraphEdgeId
  DirectRelationRef
  DirectRelationKindRef
  ActualParticipantRefs
  SubjectPatternLocator
  ObtainingClaimRef
  ContextEditionOrTimeQualification?
  RepresentationRef
```

Before the edge enters a relied-on path, the exact direct relation must already be established under its governor. The edge must reference each participant in the position it fills in that relation; adjacency, direction, shared identifiers, timestamps, source order, or visual layout cannot supply them. `RepresentationRef` points outward to the applicable C.29 correspondence when that correspondence is current.

G.6 defines no fallback core edge vocabulary. Legacy or display labels such as `verifiedBy`, `validatedBy`, `measuredBy`, `producedByWork`, `derivedFrom`, `usesMethodDescription`, `citesSource` or `evidences` are navigation prompts. Recover the exact direct relation and its governor before asserting an edge as obtaining.

#### G.6:4.3 - PathId and PathSliceId

Bind the citation to the exact graph edition, represented relations and qualifications used. A `PathId` identifies one claim-local path inside an `EvidenceGraph`. A `PathSliceId` identifies the same path under a declared time window, reference plane, bounded context, edition, bridge, policy, or selected object/relation subset.

To choose the contents of a slice, work back from the inference its recipient must replay. At each step, [compare the claim supplied with the premise needed](../07-cluster-a-v---constitutional-principles-of-the-kernel/08-a-10-1---revalidate-affected-uses-when-a-relied-on-source-ch.md#a10142---compare-the-source-at-claim-size). Compare the subjects, conditions and editions. Where they differ, follow the copy, translation or change in the work. Check on both sides the particular fact the inference needs. Give the correspondence or transformation and the grounds for using the earlier result here. For several sources, recover the rule that combined them. Set one contribution aside and try establishing the conclusion from the others. Check combinations of omissions too. You may be able to dispense with either source but still need at least one. Trace shared inputs back to the same observation or assumption. Check the conditions for using the contributions together at each point where their paths meet. For a claimed guarantee, could everything cited still hold while the conclusion fails? For a statistical claim, recover the assumptions and uncertainty needed for the stated inference. Supply the missing support or narrow the conclusion.

**What follows from a path?** Suppose two records point to the same conclusion. If both are required, withdrawing either defeats this argument. If either suffices, withdrawing one leaves another way to the conclusion. An unlabelled drawing can look identical in the two cases. Recover the connections from the calculation, instructions or reasoning that governed the work. For a historical question also establish which evidence the performer actually used.

**How to check many such dependencies.** Consider a finite calculation with no circular steps, where extra support cannot defeat an inference. First check that each step depends only on which of its premises are available. Can each premise serve all the places you intend to use it, with the same meaning and under compatible conditions? If two individually justified steps can require different values of the same unknown, fix one admissible combination throughout the calculation and repeat across the remaining possibilities. You can represent alternative and joint derivations as a Boolean circuit, as in [ProvSQL’s Boolean interpretation of query provenance](https://provsql.org/docs/user/semirings.html). Mark each premise available or unavailable for the argument under examination. Use AND where all inputs are needed and OR where any one suffices. For other such rules with finitely many premises, list all sufficient combinations or just the minimal ones. For a short list of premises, try subsets in order of increasing size, starting with the empty set. Apply the inference rule to each. Once a subset suffices, skip all its supersets if you need only the minimal combinations. Each sufficient combination includes a minimal one, and adding premises to a sufficient combination keeps it sufficient. Require all members of a minimal set together (AND) and accept any such set (OR). Work forward from the premises. Each step then tells you whether the cited derivation is available, within the alternatives represented. Reuse the same mark at every occurrence of a shared premise. If support is uncertain, compare the combinations consistent with the evidence. Failure to derive the claim this way does not by itself refute it. If new material can overturn a conclusion, apply the rule for that evidence as well (§4.5).

Use this compact record:

```text
PathCitationRecord:
  ReliedOnClaimOrBoundedUseRef
  EvidenceGraphRef
  PathId
  PathSliceId?   // when citing a slice or when required by the receiving use
  BoundedContext
  ReferencePlane
  RepresentedObjectRefs
  RepresentedDirectRelationRefs
  SubjectPatternLocators
  SourcePublicationAndCarrierRefs
  C29RepresentationRefs
  TimeWindowOrFreshnessPolicy
  SourceCurrentnessRefs
  BridgeOrLossRefs
  EditionOrPolicyRefs
  DownstreamWorkRef?
  ExactDownstreamUseRelationRef?
  A10RelianceDispositionRef?
  NotCarried
  UnresolvedRelationGaps
  ReopenTrigger
```

`NotCarried` names the stronger claim or use at issue that the path does not establish. Recover the exact premise, reference, operation-argument, decision-use, or other direct relation for actual downstream use. If the use asserts dated `U.Work`, cite its independently admitted A.15.1 Work ref and A.13-qualified performer refs. Add attribution refs only when the use expressly relies on the claim that the Work was performed under a stated assignment. Path availability or citation alone does not establish that use.

#### G.6:4.4 - Provenance ledger

A `ProvenanceLedger` indexes `PathCitationRecord` entries for citation and replay. Its object and relation indexes let a user find paths that cite the same basis.

```text
ProvenanceLedger:
  LedgerId
  EvidenceGraphRef
  PathCitationRecords
  RepresentedObjectIndex
  RepresentedDirectRelationIndex
  SourceOrderPolicy
  CurrentnessPolicy
  PrivacyOrDisclosureBoundary
  RefreshScopeRule
```

Use a ledger when even one recipient needs to find these paths again by object or relation. A direct citation may suffice for a known path.

#### G.6:4.5 - Refresh and source return

When a cited object, direct relation, governor, source, bridge, representation correspondence, edition, policy, time window, currentness result or reliance boundary changes, start at its node or relation-edge projection if known. If the index omits it or the change affects what entered the record, use A.10.1 §4.4 to check other uses and the selection that led to the retained evidence. Identify the exact changed claim or condition and the receiving use it may alter. Use the represented-object and direct-relation indexes to locate other `PathId` or `PathSliceId` values that consume the same basis. Treat the first slice as a starting point. Check for other uses of the changed basis before concluding how far the change reaches.

For each candidate path, recover the actual premise, evidence-use, operation-argument or other direct use under its governor. Follow that dependence while a receiving claim, its grounds, an action or a required check can change. A shared calibration, causal assumption or source conclusion can affect several otherwise separate paths; include each affected use. Common storage, a citation or graph reachability alone establishes no such dependence. When a changed source requires discovery beyond an adequate existing index, use A.10.1 for its bounded search, direct-use test and coverage limits. An unsearched or unresolved branch is a limit on the conclusion, not an unaffected branch.

Retain independent results and their qualified paths. For an affected branch, return to the subject pattern to determine whether the available basis supports the same result, a narrower use, a changed result or a scoped gap. If a represented relation no longer obtains or its required support is unavailable, remove it from the relied-on path or mark that gap; keep earlier citations resolvable to their original basis. G.11 uses the resulting dependency scope to decide which refresh actions, if any, are needed. Updating a projection does not establish a replacement relation or perform that Work.

#### G.6:4.6 - Declarative representation discipline

`EvidenceGraph`, `PathId`, `PathSliceId` and `ProvenanceLedger` identify the governed accounts a reader can inspect. When a needed account is missing, return to its subject pattern.

| Current phrase or artifact | Required recovery before G.6 representation |
| --- | --- |
| method, protocol, algorithm, clause, or policy | exact reusable declaration; when the path cites dated Work, recover it separately under §4.1; when it cites actual operation bindings, recover them under A.6.1 |
| work trace, run, test, audit, measurement, or evaluation | independently admitted dated Work ref and A.13 refs for the contributions the path attributes at the indicated scale (§4.1). Enacted Method, resources, exact direct participation facts, and A.6.1 binding facts remain separate; expose an assignment occurrence and obtaining F.6 relation only when the path expressly relies on the claim that the Work was performed under a stated assignment |
| produced carrier, model, report, or episteme | exact produced entity and either its subject-specific direct production relation, when the subject pattern declares one, or the one local A.15.PROD production-work or inception claim that the current use needs |
| reading, score, verdict, estimate, aggregate, diagnosis, or outcome | exact domain result and direct governor; distinct C.2.1 episteme when durably stated |
| publication, view, export, or graph rendering | exact source relation, E.17 source-backed face, E.24.PUB publication occurrence, and C.29 representation correspondence when each is current |
| evidence, provenance, currentness, reliance, or assurance | A.2.4 for evidence use, A.10 for provenance and reliance, B.3.4 for currentness, G.11 for refresh and B.3 for assurance |
| later acceptance, gate, release, or decision | its local result and exact later-use relation under their direct rules; dated Work admitted under §4.1 when that occurrence is asserted |

#### G.6:4.7 - Extension wiring without core drift

Selector, benchmark, assurance, refresh or telemetry patterns may require additional pins in `PathCitationRecord` and cite `PathId` or `PathSliceId`. Each added record names its represented object or direct relation and governor.

`G.5` may cite a path for selector explanation, `G.9` for benchmark replication, `G.11` for local refresh, and B.3 for an assurance input. Their selection, benchmark, currentness, and assurance results remain their own.

### G.6:5 - Archetypal Grounding

**Which edition did the indexer check?** Suppose an archive needs to establish that an index takes readers to the intended passages of a translated catalogue. The translator approved the text of edition 2 and the indexer checked the references against edition 1. Both actions can be traced. For joint use, recover what connects the indexed references to the passages the reader will see. Start with the passage an entry pointed to in edition 1. Compare its subject and wording with the passage reached by following that entry in edition 2. A page can keep its number while the relevant discussion moves. Check every reference in scope directly or establish a correspondence covering them all. If it covers only some of them, carry that scope into the citation. To answer the narrower question of which text the translator approved, the translator's record alone may suffice.

#### G.6:5.1 - Measurement, acceptance, and decision

How could another reader trace a decision back through an evaluation to the observation it relied on? Identify the work that supplied each result, the claim stating it and the relation by which the next piece of work used it. In this pressure example, a measurement team performs dated C.16 measurement Work with bindings for the pressure measurand, detector, calibration, model, input quantities and uncertainty propagation. A distinct C.2.1 episteme states the pressure measurement result.

The evaluation team binds that result episteme to the pressure input of a G.4 acceptance clause. The uncertainty interval straddles the limit and the evidence permits both an admissible pressure and a pressure above the stated upper limit. Under the declared rule this `EvaluationWork` returns `unknown`. Another C.2.1 episteme states the verdict.

Suppose postponement is the preferred eligible option under the decision rule. The decision maker performs C.11 decision Work, uses the verdict episteme as a premise and chooses to postpone. For all three Work occurrences, the performer and Work references are independently established under §4.1.

G.6 may give this chain one `PathId` only after the measurement, work, binding, result, episteme, clause-application, premise, and decision relations are independently established. Its nodes keep raw detector output, indication, actual pressure, measurement result, verdict, and decision distinct. Its edges cite the exact relations; none produces the work, verdict, or decision.

#### G.6:5.2 - Resource aggregation

To trace a total, establish which contributions it uses and how it treats overlaps. Suppose two run totals include warm-up and the allocation rule counts each warm-up once. Trace both totals to the measurements and the work they cover. If both include the same occurrence, check how many times the aggregation counted it. Identify the inputs and their uncertainty, the work and overlap, the policy edition, the aggregation Work, its result and the statement reporting it, with their sources and references (§4.1). Time labels alone leave that overlap open. An emissions verdict remains separate.

For alternative sufficient sets (§4.3), suppose the rule requires at least two of three signatures. Check both signatures within each pair and accept any complete pair. Starting with all three valid signatures, losing one leaves the other pair. Starting with just two, losing one leaves no complete pair.

#### G.6:5.3 - Produced model and benchmark use

When a published benchmark cites a trained model, what establishes how the model was produced and what the later test measured? In this case a training team performs dated training Work with identified application bindings. When the account asserts inception or completion, it also cites one local A.15.PROD claim. For software used in the benchmark, read any [in-toto statement](https://github.com/in-toto/attestation/blob/v1.2.0/spec/v1/statement.md) by matching the artifact to a `subject` entry by digest and reading the [kind of assertion](https://github.com/in-toto/attestation/blob/v1.2.0/spec/v1/predicate.md) (`predicateType`). The optional `predicate` object supplies further parameters for that type. A [build provenance](https://slsa.dev/spec/v1.2/build-provenance) assertion concerns how the artifacts were built. To establish what the evaluator ran, inspect the run itself. Here the test log identifies the model actually loaded. Match it to the training output or establish the transformation between them and which version the claim concerns. Recover the metric, test conditions and limitations. An evaluation team performs benchmark-evaluation Work using the declared method and dataset edition, with the result governed by the benchmark. A C.2.1 episteme states that result. The path cites independently established performer refs for both Work occurrences. E.17 governs the model card's source-backed face and return to the selected claims, E.24.PUB their actual audience availability, and C.29 any consumed representation correspondence. When later use depends on edition or freshness, check currentness under B.3.4 and use G.11 for refresh.

A G.6 `PathSliceId` may cite that dependency chain for replication. The graph does not infer training from the model's presence, participation from a roster, evaluation from the protocol, superiority from the score, or deployment permission from the model card.

#### G.6:5.4 - Dashboard status cue

For the `Ready` entry in F.10:5.4, a release auditor asks which inspection supported the status for lot L. Follow the displayed entry to the signed check for that lot and drawing revision. If the dashboard was rebuilt from an earlier export, check which edition the query actually read. An auditor who must be able to repeat the lookup can cite the established query, source and status relations together with one G.6 path identifier. The applicable release rule supplies the grounds for any shipping decision.

#### G.6:5.5 - One calibration basis, several receiving paths

In a constructed inspection account, `Path-P1` connects measurement result M1 to acceptance result V1, and `Path-P2` connects M2 to V2. Both measurements use the same calibration qualification K through independently established relations. A later selection S uses both acceptance results. `Path-P3`, stored in the same publication, uses a different calibration and supports an unrelated result.

A correction to K first appears in P1's projection. The ledger's indexes also locate P2, and the receiving-use relations lead from V1 and V2 to S. Reconsider both branches and S under their subject patterns. P3 stays outside this reach because it does not consume the changed qualification. P1 and P2 cite the same K. Counting both paths supplies no independent corroboration. If the index cannot cover another receiving store, state that discovery limit and use A.10.1 when the receiving question needs that search.

The resulting G.6 account identifies the affected paths and their exact dependencies. G.11:5 continues this case through different branch outcomes and selection of the needed work.

### G.6:6 - Bias-Annotation

| Bias | Guard |
| --- | --- |
| Graph-authority bias | A node or edge represents an object or direct relation only after that object or obtaining relation has been independently established under its governing rule. |
| Generic-edge bias | Reject fallback `verifiedBy`, `validatedBy`, `measuredBy`, `producedByWork`, and `evidences` relations; recover the exact direct relation. |
| Result-node bias | Keep subject result, result episteme, carrier, outcome, assurance, and later action distinct. |
| Declaration-runtime bias | A method, description, policy, clause, signature, or plan establishes no occurrence or actual binding. |
| Provenance-as-truth bias | Origin and history support only their named bounded claim; provenance is not truth, safety, approval, or assurance. |
| Path-as-workflow bias | Graph path identity supports citation and refresh; actual work and transformation flow retain their subject patterns. |
| Ledger-process bias | The ledger contains replayable provenance records, not campaign status, review proof, or work-progress notes. |

### G.6:7 - Conformance Checklist

| ID | Check | Repair if missing |
| --- | --- | --- |
| `CC-G6-01` Exact use | Can the recipient replay the named claim or bounded use at its stated scope, or see which necessary relation remains open? | Work back to its premises under §4.3. Use A.10 alone when a local source-to-use account suffices and needs no path address. |
| `CC-G6-02` Object projection | Does every node cite an exact independently governed object, kind, governor, qualification, and representation ref? | Recover the object or record an unresolved gap; do not mint a graph-only world object. |
| `CC-G6-03` Relation prerequisite | Does every asserted edge cite one exact direct relation, its actual participants, governor, obtaining claim, and context? | Establish the direct relation first or remove the edge from the relied-on path. |
| `CC-G6-04` No fallback edge | Are legacy or display labels prevented from acting as universal relations? | Replace each with the exact formal, measurement, work, production, publication, representation, provenance, temporal, status-use, or later-use relation. |
| `CC-G6-05` Work boundary | For each represented Work, does the path cite its independently admitted A.15.1 Work ref and the A.13 refs needed for any particular performance the path attributes? Are assignment occurrence and F.6 refs included only when the path expressly relies on the claim that the Work was performed under a stated assignment, with a missing attribution recorded as a gap rather than loss of the Work node? Are Method, MethodDescription, resources, direct participation, and A.6.1 bindings separate? | Use A.13 and A.15.1 for the already-established performer and Work. Cite A.2.1/F.6 only when the path expressly relies on that attribution, A.6.1 for actual operation bindings, and the exact direct relation for every other participant claim. |
| `CC-G6-06` Result boundary | Are produced entity, subject result, result episteme, carrier, outcome, assurance, and later action distinct and independently identified under exact predicates? | Handle each through the exact predicates and assertions located in A.15.PROD, the domain result pattern, C.2.1, E.17/E.24.PUB/C.29, B.3, or the later-action source. |
| `CC-G6-07` Source and representation | Are source publication, carrier, copy/transform chain, and C.29 correspondence explicit when current? | Check the claim in the cited source and follow the transformations to what the reader sees. Correct the rendering or limit the use when it omits a needed distinction. |
| `CC-G6-08` Time and crossing | Are bounded context, plane, window, bridge/loss, edition, policy, source order, and grounds for currentness (B.3.4, G.11) visible where they limit use? | Add the exact refs or narrow/block the path slice. |
| `CC-G6-09` Provenance and use | Are A.2.4/A.10 evidence/status use, A.10 provenance/reliance, downstream work, and exact use relation separate? | Recover the direct use; path citation or membership is not actual reliance. |
| `CC-G6-10` Ledger boundary | Does the ledger index only already established objects and relations, with `NotCarried`, gaps, and local reopen triggers? | Remove process status, generic result fields, and fact-creating language. |
| `CC-G6-11` Affected reach | Does the refresh scope include every established dependent use that can change within the declared coverage, including uses of a shared premise on other paths? | Follow §4.5; retain independent paths, expose unresolved coverage and return each affected judgement to its subject pattern. |

### G.6:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Why it fails | Repair |
| --- | --- | --- |
| Edge as fact | Drawing or storing an edge is mistaken for an obtaining relation. | Establish the exact direct relation under its governor, then cite it through a representation record. |
| Universal evidence edge | `verifiedBy`, `validatedBy`, `measuredBy`, `producedByWork`, or `evidences` absorbs several relation families. | Replace the label with the exact formal, measurement, work, production, source, use, or other direct relation. |
| MethodDescription as run trace | Generic declarations acquire actual participants, time, or results by graph membership. | Cite the independently admitted dated Work needed for the claim. Follow §4.1 for contributions the path attributes to a particular performer. Keep Method enactment, resources, direct participation, and A.6.1 bindings separate; expose an assignment occurrence and F.6 relation only when the path expressly relies on the claim that the Work was performed under a stated assignment. |
| Generic result node | Measurement, evaluation, aggregation, episteme, outcome, and decision collapse. | Keep each local result under its domain governor and each durable assertion under C.2.1. |
| Provenance as result or assurance | A path or ledger row is read as truth, currentness, safety, permission, or acceptance. | Use A.10, B.3.4, G.11 and B.3 under their entry conditions, and state the exact local result under its applicable predicate and pattern. |
| Citation as actual use | A downstream record cites a path and is assumed to have used it. | Establish the exact premise, reference, argument, or decision-use relation; recover dated Work separately under §4.1 when the claim asserts that occurrence. |
| Workflow overread | A declarative path becomes a method or action route. | Handle Work under A.15.1 and transformation-flow structure under E.18; limit G.6 to representation and citation. |
| Global refresh or first-slice stop | A changed premise either reopens every graph or leaves another dependent path unchanged. | Recover all actual dependent uses within the covered scope under §4.5; retain independent paths and expose gaps. |

### G.6:9 - Consequences

Benefits:

* downstream records cite evidence-provenance paths without copying evidence tables;
* source, bridge, policy, edition and time changes reopen their full affected dependency scope while preserving independent results;
* evidence, assurance, causal use, status, gate, work, and publication claims stay in their subject patterns;
* scoped references let downstream users replay the provenance while limiting what they disclose.

Costs:

* path identity, node typing, and source-currentness refs add overhead;
* graph paths can look like routes unless declarative representation discipline is kept visible;
* users must resist treating one complete path as a complete downstream decision.

### G.6:10 - Rationale

A.10 recovers one relied-on claim, its source/provenance account and bounded reliance. G.6 adds stable path identity, slicing and shared citation. Its indexes help locate uses of a changed common basis; A.10.1 supplies further source-change discovery when needed, and G.11 selects refresh from the resulting scope.

That representational gain does not justify a second ontology of evidence edges. Work, participants, products, subject results, result epistemes, outcomes, sources, provenance, currentness, and later uses already have direct governors. G.6 therefore projects their exact refs and direct relations, and C.29 governs the representation correspondence when current. This makes a complex chain readable without allowing graph topology to create facts.

The ledger is likewise an index over established provenance, not a result store or process log. Show missing evidence for a relation as a gap. Redrawing the path cannot supply that evidence.

### G.6:11 - SoTA-Echoing

The table shows what G.6 adopts from the publishers’ editions current on 30 July 2026. Reopen an affected source-use decision when a new specification, Recommendation, maintenance change or replacement alters a relied-on identity, provenance, validation or use condition; follow the dependent-use return in :4.5.

| Exact source and source-use decision | G.6 use | Rejected overread | Direct source-change entry |
| --- | --- | --- | --- |
| [W3C PROV-O, Recommendation 30 April 2013](https://www.w3.org/TR/prov-o/) — **adapt** qualified provenance descriptions and stable entity/activity/agent references only as a representation discipline for exact FPF objects and direct relations. | `RepresentedNodeRecord`, `RepresentedRelationEdgeRecord`, the measurement-to-decision case, and `CC-G6-02/03` require every node and edge to cite an independently governed object or obtaining relation with its governor and qualification. | A PROV-shaped class, activity, agent, qualified association, or derivation does not establish FPF work, participation, production, result, truth, currentness, or later use. | Start with §4.2's node/edge rules, the measurement-to-decision path, and `CC-G6-02/03` if PROV-O's qualified-relation contract changes. |
| [C2PA Content Credentials Technical Specification 2.4, April 2026](https://spec.c2pa.org/specifications/specifications/2.4/specs/C2PA_Specification.html) — **adapt** asset/manifest identity, claim generator, assertions, ingredients/actions, signature validation, trust policy, and specification version for claim-bound content provenance. | `PathCitationRecord` carries source publication/carrier, C.29 representation, edition/policy, currentness, and `NotCarried`; if the model provenance depends on these credentials, use `CC-G6-07/08` to retain the exact content carrier, transform chain, trust regime, and version. | A valid manifest, visible Content Credential, ingredient chain, or authenticity mark does not establish truth of the represented world state, authorship beyond its exact assertion, work, safety, permission, or adequacy. | Start with those `PathCitationRecord` source/version fields, the produced-model carrier slice, and `CC-G6-07/08` when C2PA changes manifest/assertion identity, validation, trust, or version semantics. |
| [SLSA specification v1.2](https://slsa.dev/spec/v1.2/) with [in-toto Attestation Framework v1.2 and `Statement/v1`](https://github.com/in-toto/attestation/blob/main/spec/README.md) — **adapt** artifact subject, predicate type, producing context, inputs, authenticated envelope, verifier expectation, and versioned attestation separation. | For an attested benchmark path under `CC-G6-07/08`, identify training work, produced model edition, dataset/method edition, benchmark work/result, source inputs, publication/carrier, verifier context, and currentness. Keep those references replayable. | A signed statement, provenance predicate, SLSA level, or verification summary does not prove an uncited build/work/result relation, benchmark superiority, runtime safety, release approval, gate passage, or assurance. | Start with the attestation-bearing fields of that path slice, the produced-model/benchmark case, and `CC-G6-07/08` when the adopted SLSA provenance/verification contract or in-toto `Statement/v1` semantics change. |
| [W3C Verifiable Credentials Data Model 2.0, Recommendation 15 May 2025](https://www.w3.org/TR/vc-data-model-2.0/) — **adapt** credential subject, issuer, holder, verifier, status, context, and validity separation for a path that cites an independently governed credential/status use. | `PathCitationRecord` separates source/carrier/currentness refs, downstream work, exact use relation, A.10 reliance disposition, and `NotCarried`; where a credential supports a dashboard entry, apply `CC-G6-09` and require the status cue, query/use work, verifier or relying context, and actual reliance to remain distinct. | A valid credential, successful proof check, holder presentation, status value, or graph membership does not become claim truth, authorization, permission, gate passage, release, actual reliance, or assurance. | Start with those credential/status/use fields, the dashboard-status path, and `CC-G6-09` if VC 2.0 or its adopted status/validity contract changes. |
| Pineau et al., [*Improving Reproducibility in Machine Learning Research*, JMLR 22(164), 2021](https://jmlr.org/papers/v22/20-303.html), and Mitchell et al., [*Model Cards for Model Reporting*, FAT* 2019](https://doi.org/10.1145/3287560.3287596) — **adapt** exact method, dataset, metric, evaluation condition, version, limitation, and run-evidence disclosure as inputs to a replayable benchmark path. | For benchmark replay (§5.3), use a dependency-closed `PathSliceId` and `CC-G6-02/07/08` to keep model edition, training/evaluation work, dataset and method editions, local result, result episteme, source carrier, limitations, and currentness separately addressable. | A reproducibility checklist, model card, disclosed score, or limitation does not establish that training or evaluation occurred, that the reported result is current, that one model is superior, or that deployment is permitted. | Start with the model/benchmark slice fields, that worked case, and `CC-G6-02/07/08` if the adopted reproducibility or reporting contract changes. |
| [ISO/IEC/IEEE 15026-2:2022, *Systems and software assurance — Part 2: Assurance case*](https://www.iso.org/standard/80625.html) — **adapt** the separation between cited evidence and the structure, maintenance, and evaluation of an assurance case. | Name in `NotCarried` any stronger assurance claim at issue that this path leaves unsupported. Preserve any assurance result independently established under B.3. The subject-pattern map and §4.7 handle assurance under B.3, and `CC-G6-10` permits the ledger to index evidence paths without becoming an assurance result. | A complete-looking evidence path, ledger entry, confidence label, or signed carrier is not an assurance claim, safety result, readiness result, compliance result, or release confidence. | Start with `NotCarried`, the B.3 extension boundary, one assurance-input path, and `CC-G6-10` if the adopted assurance-case evidence or maintenance boundary changes. |

Start source return at the changed row's named fields, rule, case and checklist rows. Then follow §4.5 through every actual dependent representation and receiving use, including another row when it shares the changed premise. Preserve independently supported accounts. The applicable subject patterns establish any revised relation or result before its graph projection is updated.

### G.6:12 - Relations

* **Builds on:** `A.10` for source recovery, provenance, bounded reliance and graph-edge discipline; `A.10.1` for source-change discovery and affected-use reach; `A.2.4` for first-use evidence/status classification; `C.2.1` for claim and result epistemes; `C.29` for representation correspondence.
* **Coordinates with:** `A.13` and `A.15.1` for the already identified performers and independently admitted Work; `A.2.1` for assignments and `F.6` when attributing the Work to a stated assignment; `A.6.1` for actual operation bindings; the exact pattern for each participation relation; `A.15.PROD` for production or inception when current; `C.16` for measurement results; `G.4` for runtime evaluation results; `B.1.6` for work-resource aggregation results; `C.28` for causal use; `F.10` for status use; `F.9`, `C.3.3` and `G.7` for the corresponding claims in §4.1, `E.18` and `E.18.2` for transformation-flow structure, `B.3.4` for currentness and `G.11` for refresh, `B.3` for assurance; `E.17` for source-backed faces and return to source; `E.24.PUB` for obtaining publication occurrences; and the pattern that defines each exact formal, diagnostic, conformance, comparison, selection, acceptance, gate, permission, commitment, or decision claim cited by a path.
* **Used by:** selector, benchmark, replication, audit, refresh, assurance, method-family admission, and release patterns that need stable provenance-path citation, including `G.5`, `G.9`, and `G.11`.
* **Does not govern:** any represented work occurrence, participation, production, local result, result episteme, outcome, source publication, representation correspondence, currentness result, assurance, later use, or stronger conclusion named in `NotCarried`.

### G.6:End
