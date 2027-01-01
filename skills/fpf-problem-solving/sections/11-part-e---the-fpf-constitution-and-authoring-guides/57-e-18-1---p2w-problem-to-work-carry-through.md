## E.18.1 - P2W Problem-to-Work Carry-Through

> **Tech-name:** `ProblemToWorkCarryThrough`
> **Plain-name:** problem-to-work carry-through
> **Type:** Architectural pattern (E)
> **Status:** Stable
> **Normativity:** Normative unless marked informative
> **Placement:** Part E -> E.18 child pattern
> **Builds on:** `E.18` Transformation Flow Structure, `C.22.2` ProblemCard@Context, `A.6.0` `U.Signature`, `A.6.1` `U.Mechanism`, `A.3.1` `U.Method`, `A.3.2` `U.MethodDescription` membership, `A.3.4` actual bounded change, the A.15 work family, `A.15.PROD` local production-claim recovery, `A.6.RCD` blocker boundary and local-claim dispositions, `A.6.REL` relation-occurrence and receiving-use discipline, `A.6.P` relational precision restoration, `A.6.P.WMR` wording-to-relation recovery, `C.29`, `C.16`, `A.19.CPM`, `A.19.SelectorMechanism`, `C.18`, `C.19`, `F.8`, `F.18`, `F.17`, `F.9`, `G.5`, `G.9`, `G.11`, `A.20`, and `A.21`.
> **Purpose:** preserve selected distinctions from an accepted problem-side record as method selection, planning, performed work, result interpretation, and return become current.

### E.18.1:1 - Problem frame

Use this pattern when an accepted `ProblemCard@Context` can guide work, but the next FPF use is unsettled. Check that the card names a use and says what would count as improvement or how to test acceptance ([C.22.2 §2.1](../09-part-c---kernel-extension-specifications/44-c-22-2---problemcard.md#c22221---thin-first-use-form)). Start with the finding or action the card calls for. Trace it back to what each participant would have to contribute. Where the card leaves that open, use §§4.0 and 4.2 to find a question whose answer could change the work or its justification.

Distinguish method selection, planning, dated work, actual change and interpretation. For each question carry the supported answer or what leaves it open. Where answers must work together, show what they justify together.

Distinguish the accepted ProblemCard, the subjects of the questions answered by the cited patterns, and the materials that describe those claims. The **accepted ProblemCard** is the `EntityOfConcern` of a materialized P2W note. The note is identified under `C.2.1` by its ClaimGraph, the accepted card, and its effective reference scheme; its ClaimGraph names the receiving use and designates a separately identified viewpoint or model-use structure only when the claim uses that object and its organization changes how the receiving claim is interpreted.

Each cited PatternID locates the Solution passage needed for the question about its **subject EntityOfConcern**. A practitioner or another capable system applies that guidance to the project entity or relation—for example, a System, episteme, Method, Work occurrence, or direct relation. When source wording says *role*, apply E.10.ROLE before treating it as a local system-role kind, separate System-classification judgment, assignment occurrence, participation or functioning relation, ordinary non-use, or missing-governor case.

The **compact note, diagram, plan, trace, and publication** are epistemes or publication-side values that describe, constrain, or make those claims inspectable. Later method enactment or dated work can change or preserve a subject EntityOfConcern; improving a P2W note or completing its fields does not establish that subject change, work occurrence, evidence, acceptance, or result.

**When P2W helps.** Use P2W only when keeping the accepted distinction changes which relation you assert, what result you write, or whether you continue, split, stop, or return. If the relation and result are already settled and another P2W note would add nothing to the requested result, use the supported answer directly.

E.11.PUA can begin with one practical question and a selected pattern. Obtain what its `Solution` can supply and use it to answer that question. An answer sufficient for the entire request can finish without a `ProblemCard@Context`. When it supplies a premise for a wider decision or action, use it in that decision or action.

E.18.1 begins only when the wider work-facing continuation depends on preserving accepted problem-side material. PUA may support one pattern inspection inside a P2W flow, but it does not replace the accepted-problem carry-through.


#### E.18.1:1.1 - Use this when

- an accepted `ProblemCard@Context` names a working problem and the team needs a way to choose its next use of FPF toward method, planning, performed work, or result interpretation;
- an invariant, `U.Signature(profile=FormalSubstrate)`, `PrincipleFrame`, mechanism-position, method-position, `A.15.2 U.WorkPlan` or plan-item wording cue, performed-work, result-record, or source-currentness cue is present, but the FPF kind or relation to use next is still unsettled;
- a transformation-flow structure, mathematical path relation in a graph-shaped description, flow diagram, principle scheme, scenario, functional description, or source publication helps the team think, while the next FPF use still lacks an FPF kind or relation named by value;
- a result artifact, telemetry line, acceptance record, quality-evaluation record, done-state update, feedback pin, or integration claim needs to be unpacked before it can guide the next FPF use.

#### E.18.1:1.2 - What goes wrong if missed

The team jumps from a convincing problem-side formulation into downstream language without naming the FPF relation being used. The work then looks responsive to the accepted problem, but the next record is unclear, the result phrase becomes too broad, and the team has no basis for deciding which earlier uses to reopen when a measurement or source currentness changes.

#### E.18.1:1.3 - What this buys

Keep the accepted distinction in view. Identify the practical question it changes, reuse answers that still hold and obtain the missing contributions. Combine them for the conclusion or decision that needs them together. A gap limits the claims that depend on it. Revisit those claims when their grounds or conditions of use change.

Add the compact note only when a recipient or a later use needs to recover that path. The accepted problem-side distinction remains useful without becoming hidden permission to start work.

#### E.18.1:1.4 - Not this pattern when

- without an accepted problem-side record use `E.11.PUA` for a direct question. Use `C.22.2` or the appropriate problem-side method when the problem itself still needs formulation;
- the FPF kind under repair, relation, and record to write are already settled; use the applicable pattern directly;
- the requested output is a local project procedure, schedule, or work-management method; use the relevant work, planning, method, gate, or operational-management pattern;
- the requested record or claim is an evidence case, assurance case, gate record, decision record, architecture description, publication-use claim, or wording-use repair; recover the relation and apply the pattern whose Solution answers that evidence, assurance, gate, decision, description, publication-use, or wording question.

### E.18.1:2 - Problem

An accepted problem-side distinction becomes useful when it is ready to guide downstream work or work-planning use. The accepted problem card may expose an invariant, mathematical lens, unresolved *functional role* cue, mechanism-position candidate, method candidate family, planning constraint, result cue, or changed measurement assumption.

Route unresolved role wording through E.10.ROLE before it affects a continuation; the recovered local system-role kind, classification, assignment occurrence, direct participation or functioning relation, ordinary non-use, or missing governor remains with its own pattern. A team can lose the distinction when it reduces the accepted problem-side distinction to "we have a solution" or scatters it across related patterns.

Which decisions depend on the distinction? Identify the participants in each question and the answers the decisions need. A supported refusal can answer a question. A missing fact can leave it open.

P2W succeeds when the accepted claim, receiving use, concrete question, contributions used, and result remain inspectable without turning their use-specific connection into a relation kind or treating a note, diagram, plan, trace, or publication as the subject entity or as proof that work occurred.

### E.18.1:3 - Forces

| Force | P2W-preserved content | Pressure to manage |
|---|---|---|
| Problem-side usefulness | An accepted problem-side distinction may guide method, planning, work, or result interpretation. | The team may treat the distinction as a completed downstream claim. |
| Relation-kind precision | The reader states one concrete relation question and establishes the answer on its own grounds; P2W adds no relation species. | A diagram, source phrase, or filled note can look like the relation already obtains. |
| Practical readability | First use needs one recognizable claim, concrete question, grounds, result, and next move or stop. | Too much boundary prose or mandatory record apparatus can hide the working P2W application. |
| Non-linear use | P2W may skip, branch, split, stop, or reopen continuations in the carry-through structure. | A readable diagram or graph-shaped expression can be mistaken for a prescribed project sequence. |
| Result usefulness | Result phrases often point to artifacts, telemetry, acceptance, measurement, refresh, or unresolved *role enactability* wording that must pass through E.10.ROLE before use. | One broad result word can hide several different records or relations. |
| Neighboring-content economy | Each cited pattern keeps the definition, test, and result it contributes. | Repeating those patterns’ non-use rules in P2W leaves the same guidance in several places. |

### E.18.1:4 - Solution

**Local P2W mantra.** Use this wording to recall the question behind one working decision. *Which P2W continuation, if any, is justified now?*

> **What work does the accepted problem require? Choose the next question by what its answer could establish for that work. Use what already holds. Obtain what is missing. Bring the results together for the required conclusion or decision and revisit the uses of any changed premise.**

For each phrase of the mantra, find what would change in the work if the distinction disappeared. Use the row that answers your question.

| Question | What to do and when | What you can take back to the work |
|---|---|---|
| What work does the problem require? | Who needs the result, and what does the accepted problem require of it? If you need to find a distinction, keep the stated conditions and known facts fixed and vary what they leave open (§4.2). Could the recipient have to give a different answer, justify it differently or act differently? | The claim, its source and the conclusion or choice that depends on it. |
| Which question can advance that work? | When a diagram, phrase or familiar name leaves a question open, name the participants and the relation in question. Locate a source or method that could settle it. | A question about that relation whose answer could change the conclusion, the choice or its grounds. |
| What already settles it? | Check any available result for this use. [Work out what is missing](57-e-18-1---p2w-problem-to-work-carry-through.md#e18142---positive-carry-through-one-executable-first-use) and obtain it under the conditions required by the subject method. | A supported answer, including one that rules something out, or the reason the question remains open. |
| What follows for the original problem? | Keep each answer with its question. For a joint conclusion check that the answers apply together and establish the connection that supports it (§4.6). If several situations still fit, check what follows across them (§4.2). | What they jointly justify, any restriction on use and what still needs an answer. Stop where the answer suffices or a missing basis prevents that step. |
| What needs reconsideration? | When a claim, measurement, source, result or condition of use changes, [follow its effects](57-e-18-1---p2w-problem-to-work-carry-through.md#e18145---return-and-refresh-rule) to each conclusion and decision that relied on it, including those that needed several answers together. | Which conclusions still hold under the applicable rule and why, and which need new grounds. |

If a selected CGUS already exists, an A.22 demonstrative slice may include this display in its ClaimContent for a declared use. The table itself admits no structure, continuation-row kind, relation occurrence, MethodDescription, plan or Work.

Here and elsewhere in this pattern, *move* is Plain wording for the current use action or continuation: stating a question, applying the pattern that answers it, keeping its returned result, stopping, splitting, or reopening. In another case it may instead refer to an independently defined recommendation, PlanItem, enabled continuation of a qualified CGUS, dated Work, or actual Transformation. No universal Move object or shared identity connects proposed, chosen, and performed work.

Use the decision aid below to choose how much of the reasoning to record.

Start with the action due now and any result or stop a later recipient must reconstruct. Work back to the grounds each needs. Choose the first level below that makes those grounds available in time for each use.

1. **Ordinary conversational use.** State the question and its participants, reuse or obtain the answer and bring that answer back to the receiving work. An answer about one relation can finish a commission confined to it. Write no P2W note when feedback is fast, the use is local and nobody later needs to replay the path.
2. **Reliance-bearing use.** Add the compact episteme in `4.1` when transfer, audit, delayed feedback, expensive reversal, automation, or durable reuse depends on recovering the accepted claim and direct continuation.
3. **Structure-bearing use.** Add the selected structure defined and tested by `E.18.3`, A.22.CGUS and, for independent members, E.18.NET in `4.0b` when a named use needs that structure's identification or qualification, or relies on it for comparison, publication or a stronger downstream claim. Section `4.0b` explains when an ordinary account of branches and conditions already suffices.

Choose a higher level only when its transfer, audit, delayed-feedback, costly-reversal, automation, durable-reuse or explicit-structure need is present.

**Choose only the extension the receiving use needs.**

| Material | Modularity status | Boundary |
|---|---|---|
| Accepted claim -> receiving use -> concrete question -> applicable contributions -> result or stop -> independent and joint uses after change | **Stable P2W core** | Sections `4.0`, `4.0a`, and `4.2`-`4.7` state this interface without copying the cited pattern's procedure. |
| Compact positive, stop, or replay episteme | **Conditional reliance extension** | Open only for transfer, audit, delayed feedback, costly reversal, automation, or durable reuse; it records the core result and adds no prerequisite to conversational use. |
| Explicit transformation-flow unfolding structure | **Conditional structure extension through `A.22.CGUS`, `E.18.3` and, when applicable, `E.18.NET`** | Open when a named use needs the selected structure's identification or qualification, or relies on that structure for comparison, publication or a stronger downstream claim; P2W supplies no hybrid or shortened structure schema. |
| Development-loop and DPF didactic branches | **Conditional didactic extension** | Open only when cheap generation or a fast DPF seed raises one of the concrete questions in `4.1a` or `4.1b`. Apply the unchanged core to that question and use the Relations map once for an exceptional object; this extension is not a lifecycle, workflow, authority record, or second relation-selection map. |
| Practice naming and publication | **Conditional publication extension through `F.8`, `F.18`, and `F.17`** | Open only when a public document, training material, or tool interface must cite the settled E.18.1 practice. Naming adds no core field or result and does not admit MethodDescription membership. |
| Relation obtaining, occurrence identity, reusable signatures, admission, production, evidence, gates, decisions, and other neighbouring doctrine | **Handled outside P2W by the pattern whose Solution answers the claim** | That pattern returns the applicable result or blocker. P2W cites it and never copies the occurrence, derivation, admission, production, publication, or assurance method. |

No conditional extension may add a mandatory input to ordinary P2W use, change the kind or identity of a result returned by the cited pattern, or mutate the stable core. Omit unused extensions, including their fields.

**Assurance scope by use.** For a materialized positive episteme, check the accepted ProblemCard edition, carried ClaimGraph slice, decision or use that relies on the result, effective ReferenceScheme, returned result kind and ref, the sources and methods used, and carry-through rationale. Check a separately identified `U.Viewpoint` episteme or `BoundedModelUseStructure` only when the claim designates that object and its organization changes how the receiving claim is interpreted.

For a stop use, check that no result was fabricated and that the cue and stop are stated. In both positive and stopped uses, the episteme is about the accepted ProblemCard under C.2.1, not a P2W relation occurrence or `RelationSignature`.

For practitioner guidance or conformance, start with the accepted claim. Show how the guidance leads to the result or a justified stop using the facts, access and skills available at each step. Where the practitioner must make a choice, show how to find and justify an option while keeping the alternatives the task leaves open. None of these checks adds Work, transformation, evidence, gate, MethodDescription membership or downstream subject facts.

#### E.18.1:4.0 - P2W result without a new relation species

An ordinary P2W application is a practitioner move: preserve one accepted problem-side claim, name the receiving decision or use, ask one concrete question per independent relation, and return each answer or justified stop to the work that required it. When a finding or decision depends on several answers, establish what they warrant together under compatible conditions.

Start with the part of the accepted ProblemCard that matters to the requested finding, decision or action. State what the reader must preserve and why it matters there. Retain the claim's status and the scope and conditions on which its use depends. Accepting a problem formulation can leave its proposed cause open.

Choose the next question from the work that needs the answer. If you have no proposal, take a required result from the card. Follow it back to what a participant, an arrangement of participants or a connection between their operations must supply. Try a finding or action that would address that need. Trace any proposal back to the condition that would warrant it. Compare that condition with the facts on the card. For a condition still open, try the finding or action with and without it, allowing for the other changes this would require (§4.2). A difference in what the recipient can establish, justify or do gives a reason to investigate that condition. If the practitioner must design that arrangement, leave the choices entrusted to that practitioner open in the task they receive. If a returned result changes the subject or the question, use C.39.QR:4.1 to establish its contribution to the original work. An explained choice of guidance can finish a request for that choice.

Reuse an accessible result when its subject, conditions and grounds answer the commission. If the result is missing, or the commission calls for a new measurement, plan or particular performer’s own choice, obtain it on those terms or identify the gap. Apply a suitable method. If the way itself is missing, use C.39 to find or develop it and E.4.CM for a maintained framework account. Use C.32.MWA:4 when the choice turns jointly on the method, the performer’s capability or access and the provision of the job. To decide what must be secured before starting, [derive the entry rule](../07-cluster-a-v---constitutional-principles-of-the-kernel/20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15542---readiness-criterion-and-full-kit-inputs) from the intended use. To judge a given job under an existing rule, [apply it to that plan item](../07-cluster-a-v---constitutional-principles-of-the-kernel/20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15541---one-work-entry-readiness-claim).

**Return to the work.** Show how the accepted claim shaped the question, choice or interpretation. Trace what the result would let each participant do in the proposed work. Check how far each recipient could proceed with what they would receive and what else is owed to them. A limit can rule out one plan while leaving the cause and the remedy open. Locate where the limit applies. What must hold there and where the result is used? Work back from what each recipient needs. For a shared resource, work out how much each operation would use and when. Try changing the plan to reduce the load, share one operation or shift its timing. Check what the agreements allow (§5.4). Could a different method avoid the limiting operation or supply what is missing? Keep any question of fact or explanation open until answered. Check what each proposed change would do to the result, including when it becomes usable. Preserve what still matters from the accepted problem in any further commission. If a creator must change, [which capability could we test now](../05-part-a---kernel-architecture-cluster/07-a-1-stm---connect-project-reasoning.md#a1stm411---develop-a-creator-from-the-use-its-products-must-support)? After the change, revisit the original question or choice with what is actually available (§5.4).

When participants use the same word for different events, recover the rule for the particular action in question. It may already decide it. Ask who can settle an unresolved choice. What effect the wording had on past action is a further question ([§5.2](57-e-18-1---p2w-problem-to-work-carry-through.md#e18152---additional-worked-situations)).

This move introduces no `ProblemToWorkCarryThroughRelation@Context`, reusable predicate definition, `RelationSignature`, or P2W relation occurrence.

When transfer, audit, delayed feedback, costly reversal, automation, or durable reuse requires the claim to be retraced, use the `C.2.1` episteme in `4.1`. Its identity is its ClaimGraph, the accepted `ProblemCard@Context` as EntityOfConcern, and the effective reference scheme.

The ClaimGraph records the accepted card edition and carried claim slice, decision or use relying on the result, concrete question, sources and pattern contributions used, returned result kind and ref or stop, and why the carried content remains relevant. It designates a separately identified `U.Viewpoint` episteme or `BoundedModelUseStructure` only when the claim uses that object and its organization changes how the receiving claim is interpreted; neither becomes another identity discriminator.

These are use-specific claim contents, not SlotSpecs of another relation species; the returned result retains its own kind, relation semantics when applicable, identity, and subject-specific basis.

Identify what warrants the returned claim for this use. Its source can supply sufficient grounds even if the original participant's route to the conclusion is unknown. Where the commission concerns that participant's reasoning or separately calls for a new application, establish what the participant actually did under the stated conditions. If credit for an independent choice matters, establish what the task, other participants or tools supplied and what the chooser still had to recognise and do. Recover what the participant did before any hint and which choices remained theirs afterwards (C.45 §4.7). Conversation can make this clear immediately. For delayed use or audit, an accessible record may preserve the required grounds. These questions require no P2W relation-occurrence identity.

The conversational move, optional positive note, and stop description therefore close those uses without a relation-kind candidate. `A.6.RCD`, `E.24`, `E.24.UK`, `A.6.0`, and relation-species naming do not open.

If a later use asks whether a P2W relation occurrence persists, recurs, ceases, or participates in another relation, reopen `A.6.RCD` and obtain the direct subject settlement and admission before declaring or instantiating such a kind.

A positive carry-through means the question is answered on the applicable grounds, even when the answer rules something out. Check that the distinction still applies. From the material available to the recipient, trace it to the premise or step it changes and derive the answer on that basis. A prior note helps replay the reasoning. Continuity or a supporting relation needs its own basis. Reconsider a failed premise and any affected conclusion.

#### E.18.1:4.0a - P2W Declarative Carry-Through Structure

P2W connects a claim in an accepted `ProblemCard@Context` to the answers the work needs. In the [five questions of §4](57-e-18-1---p2w-problem-to-work-carry-through.md#e1814---solution), carry only the relevant part of the ClaimGraph from that edition of the card. Ask about the relation without presupposing the answer or a new kind of relation. Keep each answer with its question, the participants and its grounds. The contributing methods define their results. A claim about a Method, MethodDescription, plan, dated Work, Transformation, CGUS or relation requires its own grounds. When a premise changes, retain independent grounds and check what the answers still justify together.

When the conditional structure extension opens, recover one admitted A.22-selected CGUS and, under E.18.3, the independently identified E.18 substrate positions, bindings, already-obtaining occurrences, and any relation-reference epistemes needed for replay.

For a stop or reconsideration, cite the condition, its application and current facts or an independently established guard relation. An E.18 `GuardFail` and its gate assignment can supply facts. What does the applicable rule make them mean for this continuation? A pattern reference supplies no return relation.

P2W keeps only its accepted claim, current use, answers or stated stops, split, and the dependent continuations; it adds no structure field. Plain actions such as `carry`, `recover`, `write`, `split`, `stop`, and `return` guide this P2W use. They are not P2W relation kinds, commitments, permissions, gates, or substitutes for the cited pattern's rules.


#### E.18.1:4.0b - Conditional structure extension through E.18.3

First explain which continuations are available, blocked or unknown, using their conditions and the facts of the case under `A.22.CGUS:4.1`. `E.18.3:0` permits a sufficient ordinary explanation of the transformation-flow connections. Stop at that explanation when it answers the receiving question.

Open this structure extension when a named use needs the selected structure's identification or qualification, or relies on that structure for comparison, publication or a stronger downstream claim.

Identify one `U.Structure` under A.22.CGUS by its independently identified constituents, selected obtaining relation occurrences, applied constraints, and named selection-use frame. E.18.3 qualifies that selected CGUS only when it uses positions, bindings, and already-obtaining occurrences from one independently identified E.18 one-TFS, parent-relative internal-`SubflowRef`, or E.18.NET substrate. E.18.1 declares no P2W subset schema, wrapper relation, or hybrid record.

| P2W need in the structure-bearing use | Representation recovered from the direct interface | P2W boundary |
|---|---|---|
| Cite the accepted starting `ProblemCard@Context` | Select that already identified C.22.2 episteme as one constituent only when the admitted A.22/E.18.3 structure and current use include it. | The accepted card remains a record; selection, a field or adjacency does not make it the structure, a position, a relation occurrence, MethodDescription or Work. |
| Expose transformation-flow topology or positions | Use the positions and bindings from the independently identified E.18 substrate plus separately admitted relation-reference epistemes or obtaining occurrence refs needed by the stated decision or use. | Each value and relation keeps its own identity and obtaining basis; citing E.18.3 or a neighboring pattern neither identifies nor routes it, and P2W neither shortens the interfaces nor turns display order into project-work order. |
| Preserve the carried claim and why the decision or use needs it | Use conversational P2W content or the compact C.2.1 episteme in `4.1`; cite an exact source, derivation, or current-use relation only when its direct predicate and current facts show that it obtains. | P2W adds no carried-claim field to structure identity, and file history or shared wording creates no source-use relation. |
| State a stop or reconsideration question | Use the structure's selection-use frame and the condition basis in §4.0a. What stops or reopens and why? | Add a neighboring relation only when its occurrence obtains. The question creates no gate, permission or Work. |

Before choosing the structure branch, distinguish three cases. Several `FlowValuation` values remain valuations of one TFS only while its A.22-selected O/R/C/F remain the same under E.18. A detailed internal portion remains one parent-relative `SubflowRef` when its positions and selected relation occurrences resolve in that parent, with every required participant retained.

Two or more independently identified TFS or nested-network values connected across their boundaries by already-obtaining relations require one E.18.NET `TransformationFlowStructureNetwork`; do not flatten them into one giant TFS. Each member retains its boundary. Work, actual transformations, valuations, position bindings and any `DesignRunTag` stay with the leaf TFS where they occur or apply.

Each nested boundary reference resolves through one finite acyclic `memberPath[]` to an `ExposedFlowPositionRef`; each selected cross-boundary claim cites its obtaining occurrence and complete ordered endpoint bindings through one resolvable `NetworkCrossFlowRelationRowRef`. Membership is acyclic; a feedback relation may cycle only when its predicate and occurrence facts permit that cycle.

If explicit structure is not required, use the stable conversational core. If replay but not structure is required, use `4.1`.

If the next question is work-facing, apply the A.15 family before claiming a plan, readiness, launch or dated `U.Work`. Use `A.3.4` for each actual transformation and `A.15.PROD` only for the exact production-work, identity-inception or completion claim currently made.

`G.11` handles source currentness; `E.18:5.13` covers all dependent uses through the needed PathSlices; E.18.NET retains independent members and cross-member occurrences. P2W reopens each affected application and dependent continuation, preserving independent uses.

#### E.18.1:4.1 - Compact carry-through episteme (conditional reliance extension)

Open this extension only when transfer, audit, delayed feedback, expensive reversal, automation, or durable reuse requires someone to replay the stable P2W core. Materialize one ordinary C.2.1 episteme whose EntityOfConcern is the accepted `ProblemCard@Context`, whose ClaimContent is the current positive or stopped carry-through account, and whose effective ReferenceScheme governs its designations. *Carry-through note* and *stop description* are Plain use labels for those two ClaimContent shapes, not local U-kinds or relation species.

```text
carryThroughClaimContent:
  acceptedProblemCardEditionRef
  carriedProblemCardClaimSlice
  receivingDecisionOrUse
  nextPracticalQuestion
  applicablePatternRef?: cite each pattern used
  contributionUsed: sources and the specific contribution from each, including any prior result
  returnedResultKindRef?: kind of the answer
  returnedResultRef?: supported answer, relation occurrence, assertion or description
  honestStop?: reason the question remains open or only a narrower claim can be made
  carryThroughRationale
  localNonOverread?
  precedingCarryThroughEpistemeRef?: replay/source pointer only, with an exact relation when continuity or derivation is claimed
  continuationDescriptions[]: question or use and the contributions it relies on
  returnCondition?
```

For an answered question give the result, including a finding against the proposal. For a stop give the reason in `honestStop`. Retain separately any narrower result that still holds.

When the claim uses a separately identified `U.Viewpoint` episteme or `BoundedModelUseStructure` and that object's organization changes how the receiving claim is interpreted, the ClaimContent designates it; otherwise no surrogate field is filled. Citing a PatternID does not by itself admit a `U.MethodDescription`. The episteme, its claim and its predecessor pointer are neither a reusable predicate definition nor a P2W relation kind or occurrence.

Check the result kind against the contribution cited, the relevance of the carried ClaimGraph content to the receiving use and the grounds for combining any answers. When the result is a relation occurrence, assertion, or description, cite that exact object; keep its obtaining or claim basis, occurrence-identity rule, and any receiver-conditioned reusable declaration or typed SlotSpecs with that returned object under the pattern content that defined or tested it. A predecessor pointer supports replay only and establishes neither episteme continuity nor another occurrence.

For conversational use, go directly to §4.0. Record the path only when someone needs to recover it.

Separate claims whose grounds can differ. Do not combine value kind and relation signature, method and mechanism, evidence and assurance, plan and dated Work, actual Transformation and production, or refresh and residual triage in one field.

Read the note from the proposed use back to what the answer actually covers. Which part of the original problem would still be open if the result were exactly right? See [§5.4](57-e-18-1---p2w-problem-to-work-carry-through.md#e18154---filled-p2w-carry-through-notes).

#### E.18.1:4.1a - Conditional development-loop relation-selection extension

When rapid generation, open-ended search or evolutionary engineering yields many variants, what still needs settling about retaining, comparing or using them? For a claim about [open-ended development](../09-part-c---kernel-extension-specifications/134-c-40-od---construct-and-continue-open-ended-development.md#c40od41---identify-the-growth-and-its-receiving-continuation), what problem can the performer now tackle and which further attempt will the outcome enable? An increase in the number of variants can leave that answer unchanged. Identify the finding or decision that needs a result.

If the current question is still **problem formulation or opportunity**, return first to `C.22.2` to accept or revise the `ProblemCard@Context` and its carried claim. That is an upstream return, not another downstream P2W result.

| Claim at issue | What would justify its next use? |
|---|---|
| Generation or retention | Establish what was generated, then which alternatives were retained under which descriptors and comparison rule. For a search by regions, check which regions have any eligible result and the quality attainable among those retained in each. |
| Selection or publication | Distinguish comparison, selector application, local choice, selected-set declaration and availability of the declared result to the intended audience for that use (§5.2). Establish each that matters to the decision. |
| Readiness or acceptance | Check readiness for the job, any applicable gate decision and any permission the job requires separately. Identify the exact use to be accepted. Read the applicable rule to find what counts as acceptance, by whom if an act is required and for which result. Check the facts of this case against that rule. |
| Trust in a generator | For autonomy use `E.16` to establish what the generator may do or spend and when it must stop. For evidence, assurance or permission use `A.10`, `B.3` or `A.2.8.PER` as applicable. Preserve a project label as a cue until the claim is clear. |

What now limits the decision? Formulating the problem, keeping alternatives accessible, testing them or acting on a failure can take longer than generating another candidate. Direct effort to the work that can still change the choice or supply grounds we owe.

**What could a result hide that would change the selection?** Use [§4.2](57-e-18-1---p2w-problem-to-work-carry-through.md#e18142---positive-carry-through-one-executable-first-use) before excluding alternatives. If the comparison changes, could an excluded alternative now qualify or a retained one lose eligibility or its advantage? [Recover which earlier exclusions still hold](../../dpfs/psda/25-psda-8---compare-consequences-of-decision-alternatives.md#psda845---apply-only-an-admitted-comparison-rule). Keep the others available ([§5.2](57-e-18-1---p2w-problem-to-work-carry-through.md#e18152---additional-worked-situations)).

Before discarding trials, [decide what to retain](../09-part-c---kernel-extension-specifications/34-c-18---open-ended-search-archive-and-front-stewardship.md#c184---solution) for further search or explanation. A losing variant can be the starting point of the next change. Keep its origin, the intervening choices and the version of the evaluator when they matter.

Before relying on a score, check the conditions of execution. Check the safeguards for the run and match the candidate and input versions actually read to those intended. Look for ways a concurrent run could change the inputs, execution or result, including shared resources if they affect what is scored. For shared files compare write times and versions across runs, including which output the evaluator read. Trace a gain back to the scored items and compare the underlying performance, allowing for changes in the evaluator (§11). If the comparison fails, what still follows from the grounds that hold? For a claim about what an earlier run used, look for evidence from that run. Repeat the affected trials under suitable conditions when required or when a new result could settle a question that still matters.

If the problem asks what improved, recover the earlier alternatives, the edits, the evaluator and the resources available at each choice. Compare under the same terms. Vary the split of a fixed budget between attempts and work per attempt when either could explain the difference. Check what the stated changes alone imply and what comparable results are available. If their contribution still matters and is unresolved, try comparing with the change removed or varied while holding other influences fixed, where feasible. Does the gain survive a change of evaluator that preserves the intended use? Where explanations still agree with the observations, report what improved on that test and leave the attribution open.

**Did we find a new way?** [New relative to which prior work?](../09-part-c---kernel-extension-specifications/33-c-17---characterising-generative-novelty-and-value.md#c1711---qualitative-first-move) Compare the operations, their arrangement and the settings. A new arrangement of familiar operations might already have been within reach. Could the earlier search have put them together under its rules and conditions? Try to construct it that way. If you claim a [change in what the search can reach](../09-part-c---kernel-extension-specifications/34-c-18---open-ended-search-archive-and-front-stewardship.md#c1843a---distinguish-exploration-inside-a-space-from-change-to-the-space), show what prevented the earlier construction and what now makes it possible. Its absence from earlier attempts leaves that question open.

#### E.18.1:4.1b - Conditional development-for-developed first-minute extension

Open this didactic extension only for a fast DPF seed, and keep the source-use and hardening continuations distinct. An accepted problem-side record may cite a `G.2` source-use relation, selected source `U.Episteme`, exact `EpistemePublicationRelation` occurrence reference when availability is material, source-pack cue or return, and provisional framework purpose.

If choosing a DPF, an access-only route, or stop must settle a downstream-used framework boundary, use `E.4.PFAD` to profile that framework-specific content in one `E.9` DRR; a cheap seed or route that settles no such boundary stops without that DRR.

State each material initial pattern relation with the predicate that defines it. When two passages appear to define that relation for the same use, ask which would guide a correction to the other (`E.4.PFR` §3.1). Add a relation record only when a named maintenance task needs one. Using the `E.4.PFAD` profile adds no second decision or decision record.

If the receiving use needs a way that the sources do not yet supply, develop it through `C.39`; for a framework contribution, use `E.4.CM` to develop the connected Methods and their explanation before allocating them to patterns. An adequate supplied way can be used directly.

Use `E.8` for pattern authoring, `E.21` for evaluation, `E.23` for improvement, and `G.11` for currentness or refresh. Keep the source result, selected answer and DRR, direct relation assertions or optional records, authored patterns, quality results, and currentness results separate.

When the receiving question is which guidance to use next, an explained selection can close it. If the work needs the subject result, follow §4.0 to that result or the particular gap.

#### E.18.1:4.1c - Conditional naming and publication extension

Ordinary P2W use skips this extension. Open it only when a pattern author, publisher, trainer, or tool builder must cite the already defined practice outside its local use. The header's Tech/Plain pair identifies this pattern for readers: `ProblemToWorkCarryThrough` / *problem-to-work carry-through*. It does not classify a `U.Method`, `U.MethodDescription`, relation, Work or result. If the use requires MethodDescription membership, first identify one C.2.1 episteme, require one independently admitted `U.Method` as its EntityOfConcern, and apply the A.3.2 substantive way-of-doing claim threshold.

The compact positive, stop and replay shapes in `4.1` and `4.8` are local ClaimContent uses of ordinary C.2.1 epistemes. Their field labels are local phrases, not reusable U-kinds, NameCards or term rows.

Cite the settled Tech/Plain designation directly when its existing meaning serves the receiving use. Use F.8 for an unsettled or stronger naming need; apply F.18 for the durable designation and F.17 for a public scheme-local row when those uses require them. F.9 opens only if two independently identified scheme-sense cells require an exact Bridge. No Bridge is current merely because two readers use similar P2W wording.

Keep the practice, pattern episteme, any admitted Method, any qualifying MethodDescription episteme, local carry-through episteme, publication occurrence, publication form and presentation carrier separate. Naming or publication admits none of them and adds no stable-core field.

Reopen only what the change affects: a changed practice or practitioner use reopens E.18.1; changed wording reopens F.18; changed public reader use reopens F.17; changed source basis reopens its exact source-use relation. For a changed publication, use E.17 for the source-backed face and return to source and E.24.PUB for the occurrence, form, carrier, audience, bounded use, and availability. A source phrase or remembered title supplies no source-to-use relation, authority, evidence, result or performed Work.

#### E.18.1:4.2 - Positive carry-through: one executable first use

**What must we find out?** Start with the finding or decision the work calls for. In P2W take it and the conditions that matter from [§4.0](57-e-18-1---p2w-problem-to-work-carry-through.md#e18140---p2w-result-without-a-new-relation-species). Identify a difference that would change the answer, the permitted action or the grounds we owe. For a proposed system express its intended behaviour in use as a [test programme](../05-part-a---kernel-architecture-cluster/07-a-1-stm---connect-project-reasoning.md#a1stm41---establish-the-project-system-of-interest-its-use-and-the-participants-agreement). If one exists, check that it still covers this use. What part of the question could it settle? A model, a trial and a measurement can each answer part of that question. Where a choice depends on a characteristic, establish how to observe or bound it and how precise the answer must be before choosing the method.

Hold the available result fixed. What situations still fit it and the other evidence? For a total, try increasing one contribution while another offsets it. Check that both changes can occur together. If nothing fits, investigate the conflict. For an exact answer, establish that it is defined and the same throughout. Group the possibilities by what the chooser can tell in time. To guarantee a successful choice, find one feasible action in each group that works throughout it. Show how to select such an action from what the chooser can establish by the deadline. The grounds may differ. For a [choice under risk](../09-part-c---kernel-extension-specifications/21-c-11---decision-theory.md#c11422---probe-worthiness-rule), compare feasible responses under the agreed criterion. A risk worth taking may still leave a possibility of failure. [Check what has to hold in common](../05-part-a---kernel-architecture-cluster/07-a-1-stm---connect-project-reasoning.md#a1stm431---assemble-and-revise-a-jointly-workable-account).

If the question remains open, what could be observed or tried in time? For a proposed check, follow each live account to what the observer could learn (C.29 §4.2b). Include variation, error and other available evidence. Where different answers remain possible on the same information, that information cannot guarantee the distinction. A common response may still work (§5.0). Include any possibility of a late or missing report. Allow for the effects of making the observation. Try one preparation across the cases still indistinguishable when it must start. At each later choice, ask again what that participant can tell and do. Check the choices together, including every later choice that must remain open. Select work that can settle the question in time. Where doubt could remain, plan a further inquiry or a response justified on the remaining evidence. If neither is possible, state what remains unresolved and which decisions, if any, must wait or change.

Use the appropriate subject method to obtain the result. State what the agent can now establish or do with it. A calculation can settle one comparison while leaving the original decision dependent on another ([§5.1](57-e-18-1---p2w-problem-to-work-carry-through.md#e18151---worked-slices)). When the conclusion or decision needs both, apply [§4.6](57-e-18-1---p2w-problem-to-work-carry-through.md#e18146---plain-relation-selection-branch) to the connection too.

#### E.18.1:4.3 - Direct-relation distinctions that change the branch

P2W carries the value or stop returned by the neighboring pattern. Apply that pattern’s test there, without restating it in P2W. Keep a local distinction here only when it changes which question the reader asks:

- **Lens or declaration?** Ask whether the current use judges a mathematical representation or declares a signature. For a claim about the subject, match the needed premises to what the calculation represents (§8, Math-as-authority). A question confined to a mathematical consequence can end with its derivation. Split the claims when both are present ([§5.1](57-e-18-1---p2w-problem-to-work-carry-through.md#e18151---worked-slices)).
- **Does the work bear out a prediction from a principle?** Derive what the principle and the local assumptions jointly imply for the proposed operation. What could the instrument show under those conditions (C.29 §4.1)? Before comparing, check which operation actually ran, on what, in which configuration and when. Match the measurement to that run and the predicted quantity (C.16). For a claimed bound, allow for measurement error. If the observation is incompatible with every reading the model permits, reconsider the principle, the local assumptions, the actual operation and the measurement. Which could account for the discrepancy? Agreement can leave rival explanations open. For acceptance, compare what the measurement establishes with the requirement the recipient actually set.
- **Mechanism or method?** Ask whether the claim concerns a law-governed operation application or a reusable way of doing. If both claims matter, examine each separately. For a model, distinguish what the relations constrain, which analysis was specified, what was compiled and what actually ran. To rely on a simulated result, recover the run and the conditions it represented. Use the Relations map for each claim.
- **Change or timing?** Ask whether the claim concerns an actual bounded change, a temporal aspect such as an interval or cadence, or the adequacy of a temporal claim for one use.
- **Work, change, or their connection?** Identify the dated `U.Work` occurrence and actual `U.Transformation` separately, then ask whether a work-to-change claim is current. Apply the pattern that defines or tests that claim, or the applicable A.6.RCD route, and carry only its positive or negative result or blocker. Shared timing does not answer the question. Follow a proposed correction from detection to instruction, intervention and observed effect. Where did the change actually occur? See [§5.1](57-e-18-1---p2w-problem-to-work-carry-through.md#e18151---worked-slices).
- **Approved, ready, released or permitted?** Is the question about a gate decision, readiness to start, a release `U.Work` occurrence or a subject-release relation? For permission, distinguish what an [existing entitlement covers](../05-part-a---kernel-architecture-cluster/17-a-2-8-per---granted-permission-exercise-and-non-prohibition.md#a28per41---keep-the-permission-objects-separate), whether someone performed the [act of granting it](../05-part-a---kernel-architecture-cluster/19-a-2-9-u-speechact-communicative-work-and-its-intended-use.md#a294--solution) and whether to grant it now. Use the pattern for that question and carry its result or blocker. The word “authorization” alone leaves the question open.
- **Will the assembled system work in use?** Start with the effect the user needs in the operating environment. Before comparing layouts or costs, trace each proposed arrangement to what its parts would have to exchange and when. Which interactions must the same interfaces sustain together? Check those demands against the limits in force in that configuration. A diagram can explain which contribution depends on which. Establish timing from the process and the evidence for it. To assess what the assembly can do, use A.1.STM §4.3 and, for systems integration, SYSE.11 §4.1. Whether it did so on a particular occasion is a further question.
- **Result or production?** Let `A.6.P.WMR` separate the concrete result questions. Open `A.15.PROD` only for a production-work, entity-inception, or production-completion question; its returned claim or blocker stays separate from work, change, delivery, acceptance, and release.

For every other exceptional object, state the relation-specific question and consult the canonical map in Relations.

#### E.18.1:4.4 - Boundary and relation discipline

A neighboring pattern's detail appears outside Relations only when one local discriminator in `4.3` or one worked case needs it to choose, split, or stop. Use the branch rule in `4.6` and the single question-to-pattern map in Relations. Neither place restates a neighbour's occurrence basis, recovery algorithm, production criterion, derivation method, or admission law.

A local application closes when the carried distinction remains visible in the answer or its grounds and that answer settles the question (§4.0).

When grounds run out, give the supported result, if any, and the particular question left open. A later choice of method, plan, performance or evaluation belongs here only as far as the receiving use requires.

A wider P2W carry-through slice remains current only while a named downstream receiving use relies on the accepted problem-side distinction. It closes when no remaining receiving use relies on that distinction and no return condition is current. A later changed assumption opens a local return to each application that depends on it, continuing through dependent branches and joins. Earlier applications with independent grounds remain closed.


#### E.18.1:4.5 - Return and refresh rule

Trace the changed premise to every answer or suspension that relied on it and on through any conclusions or decisions they supported together. An unchanged number can lose its warrant. A new rule can resolve a question previously left open. For historical replay use the rule and evidence of that time. For a present use check the rule now in force and the grounds now available. Stop tracing a branch when the change can no longer affect its use. If a trial changes, which earlier observations still answer the revised question? Reinterpret them where their conditions and precision allow. Obtain a new observation where needed for the current question. A new trial alone leaves what happened on an earlier run open.

| What changed | First return | Affected uses |
|---|---|---|
| A measurement, unit, reference plane, normalization, comparator, selected set or criterion | Reassess the result for the identified subject under the relevant conditions. | Every conclusion, suspension or decision that depends on the affected result or its grounds. |
| A source publication, its use or its currency | Check what the source now supports for this use. | Revisit every answer or suspension whose grounds may change, including when the source now supplies missing information. Follow the consequences through dependent conclusions and decisions. |
| A result artifact, telemetry line, acceptance label, done-state, or similar record | First state the relation that the record is claimed to report; the record's appearance alone is not a changed world fact. | Revisit conclusions and suspensions the record may affect, including confidence in the result. |
| The accepted ProblemCard claim itself | Amend or replace the problem-side result under its direct problem pattern. | The answers, suspensions and further choices the changed distinction can affect. |

A dated occurrence already admitted as `U.Work` remains the same world-side occurrence. Return may change a later interpretation or plan; it does not rewrite that occurrence retrospectively.

#### E.18.1:4.6 - Plain relation-selection branch

Ask in one sentence what remains to be established, about which participants and for what use. Try leaving one answer open. Can the other still be obtained and justified? Check the converse too. Even independent answers may need a further connection for the original use. Choose the matching row. [Which questions can be answered independently?](57-e-18-1---p2w-problem-to-work-carry-through.md#e18151---worked-slices)

| What you can truthfully state | Do next | Close this P2W move with |
|---|---|---|
| One relation-specific question and its participants. | Reuse an adequate answer. If needed, locate the relevant guidance in Relations and obtain the missing contribution. | The answer under the accepted problem distinction, or a reason it remains open. |
| Two or more relation-specific questions. | Obtain each answer under its own rule. If the result depends on several answers together, check their participants, conditions and the relation by which they support that result. | The separate results and the conclusion they warrant together, or the particular connection still open. |
| Only a cue such as `result`, `approved`, `ready`, a diagram arrow, or a familiar noun. | Say what the cue seems to suggest. Look for the rule, instructions, events or records behind it. Compare what they establish with the claim the recipient needs (§4.3). If the relation and participants still cannot be named, preserve the cue and stop. | The cue plus the unanswered relation-specific question; no guessed answer. |
| The cited pattern returns a lower-use result or blocker. | Keep that result intact. | The returned stop or bounded continuation, not a P2W substitute. |
| A premise changes or missing grounds become available. | Follow §4.5. | What still holds, what needs new grounds and which decisions to revisit. |

A question about one relation can close on the first row. The Relations map helps locate the relevant pattern or check an exceptional branch.

#### E.18.1:4.7 - Lowering and reopen block

Lower only the claim that cannot be made. Keep any independently grounded value and preserve the practical question that would reopen the branch.

| Nearest failure | P2W action | Result |
|---|---|---|
| No accepted problem-side record exists. | Answer a direct question where possible ([§1.4](57-e-18-1---p2w-problem-to-work-carry-through.md#e18114---not-this-pattern-when), [E.11.PUA](38-e-11-pua---apply-a-selected-pattern-and-use-its-result-in-th.md#e11pua4---solution)). For P2W first obtain the required formulation or acceptance. | The source phrase remains a cue, not a carried distinction. |
| A cue suggests one relation, but its subject, other participants, or deciding rule cannot be named. | Preserve the cue and the attempted question; use the Relations map only to locate the pattern that can answer it. | Stop without a positive relation. |
| One sentence combines claims that can fail independently. | Split it and apply `4.6` to each claim. | Separate results or blockers. Establish order only where it matters. |
| A cited pattern returns `missing-governor`, `factually unsupported`, `missing-information`, a reduced-use result, or another blocker. | Carry that result unchanged and stop only the dependent claim. | The blocker with its affected participants or use; independently grounded values remain. |
| The basis for an answer or stop changes. | Apply §4.5. | Reopen all dependent branches and their joint conclusions. |

#### E.18.1:4.8 - Conditional reliance replay after a relied-on value changes

Open this extension only when transfer, audit, delayed feedback, costly reversal, automation, or durable reuse requires a durable account of what still follows after source-currentness repair, appearance-based reliance repair, changed measurement, changed problem-side record, FPF pattern change, or a use-found defect. For an ordinary local return, use `4.5` without creating a replay episteme.

Materialize one ordinary C.2.1 episteme whose EntityOfConcern is the accepted ProblemCard used in the earlier decision, whose ClaimContent is the replay account below, and whose effective ReferenceScheme governs its designations. *Replay note* is Plain wording for this use, not a local U-kind, refresh process, change log or authority record.

```text
replayClaimContent:
  originalCarryThroughEpistemeRef?: if recorded
  changedValueRef
  changedValueKindRef
  changedValuePatternRef?: exact edition and place of earlier guidance if used and known
  changedValueContributionUsed: relied-on premise or procedure, or reliance unknown
  stillCarriedClaimSlice: established remainder, possibly empty, or unknown
  noLongerCarriedClaimSlice?
  reopenedContinuations[]
  refreshCurrentnessLineRef?: exact current G.11 episteme or relation
  nextApplicablePatternRef?: cite any guidance needed for unresolved questions
```

Follow §4.5. Recover earlier reliance from the record or other evidence. Distinguish finding nothing reusable from lacking evidence of what was used. A fresh answer can settle the present question while historical attribution remains open.

If the changed object is a relation, that reassessment first judges whether the relation obtains; apply `A.6.REL` afterward only when relation-occurrence identity is current. The earlier result keeps its participants, obtaining or claim basis, occurrence-identity rule and any reusable `RelationSignature` or typed SlotSpecs.

Record what carries over, what falls away, what is unresolved and which continuations reopen. Citing a PatternID does not admit a MethodDescription.

P2W may cite a readable relation assertion, an explicitly individuated occurrence, or a typed assertion or description, but it cites the independently identified object that served as the earlier result together with its obtaining or claim basis. Citation does not make relation use signature-dependent; a receiving episteme carries a signature reference only when the defining content for that claim requires one.

The changed object may instead be a source edition, measurement, unit, reference plane, Method set, comparator, module-interface relation, publication-use relation, problem record, or FPF pattern publication.

Whatever changed keeps its own kind. If the reopened use depends on maintenance, responsibility, or authority, name the direct relation and its participants; an owner-shaped label is not enough. Use §4.5 for the applicable rule. Add a `G.11` line only when one exists.

The practitioner or another capable system applies the guidance to the reopened question and decides whether to continue, stop, split, retain a reduced-use cue, or return upstream.

### E.18.1:5 - Archetypal Grounding

#### E.18.1:5.0 - Seal-failure carry-through

A maintenance team has an accepted `ProblemCard@Context` for recurrent seal failure. It records the operating conditions, the distinction between thermal deformation and material degradation, and the observations that would challenge that distinction. The team uses E.18.1 because diagnostic-method selection, repair planning, dated repair work, interpretation of the post-repair measurements, and return after a changed diagnosis all depend on preserving these accepted problem-side distinctions.

If the proposed inspection reveals shape alone and both causes could give that shape, it leaves the cause open. Use the observations on the card to look for a feature the two accounts predict differently. Compare what the inspection could show under each account, including variation and measurement error. An observation fitting only one can rule the other out. To guarantee a distinction, exclude overlap of all possible findings under those conditions. A repair warranted under both may suffice for restoring service. Keep a separate request to establish the cause open until the evidence settles it. Use E.11.PUA to assess what a diagnostic pattern contributes. When the diagnosis changes, revisit the dependent plan and interpretation of the measurements.


**What carries over between a system and an account of it?** In §5.1 the accepted question concerns deformation. To compare the methods the team needs the balance for the fixture as a whole. To explain deformation it may need more. Trace how each proposed answer would be used.

| What is being judged | What the reader can establish | Where the inference stops |
|---|---|---|
| The operating fixture | Identify the boundary, exchanges, conditions and interval. Establish which observations or bounds warrant applying the balance to this fixture. | Agreement on the total can leave a difference between zones open. For the effect on shape, establish the temperature field or adequate bounds on it and check how the material and supports respond, or obtain an applicable test. |
| The description that retains only totals | Compare admissible distributions with the same totals. Two such distributions giving different temperature contrasts refute the claim that this description determines that contrast (§5.1). | This settles a question about the description even if nobody knows which regime occurred. A `U.Signature(profile=FormalSubstrate)` declaration has its own basis. |

For a planning continuation (§5.1, item 2), cite any planned filling through its A.15.2 WorkPlan edition and local locator. Establish dated Work separately. For a claim of equivalence, give the relation and its range. Use §12 for any distinct bridge, measurement, evidence or provenance claim. Add a compact P2W note only when replay matters (§4.1).

#### E.18.1:5.1 - Worked slices

**What does the whole-fixture balance establish?** Apply [§4.2](57-e-18-1---p2w-problem-to-work-carry-through.md#e18142---positive-carry-through-one-executable-first-use). To compare the methods, the team needs to know how fast energy accumulates in the fixture as a whole. First trace every way energy can enter or leave it. Check where each appears in the model, with which sign and for which period. Two omissions can cancel in today’s figures and give a wrong answer tomorrow. Use C.29 to resolve any doubt about what the calculation tells you about the fixture.

| What the reader has | Do now | Result or stop |
|---|---|---|
| Accepted `ProblemCard@Context PC-FAB-042`: the method comparison needs whole-fixture energy balance. Both tuning and other causes of deformation remain under investigation. | Trace the energy entering and leaving the fixture. Can the comparison establish whether energy accumulates in the fixture as a whole? Check separately what it can tell us about temperature differences that could affect the shape. | One recognizable receiving question; no method, declaration, plan, or work claim yet. |
| The model allows heat input to be divided between two zones. The only exchanges with the exterior are 120 W in and heat flows of 80 W and 40 W out. | Apply `C.29`. Draw the boundary around both zones. Compare the heat rates crossing that boundary in each direction at the same time, or use average rates for the same interval when asking about the net change over it. A transfer between zones leaves one and enters the other, cancelling in the total. Add the outward heat rates and subtract the sum from the input. Here 120 − (80 + 40) = 0 W. | `CoolingFixtureHeatFlowLensUse-042` establishes zero net energy accumulation for those modeled rates. For instantaneous rates this holds at the time in question. With averages alone we have established no net change from the start of the interval to its end. Energy could have accumulated and then left in the meantime. |
| Would a balanced fixture hold its shape? | Suppose the comparison retains only the total input and output. Which distributions could give those totals? Try 60 W in and out at each zone. The total still balances. Both distributions are possible at steady state if each zone receives exactly what it rejects and there is no exchange between zones. Give each its own path to the same sink with identical constant conductance G > 0 W/K. With the linear law q = G ΔT the rise above the sink is q/G. The zones differ by 40/G kelvins in the first regime and by zero in the second. | For deformation, obtain the spatial temperature field or adequate bounds, the supports and material response, or an applicable test. Knowing the sum leaves those grounds open. |
| The same source also shows a `FormalSubstrate` signature. | Split the signature claim from the lens-use claim. Apply `A.6.0` only if its defined subject, ranged value, and selected profile can be named. | A separate declaration result, or a stopped declaration cue. The signature neither replaces the `C.29` result nor selects a method. |

1. **Compare methods.** Even if tuning contributes to the deformation, use the whole-fixture balance for the comparison it supports. Establish the candidates, comparator and measurement basis before selecting a method. [§5.4](57-e-18-1---p2w-problem-to-work-carry-through.md#e18154---filled-p2w-carry-through-notes) shows the note for this use.

2. **Planning from a selected method.** Suppose the inspection requires cooling before measurement. In the `A.15.2` plan reserve time to cool and verify the required temperature before inspection. A P2W note can cite this constraint without restating the plan.

3. **Performed work and a positive store-change connection.** The carried claim makes actual population of the artifact-store partition material to the next release question. The current question asks whether `ReleaseBinary12_BuildWork_2026-07-21T0900_0912` is connected to `ArtifactStorePopulationTransformation_12`. `A.15.1` and `A.3.4` identify those two participants, and applying the BuildOps work-to-change predicate yields positive assertion `BuildWorkPopulatedStore-12`. P2W carries that assertion and continues to the separate release question; if the defining pattern instead yields a blocker, P2W stops there. It does not recreate the predicate test, performed-application proof, or negative-claim rule.

4. **Result interpretation without a generic result.** The sentence *the work result proves the approach worked* leaves the result question unresolved. Apply `A.6.P.WMR`; carry each concrete returned claim or blocker on its own continuation. No returned item becomes a generic result or production value merely because the source used the word *result*.

5. **Functional explanatory order.** A source diagram places formal declaration, principle framing, mechanism, normalization, method selection, planning, performed work, and measurement in one readable order. Treat each as a possible question, apply its defining pattern only when that question is current, and carry the separate returned values or stops. Display order supplies no project sequence or authority.

6. **Interface split before P2W use.** A port limit constrains an integration. Which flows use that port and when? Use the answer with the limit (§5.4). Planning, work, evidence, gate, function and architecture each need their own grounds.

7. **Measurement returns to planning.** A source says one work occurrence produced telemetry and an artifact. `A.6.P.WMR` first returns the distinct artifact, telemetry, production, or unsupported results needed by the case; P2W keeps separate continuations. If a later `C.16` result and `G.11` currentness result change the reference plane used by planning, reopen each use of the changed plane, including joint decisions. The earlier dated Work occurrence is not rewritten.

8. **Pump 14 after an earlier stop.** Apply [§4.6](57-e-18-1---p2w-problem-to-work-carry-through.md#e18146---plain-relation-selection-branch). “Does this grant let this technician do this work now?” Check whether [the existing grant](../05-part-a---kernel-architecture-cluster/17-a-2-8-per---granted-permission-exercise-and-non-prohibition.md#a28per41---keep-the-permission-objects-separate) covers the technician, action, conditions and time. “Did this work change that pressure here?” needs another answer. The carried distinction makes the relation between `W-P14-ADJUST-1010-1020` and `T-P14-PRESSURE-RISE` material. In the earlier case record, no current predicate could state that connection, so applying the defining work-to-change pattern yielded `missing-governor` and P2W stopped.

   In the current record, each precise performer has an independently established A.13 core and A.15.1 has independently admitted the Work. Because this record also carries exact assignment-bound attribution, F.6 afterward establishes that relation for each claimed contribution under that performer's obtaining assignment. That basis and the `P14-REL-2026` application support the positive `AdjustmentWorkCausesPressureRise` result; P2W carries the result without reconstructing the agency, Work-admission, assignment-attribution, transformation, or causation proof.

   The separate claim that `PC-P14-PRESSURE` guided `WP-P14-2026-07-15` still has its own `missing-governor` result and stays stopped. Later measurement and decision questions remain separate.

#### E.18.1:5.2 - Additional worked situations

**Which event matters?** In C.22.2:20.1a one clause of `SupportHandoffPolicy-E7` calls a case complete on dispatch and the other on acceptance. For a case sent but still awaiting acceptance, which event authorizes removal from the sender’s queue? Obtain the rule for removal. It can be unambiguous despite the two meanings. If the rule is missing, refer that choice to whoever can settle it. Whether the wording caused cases to reopen remains a separate question. A correction to either clause reopens the conclusions relying on the difference. Return to [§4.0](57-e-18-1---p2w-problem-to-work-carry-through.md#e18140---p2w-result-without-a-new-relation-species).

**Which cooling-module layouts can we discard?** `ProblemCard@Context PC-DEV-041` asks us to preserve maintainable low-energy choices. The comparison also requires manufacturability, thermal margin and test cost. A `C.18` front computed on energy and access alone answers a narrower question. A layout beaten on both could still be the only one with sufficient thermal margin. Retain it for that choice unless the other grounds already exclude it. See [§4.1a](57-e-18-1---p2w-problem-to-work-carry-through.md#e18141a---conditional-development-loop-relation-selection-extension).

Use `A.19` and `A.19.CPM` to establish comparable characteristics and the comparison rule. Recover the prototype observations and their support for this use (`A.10`, `B.3`). Apply `C.18` to the alternatives. A `G.5` declaration can report a warranted abstention while selection remains open. Where retention changes the selected structure, compare those architectures under `C.30`. Revisit dependent comparisons when descriptors, tests, competitors or sources change (`G.11`).

Generating ten times as many layouts leaves the missing thermal comparison open. Suppose the team can now derive a bound on thermal margin from the geometry. To establish that the work can proceed without the original analyst, recover the rule and its range from what the team has. Check that the next layout falls in that range and derive the bound from the geometry available before the trial. If the team can establish adequate margin before each trial, it can consider layouts it previously had to set aside. Try using it to select a trial and decide what a failure would change in the next design ([§4.1a](57-e-18-1---p2w-problem-to-work-carry-through.md#e18141a---conditional-development-loop-relation-selection-extension)).

Suppose the winning layout combines a familiar fin shape and a familiar mounting. Did the search gain a new design option? If the old generator could already combine them, the new test may have revealed the value of an available design. If all starting layouts had a fixed pairing that excluded this layout and every old operation preserved it, find the step that first broke the pairing. In either case check the layout’s performance separately.

The team calls its search service a “solution factory” and the allowance a “trust budget”. What has actually been agreed? A spending limit for the generator (`E.16`) leaves these distinct questions.

- Can prototype work start? Check the intended job (`A.15.5`), any applicable gate (`A.21`) and permission (`A.2.8.PER`). Measurements can support these judgements. Planning (`A.15.2`) and dated work (`A.15.1`) need their own grounds.
- Was a layout released? A dated release action can be established while a claim about release of the subject still lacks a rule defining that relation (`missing-governor`). To establish actual availability of a publication, recover the source and the face offered (`E.17`) and check the occurrence, form, carrier, audience and use (`E.24.PUB`).

| Situation | P2W application | What changes |
|---|---|---|
| First-minute use | The accepted question is whether energy accumulates under a proposed cooling regime. Compare the rates of entry and removal. | The supported rates in §5.4 settle that question without a `FormalSubstrate` declaration. A nonzero imbalance excludes a steady regime. Balance alone leaves the temperature profile open. |
| Diagram and approval note in the same source publication or source-use record | The same source publication contains a diagram, a test photo, and a manager note saying "approved." Keep P2W focused on the claim carried from the accepted problem card. | Diagram cue, evidence-looking cue, and gate-looking cue are separated by relation recovery; conversational use or the compact note keeps only the carried claim and current direct relation. |
| Principle story without accepted problem-side record | A source has an inspiring principle story but no accepted `ProblemCard@Context`. | P2W stops before it begins; use the source directly for any question it settles. Obtain an accepted record (`C.22.2`) if the work calls for P2W. |
| Acceptance claim with and without a current acceptance rule | For `Fixture-42`, the project-local predicate-definition episteme `ThermalTestAcceptanceRelations` defines when a named fixture is accepted under a named criterion set for a named campaign. For `Campaign-T7` the applicable set is `CriterionSet-T7`. Does `Fixture-42` meet its acceptance rule? For a run under the specified conditions, meeting both limits suffices for acceptance under `CriterionSet-T7`. They are a leak rate at most `0.5 mL/min` and a mounting offset of at most `0.2 mm` from the mounting face. The identified run on `Fixture-42` under those conditions reports `0.3 mL/min` and an offset magnitude of `0.1 mm` from that face. Suppose the qualified setup warrants absolute errors of at most `0.05 mL/min` and `0.03 mm` for these readings under the test conditions. Even the upper bounds, `0.35 mL/min` and `0.13 mm`, meet both limits. P2W can carry this bounded acceptance claim for `Campaign-T7`. In the earlier dashboard record, only a green `accepted` label exists, the offset was measured from the wrong reference plane, and at that time the project had no rule defining that acceptance relation. | Apply that acceptance rule in the positive case. In the earlier case, return `A.6.RCD missing-governor` because at that time no applicable pattern or project-local rule defined the claimed acceptance relation. Check the measurement separately. If the correctly referenced value cannot be obtained or bounded as needed, retain `missing-information` for that question. When a rule is available, apply it to the warranted facts. Failure to establish a sufficient condition alone leaves rejection open. The label establishes no acceptance, and `C.25` does not define a universal acceptance rule. Any ownership, maintenance, responsibility, or authority claim remains separate and needs its own obtaining relation. |
| Changed unit after source-currentness repair | Later source-currentness repair changes only the unit and reference plane used by the planning constraint. | P2W reopens all applications dependent on that unit or reference plane, including their dependent joins; the earlier dated `U.Work` occurrence is cited, not rewritten. |
| Clinical differential carried into care planning | An accepted problem card distinguishes an adverse treatment effect from progression of the underlying condition. Diagnostic-method choice, care planning, performed clinical work, and outcome interpretation all depend on retaining that distinction. | The practitioner uses the applicable clinical guidance, including a clinical DPF where available, and the direct work, evidence, and measurement patterns. The problem-side claim does not grant permission to treat; a changed observation reopens the diagnostic continuation before any dependent plan, permission, or work-entry relation. |
| Learning difficulty carried into teaching and assessment | An accepted problem card distinguishes missing recall from a wrong conceptual model. Teaching-method selection, session planning, performed teaching work, and later assessment depend on that distinction. | Use an applicable assessment to distinguish recall from a mistaken model. To credit the learner's choice, establish what the task, tutor or tool supplied and what the learner recognized and chose. Compare earlier and later observations of what the learner actually recognized and chose, taking account of the assistance available and used on each occasion. A difference across comparable tasks can support a claim of changed capability for the range of work and conditions those observations cover. An inquiry confined to today's performance can stop there. Reopen the affected problem or method if the assessment challenges the distinction. |
| Near-sameness under a formal declaration | A comparison by total heat input and output can match two regimes even when the temperature difference between the zones changes (§5.1). To investigate deformation, use a test that covers the operating conditions, or establish the temperature distribution or adequate bounds on it and check how the material and supports respond (§5.1). Explaining a measured deformation can require further evidence. | The practitioner applies `C.29` for mathematical-lens use. Apply `A.6.0` separately only when the signature's subject, ranged value, and `FormalSubstrate` profile can be named; otherwise keep the signature wording as a stopped cue. P2W preserves the accepted claim across those continuations without settling empirical truth or granting permission to start work. |
| FPF relation rule changes after a P2W use | Recover the rule for the earlier and the present decision (§4.5). A stricter freshness requirement can invalidate reliance without changing the measured value. | Reassess the relation under the applicable rule and facts. For occurrence identity then apply `A.6.REL`. Trace all dependent decisions. |
| Relation selection would over-select from one phrase | A source says "the new port contract proves integration readiness." P2W splits module-interface relation, `E.18` transformation-flow relation, a dated `U.Work` occurrence, evidence cue, gate cue, and architecture-description cue. | For a readiness claim that depends on both contract and load, check the module agreement and the flow through the port together (§5.4). Leave other interpretations as cues until needed. |
| Formal result and its use | A `U.Signature(profile=FormalSubstrate)` declaration states an invariant. Is the question whether the operations preserve it, or what that would warrant about the subject? | For preservation, give the derivation or a counterexample within the declared domain. Retain that result. If the accepted problem also calls for a method choice, apply the correspondence test in §8. Stop only the unsupported use. Method selection, evidence, gate and `A.15.2` planning claims each need their own grounds. |
| Result source-use relation becomes stale | A result-looking source-use relation or publication cue is later replaced by a fresher source-use relation with a different artifact reference and measurement reference. | The practitioner applies `A.15.4` appearance-based reliance repair before continuing P2W; stale result wording cannot continue as evidence, acceptance, or quality evaluation. |

#### E.18.1:5.3 - Pilot examples for transformation-flow structures and networks

Distinguish three cases in the examples: several valuations or path slices of one TFS; one parent-relative internal `SubflowRef`; or an E.18.NET network of independently identified TFS or nested-network members connected by already-obtaining cross-boundary relations. A diagram, common product, display order, shared Work or source wording decides none of them.

For one TFS, every valuation uses E.18:5.2’s resolved connection/cut domain while retaining the same A.22 selection O/R/C/F. A new actual application or selected relation occurrence first reopens that identity.

In a network, each member retains its boundary. Keep Work, actual transformations, valuations, position bindings and any `DesignRunTag` at their respective leaf TFSs. Cross-flow occurrences retain their defining predicates, signatures, participant order and endpoint bindings. Membership is acyclic; feedback relations may cycle when their own rules permit it.

Use a pilot to check the carried object's exact member-local position, the direct relation that crosses a boundary when one exists, and every dependent member or continuation. When two branches use the same changed calibration, the pilot covers both branches and their join; the first detected slice is only an address into that work.

| Pilot | P2W use being made | What it tests |
|---|---|---|
| Coffee service TFS | Accepted `ProblemCard@Context PC-COFFEE-SERVICE-17` asks whether simultaneous draws can meet throughput and service temperature together. Locate each draw and the heat it uses. Check the shared supply over the same interval, allowing for any stored heat and losses. Even if the balance permits the draws, check the temperature at service after losses. For an observed service, trace both measurements to the same operation and conditions. For a proposal, predict or bound both results for the same operating conditions. Compare valuations of one TFS only while the selected participants, relations, constraints and use frame stay the same (§4.0b). See §12 for the lens, signature, mechanism, normalization, Method, plan, Work and currentness questions. | A signature supplies no mechanism or Method; a plan supplies no Work; for telemetry identify what was measured, how, under what conditions and with what uncertainty (`C.16`); another valuation or slice does not mint another TFS; refresh follows every dependency on a changed value. |
| Compiler design and run | For compiler preparation, later use, release assurance and product operation check what is selected under O/R/C/F (§4.0b). Different update schedules can prompt that check. Retain each independently established structure. Release-assurance use, launch-gate use, reproducible-build currentness and `G.11` source-currentness remain separate claims. Select an E.18.NET network only after the source-use, production/inception, operation-application, evaluation or other cross-member occurrences and endpoint bindings independently obtain. | No collapse of build, run and product Work; no giant flow; no universal `produces`/`uses` edge; local `DesignRunTag`; and no transformation, production, gate or currentness result from a build arrow or intended realization. |
| TAMP and MPC robotics | Method selection and `A.15.2` planning may be revised under a declared progress or budget condition before performed Work. That planning/replanning cycle may be one TFS valuation or path-slice family when the structure identity is shared; separately selected development, controller-execution and evaluation flows require E.18.NET and cross-member relations. | Branching and cycles without a fixed work procedure; a prospective launch decision remains distinct from later dated Work; and feedback cycles do not make membership cyclic. |
| AutoML and QD | Method selection retains alternatives from a declared front or archive as a `Shortlist`, or as a `RankedShortlist` under an admissible order (G.5:4.4b–4.4e). The result preserves the source reference, comparison basis and ordering, with comparator and descriptor editions pinned. If generation, evaluation and deployment are independently selected flows, relate them only through direct occurrences in E.18.NET. A changed descriptor, comparator or retained-set relation reopens all dependent selections, publications and uses. | Set-return discipline, comparator currentness, no hidden scalarization, retained-set refresh, and no evaluation label used as a universal edge. |
| Freshness or physical-transport case | Work planning and performed Work depend on freshness windows, transport relations, units, reference planes and source-currentness. Keep a route as a `SubflowRef` when all its positions and selected relations resolve within one parent, retaining every required participant. For independently identified transport and use flows, establish what passed between them under the applicable transfer or use rule. When those cross-boundary relations obtain, use E.18.NET (§4.0b). | No implicit `latest`, no unbridged unit or plane comparison, exact member boundary, and the full dependency closure, retaining independent uses. |
| Integration under module-interface constraints | After assembly, a result phrase may say *role enactability* under module-interface constraints or may point to evidence, a gate, architecture, function-like wording, or a Work relation. | Treat *role enactability* as unresolved wording and apply E.10.ROLE; then recover the local system-role kind and classification, assignment occurrence, direct participation or functioning relation, ordinary non-use, or exact missing governor that the current claim needs. Recover module-interface, evidence, gate, architecture, and Work claims separately under their own patterns; route claim-bearing function-like wording through A.6.F. |
| Tool-product-use network | One member contains dated tool-building Work, actual substrate changes, and only the local A.15.PROD production-work, inception, or completion claims that are current; another member uses the admitted tool through an operation-application or subject-use occurrence. In the concrete chain, a later member may use that tool to make a chair and another may use the chair as context for writing a text. Every current A.15.PROD claim and every direct tool-use or context relation must pass the test defined for it. | The same carried object may occupy a run-result, design-side input, tool, context, or constraint position in different members without changing kind. Source and use relations, together with the local A.15.PROD claims, connect members; a design tag, result label, or adjacency does not. |
| FPF pattern development and use network | One member carries exact drafting or repair Work and episteme-edition changes; quality evaluation, publication projection, admitted publication, later application to another EntityOfConcern and use-found evaluation remain separately identified values or members when independently selected. An evaluation member may return a defect through exact source-use, evaluation and change relations to the dependent development continuations. | Development, publication, application and evaluation remain separate; readers get the subject evidence, with the internal review history kept separately; repair identifies the exact development object and applies the pattern for its change, rather than treating the publication as acting or every edit as production. |

#### E.18.1:5.4 - Filled P2W carry-through notes

These examples show how to fill and replay the compact note in `4.1`.

**Fixture balance and deformation.**

| Compact ClaimContent field | Filled cooling-fixture example |
|---|---|
| Accepted problem card reference | `ProblemCard@Context PC-FAB-042`, accepted for a cooling-fixture deformation problem. |
| Carried problem-card claim | Methods must be compared on the energy balance of the whole fixture. The cause of deformation remains open. |
| Receiving use | Decide which mathematical-lens result is needed before formal-substrate declaration and method comparison. |
| Next practical question | Do these heat rates show energy accumulating in the fixture? Can the zones differ in temperature while the totals stay fixed? |
| Applicable pattern | `C.29` Mathematical Lens Use. |
| Result written and use it answers | The C.29 result in [§5.1](57-e-18-1---p2w-problem-to-work-carry-through.md#e18151---worked-slices) gives the net heat rate at the fixture boundary and identifies a spatial difference that the total omits. A method comparison concerned with whole-fixture heat balance can use it under those conditions. |
| Local non-overread | This positive C.29 continuation selects no Method, MethodDescription, WorkPlan, dated Work, evidence verdict or gate result. Method comparison remains a separate continuation and waits until its comparator, measurement basis and candidate-set relation are current. |
| Return condition | If the measurement, reference plane or currency of a source changes, revisit each conclusion that relies on it. |

Here the balance question can close while the choice of method remains open.

**Can the cooling loop be steady?** For the accepted stabilization problem `ProblemCard@Context PC-COOL-017`, method comparison needs the same C.29 calculation at a different boundary. With 100 W supplied to the loop, 100 W removed and no other energy exchange, energy accumulates at 0 W. If removal falls to 90 W and the other conditions hold, energy accumulates at 10 W. This rules out a steady regime. Neither result gives the spatial temperature profile needed to explain deformation. Use the rates for the balance comparison and return to a spatial model or suitable observations for that question. As for the fixture, check the comparator, measurements and candidate set before choosing a method. Any later declaration of a formal signature follows A.6.0.

**Port-throughput continuation split.**

| Compact note field | Filled value |
|---|---|
| Accepted problem card reference | `ProblemCard@Context PC-PORT-008`, accepted for an integration-throughput problem. |
| Carried problem-card claim | The port-throughput constraint affects integration, but the source phrase does not decide which module-interface, transformation-flow, planning, work, evidence, gate, or architecture relation is current. |
| Receiving use | Determine whether the proposed simultaneous transfers respect the port limit. |
| Next practical question | Which transfers consume capacity separately at that port in the same interval? |
| Continuation 1 | The `A.6.M` port contract caps total throughput at 100 units/s. |
| Continuation 2 | In the selected `E.18` flow the transfers separately consume 60 and 50 units/s through the same port throughout the same interval. Their joint demand of 110 exceeds the contractual limit. The physical capacity of the port is still unknown. If the recipients allow separate windows, check the revised schedule and throughput. |
| Stopped cues | Apply `A.15.2` only if a planning constraint is being stated. Evidence, gate, and architecture cues remain stopped until their direct relations are current. |
| Local stop | The joint load rules out this simultaneous transfer plan under the current port contract. The port phrase alone settles no question of readiness, permission, work performed, evidence or a gate decision. |

**If both deliveries must continue together.** What should the engineer preserve from PC-PORT-008? Suppose each recipient needs its own stream on time but allows encoding in transit. Ordering a faster port now could miss an alternative. Can the sender reduce the load by at least 10 units/s throughout the overlap while preserving both streams? Check the encoder and the receivers together, including processing time. The test compares what each recipient gets and when with the promised streams. Once installed and configured, does the arrangement pass under the load and conditions of the original order? Return those limits to whoever schedules transfers (§4.0).

If the recipients require the two unencoded rates at this port, the encoding proposal fails. To meet both demands at once, establish that the port can carry at least 110 units/s, upgrading it if necessary, and obtain permission for that rate under a revised contract. Otherwise renegotiate what the recipients require (§4.5).

### E.18.1:6 - Bias-Annotation

When following an accepted distinction into further work, check where the account could favour a conclusion in advance.

- **Governance bias (Gov):** permission, gate, release, assurance, and decision cues remain local cues until the relation and participants are stated: an `A.2.8.PER` permission result, `A.21 GateDecision`, `A.15.1` release `U.Work` occurrence plus any required named subject release predicate, `B.3` assurance result, or direct decision result. The word `authorization` supplies none of them.
- **Architectural bias (Arch):** diagrams, selected structures, and module-interface language help formulate the next relation question; they do not replace the accepted claim, receiving use, separately identified viewpoint or model-use participant, contributions used, or returned result.
- **Ontological and epistemic bias:** a source publication, diagram, compact note, or formal declaration remains separate from the subject EntityOfConcern and from the relation or result claimed through the pattern contribution used for the current question.
- **Pragmatic bias (Prag):** the carry-through structure is useful for action without becoming a prescribed project procedure.
- **Didactic bias (Did):** a reader can repeat the five questions or follow a worked answer while the author still chooses what to investigate. Try §4.0 with only the accepted problem and what the reader could use at that point. Can the reader find a question and show how its answer would bear on the work?

### E.18.1:7 - Conformance Checklist

- `CC-E18.1-1` The P2W use starts from an accepted `ProblemCard@Context` or stops before P2W begins.
- `CC-E18.1-1a` The accepted ProblemCard as the note's EntityOfConcern, the note's ClaimGraph and effective ReferenceScheme, any separately identified `U.Viewpoint` or `BoundedModelUseStructure` designated by that ClaimGraph, each cited pattern's subject EntityOfConcern, and every supporting compact note, diagram, plan, trace, or publication remain distinct. Note completeness does not prove a P2W relation occurrence, subject change, performed work, evidence, acceptance, or result.
- `CC-E18.1-1b` Every materialized carry-through episteme identifies one accepted ProblemCard as EntityOfConcern, carries one ClaimContent for the receiving use, names its effective ReferenceScheme, and designates a separately identified `U.Viewpoint` episteme or `BoundedModelUseStructure` only when the claim uses that object and its organization changes how the receiving claim is interpreted. It cites the carried ProblemCard slice, the contributions used (including `applicablePatternRef` where applicable), returned value kind and ref or a justified stop, and rationale. It introduces no reusable P2W predicate, `RelationSignature`, relation kind, local note kind or occurrence.
- `CC-E18.1-1c` When external naming or publication is current, F.8/F.18/F.17 apply only to the already identified value and receiving use. The pattern label and local positive/stop/replay phrases create no NameCard, U-kind, relation, Method or MethodDescription. Any MethodDescription claim separately passes the A.3.2 EntityOfConcern and substantive-claim threshold.
- `CC-E18.1-2` A positive carry-through ClaimContent identifies the returned result and what it settles. Describe further continuations when distinct questions remain or the receiving use requires an account of how the result was obtained. A stopped ClaimContent instead states the reduced-use cue or blocker and stop without fabricating a relation. Local non-overread and return conditions appear when relied on; absent fields are not filled by generic unions.
- `CC-E18.1-3` The stable core works without a separate carry-through episteme or explicit structure: accepted claim, receiving use, concrete question, relevant contributions, returned result or a justified stop, split, and return to affected uses. When explicit structure is needed, A.22.CGUS and E.18.3 select the exact structure; E.18 keeps several valuations or one internal `SubflowRef` on one TFS; E.18.NET keeps independently selected flows or nested networks and exact cross-member occurrences. E.18.1 adds no hybrid schema.
- `CC-E18.1-4` One wording span from an admitted source may split into several FPF applications; the record does not compress them into one generic token.
- `CC-E18.1-5` Result wording is unpacked into concrete result-related relations; a generic `WorkResult` kind is not admitted.
- `CC-E18.1-6` `PrincipleFrame` references keep postulates and CHR observability distinct from units, planes, comparators, thresholds, ontology editions, CHR editions, plans, work, evidence, and gates.
- `CC-E18.1-7` Measurement, `G.11` source-currentness relation, reference-plane, method-set, comparator, or problem-side changes return to every application, branch and join that depends on the change.
- `CC-E18.1-8` The stable P2W core contains only accepted claim, receiving use and concrete question, relevant contributions, returned result or a justified stop, split, use of the supported answers for the receiving work, and local return. Reliance notes, explicit E.18.3 structure, development examples, and naming or publication are optional extensions. No extension may add a core input or change a returned result. Relation obtaining and identity, occurrence declarations, admission, production, evidence, gates, decisions, and other neighbouring algorithms remain in the patterns whose Solutions answer those questions.
- `CC-E18.1-9` Local boundary wording remains only where it names a near-miss that changes the next P2W application.
- `CC-E18.1-10` The practitioner can reuse an adequate result, obtain the missing contribution, connect it to the work that needs it, explain a stop or reopen the affected uses. Where others must reconstruct this path, show which grounds they can recover at each step from the material available to them (§4.0).
- `CC-E18.1-11` For a structure-bearing use, identify what the receiving question needs from the structure. Resolve its values as valuations of one TFS, a parent-relative internal `SubflowRef`, or an E.18.NET network of independently selected members and cross-boundary occurrences, as applicable. Preserve each member’s boundary. Keep Work, actual transformations, valuations, position bindings and `DesignRunTag` values at their respective leaf TFSs. Section `5.3` illustrates the distinction. A request to replay one of those pilots can close on that pilot. For a published method, identify the grounds readers need for its application. Keep the internal history of its review separate (§5.3, FPF pattern development and use).
- `CC-E18.1-12` Every carried claim family can be lowered, stopped, split, or reopened through `E.18.1:4.7`; a cue from a wording span in an admitted source or from a source-pack cue that cannot name the recovered FPF kind or relation remains a reduced-use cue.
- `CC-E18.1-13` Every materialized replay identifies the changed value, occurrence, assertion, or description; its kind, affected uses, grounds retained, lost or unknown and any applicable `G.11` currentness line. Cite the edition and place of earlier guidance when established and further guidance when needed. If the changed object is relation-bearing, the cited result—not a P2W copy—retains its kind, participants, obtaining or claim basis, occurrence-identity rule, and any receiver-conditioned `RelationSignature` or typed SlotSpecs.
- `CC-E18.1-14` For a generated DPF or framework seed, check any claim you need at its source. Resolve the relevant problem, G.2 source use, episteme and publication relation where availability matters. A source cue directs inquiry. If an existing answer suffices, use it. Otherwise state what still needs establishing and for which participants. Use the Relations map for applicable guidance. Preserve these grounds when recording the decision.
- `CC-E18.1-15` An actual-transformation continuation carries only a current value or blocker returned by `A.3.4`; E.18.1 does not reconstruct the occurrence basis or infer actuality or composition from a method, plan, model, description, flow position, adjacency, shared work, or common referent.
- `CC-E18.1-16` A work-to-change continuation cites the positive or negative claim or blocker already returned by the named subject predicate's defining pattern or the applicable `A.6.RCD` route. It keeps the actual `U.Work` and `U.Transformation` references when they are part of that result, but does not reconstruct occurrence proof, predicate tests, failure classification, or negative-claim closure. The BuildOps and Pump 14 slices show positive carry-through; Pump 14 also preserves the earlier `missing-governor` stop. A production continuation likewise carries only the result or blocker returned by `A.15.PROD`.
- `CC-E18.1-17` A PatternID reference, selected or recommended continuation, imperative wording, intended realization, plan seed, graph or filled table admits no `U.MethodDescription`. Membership exists only for an independently identified C.2.1 episteme whose EntityOfConcern is one admitted `U.Method` and whose ClaimContent contains at least one substantive way-of-doing claim.
- `CC-E18.1-18` *Move* remains Plain wording for the exact current object or use action. Proposed or chosen work remains distinct from dated performed Work; no universal Move kind, record or relation is introduced.
- `CC-E18.1-19` The wording of the local mantra in §4 recalls one use of the answers. Each phrase refers to an independently identified value, as illustrated in [§5.1](57-e-18-1---p2w-problem-to-work-carry-through.md#e18151---worked-slices). The practitioner returns that answer or missing basis to the inquiry or decision that motivated the question. A bounded stop on one branch leaves independently answerable branches available. The five-row table displays the possible continuations.



### E.18.1:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
|---|---|
| **Boundary fanout.** The pattern repeats neighboring algorithms or builds a second relation-selection catalogue. | Keep `4.6` as the plain one/several/no-claim branch, Relations as the only question-to-pattern map, and include neighboring-pattern details elsewhere only when a local discriminator or worked case changes the reader's action. |
| **Carry-through-as-procedure.** A carry-through structure, diagram, or graph-shaped expression is read as a prescribed project sequence. | Treat it as a way to keep one accepted claim visible across separately answered relation questions. `Stop`, `split`, and `return` guide use of E.18.1; they are not P2W relation kinds or a project-work order. |
| **ProblemCard-as-solution.** The accepted problem card is treated as method, plan, Work, evidence, or result. | State the carried distinction and next question in conversation; add a compact note only when a recipient or a later operation needs to recover the reasoning, and use §4.0 to recover or obtain the answer. |
| **Math-as-authority.** A `U.Signature(profile=FormalSubstrate)` declaration, mathematical lens, or near-sameness does all downstream work. | Apply `C.29` to the proposed use. Work back from the claim about the subject to the quantities or relations that would warrant it. Match each to the corresponding input or operation in the calculation. Show how to obtain the inputs in this job and why the calculated result settles the claim or narrows the possibilities (C.29 §4.2b). Vary what the representation leaves open (§4.2) to show where that inference stops. Continue only through the resulting relation; add a P2W note only when a recipient or a later operation needs to recover the reasoning. |
| **Generic result token.** The word *result* is treated as one kind, or P2W repeats the whole recovery method. | Ask what you can assert. Apply `A.6.P.WMR`, then carry only the direct subject claim, `A.6.1` application binding, local `A.15.PROD` or `A.6.RCD` claim, or bounded non-assertability result it returns. Keep `factually unsupported`, `missing-information`, and `missing-governor` distinct; only `missing-governor` says that no current predicate definition or occurrence rule can state the claim for the named participants and use. |
| **Choice-as-commitment.** A `C.11` choice result is treated as an individual duty, recommendation-as-duty, prohibition, or obtaining commitment. | Keep the option set, comparison basis, choice rule, and choice result under `C.11`, and apply `A.2.8` separately. A generic prescription remains an episteme without an individual commitment. Carry a `U.Commitment` only when the applicable institution rule and current facts establish its bearer, modality, referents, scope, validity interval, prescription, and instituting basis. Carry the rule's non-obtaining result when the available facts make its test fail. Return `unknown` or the pattern's missing-information result when a required fact is unavailable, and `missing-governor[individual commitment institution]` only when no current rule can state the commitment. |
| **Plan, path, or proximity as actual change.** A desired state, model, method, plan, flow arrow, adjacent work occurrence, or common affected referent is treated as an actual or composite transformation. | Apply `A.3.4` to the change and the direct work-to-change or `A.15.PROD` pattern to its separate claim. Carry only the results or blockers they return; shared timing or proximity opens no composition or production claim. |
| **Intended realization as MethodDescription.** A selected continuation, recommendation, plan seed, imperative sentence or pattern ref is said to describe the Method it may realize. | First identify one C.2.1 episteme and one admitted `U.Method`; apply A.3.2 only when that Method is the episteme's EntityOfConcern and the ClaimContent contains a substantive way-of-doing claim. |
| **One giant transformation flow.** Independently selected development, production, use or evaluation flows are flattened because a diagram or common product connects them. | Keep same-TFS valuations and internal `SubflowRef` cases in E.18; select E.18.NET only from independently identified members and cross-boundary occurrences. |
| **Treating a reminder as evidence of execution.** A practitioner infers a plan or performed step from the repeated words or the five-row display. | Use the mantra to recall why the answer matters and the table to locate a possible continuation. Apply the governing pattern to establish which action was planned or performed. |
| **Interface shortcut.** Interface, port, protocol, connection, resource, or integration wording selects function, method, work, evidence, gate, or architecture by itself. | Start with what the recipient needs to know about the connection. Trace the proposed use to the participants, what they exchange or use in common and any rule governing that use. Distinguish a limit set by agreement from a limit on what the participants can supply. Where the question depends on both, use §4.6 to bring the answers together. |

### E.18.1:9 - Consequences

| Consequence | Benefit | Cost or mitigation |
|---|---|---|
| A compact carry-through note can preserve the reasoning for a recipient or for later use. | A practitioner can recover how the accepted problem-side claim led to an answer and its grounds. | Ordinary conversation adds no record; transfer, audit, delayed feedback, costly reversal, automation, or durable reuse pays for the note. |
| Positive carry-through structure comes before boundary. | First use is readable before the heavier relation aid. | Boundary checks remain available in one section. |
| The reader can identify what a result claim means. | Artifacts, telemetry, acceptance, measurement, and refresh can be handled by their own records; unresolved *role enactability* wording goes through E.10.ROLE and then to the pattern for the recovered object or relation. | More than one application may be needed for one wording span from an admitted source. |
| P2W stays non-procedural. | The pattern can be used in many project situations without prescribing one local procedure. | A work procedure comes from method material or `A.15.2` planning material outside P2W. |
| Related patterns keep their authority. | P2W avoids duplicating evidence, gate, decision, architecture, publication, mechanism, and work-family doctrine. | Users consult the pattern named by the recovered relation when that relation is being made. |

### E.18.1:10 - Rationale

`E.18.1` is a child of `E.18` because a P2W use may need transformation-flow structure when the accepted claim spans several slices, typed positions, or returns. It does not define graph semantics or prescribe performed-work order.

Following the distinction through the argument shows where an available answer suffices, how to recognize the missing contribution and where a change would call for revision.

### E.18.1:11 - SoTA-Echoing

Which result can the next decision actually use? The comparisons below support particular inferences. Combining them into one way to carry a distinction from problem to work is an FPF proposal. It costs an extra comparison where a partial answer might be mistaken for a sufficient one. Use a direct answer when it already settles the matter.

| Working question and sources | Choice | What changes the conclusion? |
|---|---|---|
| What should decide the first trial? [Jiao on problem formulation](https://doi.org/10.1080/09544828.2026.2633289) and [Aurora on developing a capability in simulation](https://aurora.tech/newsroom/the-offline-executor) | **Adapt** Jiao’s link from what matters to its observation and the method. Aurora describes building simulations of the interaction before implementing the capability. [§4.2](57-e-18-1---p2w-problem-to-work-carry-through.md#e18142---positive-carry-through-one-executable-first-use) chooses work by asking what a result would settle. A ready dataset can answer a different question. | A simulation can settle a comparison within the model. Reopen the inference to use if the compared configurations differ in an interaction the model leaves out. Jiao addresses research design. Aurora describes its own software practice. |
| What does a better search result establish? [Qin et al. on quality and diversity](https://doi.org/10.1016/j.swevo.2025.102240), [Zhang et al. on an evolving archive](https://arxiv.org/abs/2505.22954), [Pelleriti et al. on replay](https://arxiv.org/abs/2605.20086) and [Ishibashi et al. on search under a fixed budget](https://arxiv.org/abs/2605.15221) | **Adopt** the distinction between covering a feature space and local performance. **Adapt** retention of alternatives and controlled replay in [§4.1a](57-e-18-1---p2w-problem-to-work-carry-through.md#e18141a---conditional-development-loop-relation-selection-extension). Check the execution environment as well as the evaluator. Ishibashi et al. (§4.5) isolate concurrent edits that could otherwise change the trial itself. Choosing by the best score alone can discard a useful alternative. Pelleriti et al. distinguish a change in algorithmic structure, retuning, recombining ideas already available to the model and fitting the evaluator. Replay can test what an edit contributed. The run alone cannot recover everything the model knew. | On a change of descriptors return to all recoverable candidates, including earlier exclusions. A lost alternative can make reconstruction impossible. Recheck the explanation of a gain when the available operations, evaluator or allocation of effort change. The better result with fewer, more deeply explored attempts on circle packing supplies a rival to try under comparable terms. It does not set the budget for another task. |
| Which change actually took place? [Malik and Kontsos on printer feedback](https://doi.org/10.32548/2026.me-04580) and [Veluri and Gopala Krishnan on a proposed manufacturing architecture](https://doi.org/10.4271/2026-26-0763) | **Adapt** the distinction between an observed intervention on the printer testbed and a proposal for handling deviations. In [§4.3](57-e-18-1---p2w-problem-to-work-carry-through.md#e18143---direct-relation-distinctions-that-change-the-branch) trace what followed detection. An unbroken record can end at a recommendation. | A prediction of approval leaves the actual decision open. If the action or its effect changes, [§4.5](57-e-18-1---p2w-problem-to-work-carry-through.md#e18145---return-and-refresh-rule) returns to the decisions that relied on it. Neither application warrants general assurance about another process. |
| Can we read a run from a model? [Modelica 3.7](https://specification.modelica.org/), ch. 8 and §11.1.2, and JuliaHub’s Dyad [language guide](https://help.juliahub.com/dyad/stable/manual/syntax.html), [analysis](https://help.juliahub.com/dyad/stable/analyses/udes.html) and [changelog](https://help.juliahub.com/dyad/stable/manual/changelog.html) | **Adopt** the distinction between simultaneous equations and the prescribed effect of ordered statements. Equivalent execution may differ in order. **Adapt** Dyad’s separation of definitions, compilation and running an analysis in [§4.3](57-e-18-1---p2w-problem-to-work-carry-through.md#e18143---direct-relation-distinctions-that-change-the-branch). Reading equation order as execution order can invent a sequence the model leaves open. | The language determines what the expressions mean. Check the actual invocation and result where execution matters. A change in initialization or solver can reopen that use even with the same equations. |

### E.18.1:12 - Relations
- Apply `A.22.CGUS` when P2W identifies one A.22 structure whose local loci, selected relations, applied constraints, and at least two potential continuations are recoverable. Judge enabled, disabled, unknown, and error outcomes for the present case separately from structure identity and membership.
- `E.18.3` qualifies that A.22-selected CGUS through positions, bindings, and already-obtaining occurrences from one independently identified E.18 substrate. E.18 defines the one-TFS and parent-relative internal-`SubflowRef` interfaces; E.18.NET defines independently identified network members and obtaining cross-member relations. P2W cites those values, adds no subset, reciprocal record, or hybrid structure schema, and neither reidentifies nor routes them.
- Before hardening a source-derived DPF seed, recover the needed source contribution and its limits through the sufficient source route in `E.4.DPF:4`. Use `G.2` when that requires a broad, refreshable CG-Frame pack across competing traditions. Add `A.10` when the source-to-use account is implicit or must remain replayable, `G.6` for addressable path citation or shared provenance representation, `B.3` for assurance of a named reliance use, and `G.11` for currentness and refresh only when that stronger use is current.
- `E.4.DPF` guides DPF authoring; `E.4.CM` develops the connected Methods and their explanation from the field's working questions before they are assigned to patterns. When the framework-architecture question is live, `E.9` records the selected answer and `E.4.PFAD` profiles its framework-specific content; `E.4.PFR` handles an optional framework-relation record only when a named maintenance use needs one.
- `E.23` defines and tests repeated quality improvement only after the object version and evaluation are recoverable; P2W may carry a seed to that point but does not become the improvement method.
- `G.11` defines and tests currentness, admitted-source decay, source-use relation change, edition change, and refresh when a changed source publication, source-use relation, or telemetry reopens the P2W applications that depend on that change and their consuming continuations.

- `E.18` defines and tests the selected `TransformationFlowStructure`, its participant positions and resolved connection positions q, flow valuations, crossings and local state bindings. Each q resolves through rho to one selected internal relation occurrence r; establish r under its direct predicate and occurrence-identity rule. Apply `A.20` for a current internal constraint-validity claim and `A.21` for a current gate profile application, check mapping or gate decision; cite those separate results only when the P2W continuation uses them.
- `C.22.2` defines and tests the accepted problem-side record and problem-side claims related to the carried distinction.
- `A.6.P` supplies recovery and readable statement of each direct relation. `A.6.REL` defines and tests direct obtaining, occurrence individuation, and receiver-conditioned use of any reusable `RelationSignature`; P2W cites the occurrence, assertion or description returned there without repeating its defining rules in ClaimContent. Use `A.6.RCD`, `E.24`, and `E.24.UK` for any later P2W relation-kind candidate and admission, while `A.6.0` declares a `RelationSignature` only after that settlement. F.8/F.18/F.17 open only when an external naming or publication use is current; the header's Tech/Plain pattern label and local note-field phrases create no NameCard, term row, U-kind, relation or MethodDescription.

**Canonical question-to-pattern map.** Read each row independently. The row order is not a declaration or work sequence, and each pattern keeps the definition, test, and basis of the result it returns.

| Current object or question | Pattern to apply; P2W keeps only its result or stop |
|---|---|
| What does the system have to contribute to a use? | [A.1.STM §4.1](../05-part-a---kernel-architecture-cluster/07-a-1-stm---connect-project-reasoning.md#a1stm41---establish-the-project-system-of-interest-its-use-and-the-participants-agreement) for the use and its tests. [A.1.STM §4.3](../05-part-a---kernel-architecture-cluster/07-a-1-stm---connect-project-reasoning.md#a1stm43---derive-the-long-mantra-from-the-intended-use) for connecting that contribution to the creators’ work. |
| Mathematical-lens use; `FormalSubstrate` or `PrincipleFrame` declaration; ontology or admission | Mathematical-lens use -> `C.29`; profile-specific signature declaration -> `A.6.0`; residual relation-kind settlement -> `A.6.RCD`; admission of the settled candidate -> `E.24` or `E.24.UK`. These are separate questions. |
| UTS publication; semantic Bridge; characteristic space; measurement; subject-specific evaluation; normalization; comparison; parity | UTS publication -> `F.17`; Bridge -> `F.9`; characteristic-space construction -> `A.19`; measurement -> `C.16`; evaluation -> the pattern that defines the subject-specific criterion and test; normalization -> `A.19.UNM`; comparison -> `A.19.CPM`; parity -> `G.9`. A measurement or evidence result is not an evaluation, permission, readiness, gate, or decision result. |
| Mechanism; mechanism-method stabilization; Method identity or development | Mechanism declaration -> `A.6.1`; stabilization of its method connection -> `E.20`; reusable way of doing -> `A.3.1`; finding or developing a needed way -> `C.39`; its connected framework contribution -> `E.4.CM`. |
| Transformation; temporal aspect; temporal-claim adequacy; dynamics | Actual bounded transformation -> `A.3.4`; temporal aspect -> `C.27.TA`; adequacy of a temporal claim for use -> `C.27`; dynamics episteme -> `A.3.3`. |
| Archive or front; retained exploration value; live pool; selector; parity; selected-set declaration; publication | Archive or front -> `C.18`; still-live pool -> `C.19`; selector -> `A.19.SelectorMechanism`; parity -> `G.9`; selected-set declaration -> `G.5`; source-backed publication face -> `E.17`; publication occurrence, form, carrier, audience, bounded use, and availability -> `E.24.PUB`. A pool, selected set, and publication are different results. |
| Alignment; dated Work; planning; planned filling; appearance-based reliance; work-entry readiness; work-to-change; production; unresolved result wording | Alignment -> `A.15`; Work -> `A.15.1`; planning -> `A.15.2`; planned filling -> `A.15.3`; reliance repair -> `A.15.4`; readiness -> `A.15.5`; work-to-change -> its named subject predicate or the applicable `A.6.RCD` route; production -> `A.15.PROD`; unresolved result, input, or handoff wording -> `A.6.P.WMR`. P2W cites the returned claim or blocker rather than repeating its proof. |
| Generator autonomy; evidence; assurance; provenance | Generator autonomy -> `E.16`; evidence -> the applicable subject-support grounds and `A.2.4`; implicit or required-replayable source-to-use account -> `A.10`; assurance for a named reliance -> `B.3`; a needed citable or shared provenance path -> `G.6`. An autonomy declaration supplies none of evidence, assurance, permission, or performed Work. |
| Acceptance record, label, or claimed acceptance | Name the acceptance question and apply the pattern that defines or tests its predicate. Carry its result or blocker. Check what effect the rule gives the record. An authorized entry may itself complete acceptance. A label alone settles nothing without that basis, and `C.25` defines no universal acceptance predicate. |
| Step validity, regulatory conformance, review or publication | Test any applicable step-internal constraint under `A.20` and compliance under the applicable rule. Evaluate pattern quality under `E.21`. For admission or refresh review and preservation of uses apply `E.19`. Check an actual release against its own conditions and publication under `E.24.PUB`. |
| Gate decision; permission; release; work-entry readiness; local choice; commitment | Gate decision -> `A.21`; permission, exercise, or conflict -> `A.2.8.PER`; grant or revocation act -> `A.2.9`; obligation or prohibition -> `A.2.8`; release Work -> `A.15.1`; subject-release relation -> the pattern for its named predicate; readiness -> `A.15.5`; local choice -> `C.11`. Ask these separately. |
| Architecture; architecture description; structural view; problem-to-structure architecturing; reusable structure; residual across scales of a holon or across other scopes | Architecture -> `C.30`; architecture description -> `C.30.AD`; structural view -> `C.30.ASV`; problem-to-structure architecturing -> `C.32.P2S`; reusable structure -> `C.31`; residual across scales of a holon or across other scopes -> `C.30.ILC`. |
| Module interface; function-like claim; wording use | Module-interface relation -> `A.6.M`; function-like claim -> `A.6.F`; wording-use repair -> `E.10`. |
| Multi-view publication face or form; publication occurrence and bounded availability; explanation faithfulness; publication Work | Face or form -> `E.17`; publication occurrence and bounded availability -> `E.24.PUB`; explanation-faithfulness use -> `E.17.EFP`; rendering, upload, indexing, or other publication Work -> `A.15.1` plus the direct relations current for that Work. Form, carrier, occurrence, Work, access, and reliance remain distinct. |

### E.18.1:End
