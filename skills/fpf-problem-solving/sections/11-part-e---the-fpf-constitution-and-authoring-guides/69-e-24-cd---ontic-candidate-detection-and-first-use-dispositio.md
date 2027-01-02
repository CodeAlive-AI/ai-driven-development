## E.24.CD - Ontic Candidate Detection and First-Use Disposition

> **Type:** Part E FPF authoring discipline pattern
> **Status:** Stable
> **Normativity:** Normative unless a section is marked informative

### E.24.CD:0 - Use This When

Use this pattern when a recurring expression or visible form, such as a card or schema, appears to name a new FPF subject and the author must decide what to do next.

Typical moments:

- one word such as "process", "source", "quality", "architecture", "problem", "view", the unqualified word "role", "function", "mechanism", or "method" points to several FPF objects or claims at once;
- several patterns repeat a similar declaration, participant list, or relation rule;
- a project data structure looks concept-shaped, although it may be only a claim-bearing episteme, publication form, representation, or local record;
- a draft ToC row names a family that no current pattern yet governs;
- a proposed `U.*` kind feels useful, but it may duplicate a current kind or direct relation.

**Primary EntityOfConcern.** When the author records this choice in a C.2.1 episteme, its EntityOfConcern is the subject already identified under a direct pattern. If that subject cannot yet be identified, an independently identified source episteme or expression entity can carry the open inquiry. Without an identifiable subject, keep the question attached to the blocked work or source material. The visible form and the note recording the disposition are not substitutes.

**First useful move.** State what the intended recipient must establish, explain, design or do. Identify which claim behind the expression would help them do it. Use §4.1 to settle that claim. For a question about several contributions, carry its answer into the decision that needs them together.

**What goes wrong if missed.** FPF grows shadow ontology. A table becomes a kind; a field label is mistaken for a relation-participant meaning; a filled field is treated as an actual relation participant merely because it occupies a column; a card becomes the subject; or a convenient word creates a second ontology over values and relations that already have subject patterns.

**What this buys.** The author identifies an applicable pattern or the fact still needed to choose one without filling a candidate record or maintaining a registry. A proposal for a durable ontic must pass E.24's full identity and relation test; simpler cases stop with their subject pattern, local classification, description or publication handling, wording repair, or a precise unresolved question.

**Not this pattern when.**

- Apply existing subject patterns directly where their assertions and connection supply the answer.
- If a local kind, criterion, candidate judgment, or extension is already the question, use `C.3`, `C.3.1`, and `C.3.2`.
- If the question concerns a description episteme, use `C.2.1` for its identity and the subject-specific description pattern. Use `E.17.0` for view membership and `E.24.PUB` for publication form, occurrence and carrier. Representation correspondence stays with its applicable subject or representation rule; use `A.6.3.RT` for a representation transition and `C.29` for an unresolved mathematical representation, transfer or reliance question.
- If the subject and governing claim are clear and only the wording hides them, use `F.19` for wording repair and `E.10` for any unresolved meaning.
- If a durable ontic has already been selected, use `E.24`; if a durable public `U.*` kind is separately at issue, use `E.24.UK`.
- If the work is comparing architecture alternatives, construct the evaluation through `A.19.ECS`.

### E.24.CD:1 - Problem Frame

An apparent ontology candidate usually arrives inside something visible: a label, form, record, diagram, source passage, or repeated field list. That visible thing may point to a real durable subject, but it may instead carry claims about several already governed objects, publish or represent them, classify them for one context, or merely use an imprecise word.

E.24.CD governs this first-use choice before E.24 opens. It neither admits a durable ontic nor creates a candidate object of its own.

### E.24.CD:2 - Problem

Without an explicit first-use disposition:

1. **Publication forms become false subjects.** A card, table, or schema receives ontology authority because it is visible.
2. **Local classification hardens into public ontology.** A criterion useful in one context is treated as a durable FPF kind.
3. **Subject patterns are bypassed.** Existing methods, work, relations, epistemes, structures, sources, and results are duplicated under a new head.
4. **Wording repair becomes ontology creation.** A broad word is replaced with a new broad word while the actual subject and predicate remain hidden.
5. **Candidate work becomes a registry ritual.** Authors fill fields or scores for possible ontics instead of deciding the current case.

### E.24.CD:3 - Forces

| Force | Tension |
| --- | --- |
| Early recognition vs premature ontology | A recurring concern should be noticed, but recurrence alone must not mint a durable subject or `U.*` kind. |
| Visible form vs governed subject | A form can reveal the problem while remaining an episteme, publication form, representation, carrier, or local record. |
| Direct reuse vs shared coordination | Existing patterns carry their own claims; concrete duplication or disagreement across named consumers can require E.24 to decide whether shared ontology is needed. |
| First-use affordability vs adequate discrimination | The author needs a quick choice, but the choice must separate direct use, local classification, publication, wording, and durable admission. |
| Traceability vs registry growth | A disputed choice may need one explanatory sentence; it does not need a standing candidate catalogue. |

### E.24.CD:4 - Solution

Start from the work that is blocked, not from the shape of the source material.

Work through the following questions in order. If all you have is an expression, first look at a passage or task in which someone has to use it. Trace the instruction to what the next operation needs. If plausible uses would call for different claims, look for the intended use in the assignment or the work itself. Ask the recipient about the remaining difference if their purpose would settle it. Keep the use open if you can only suggest one.

1. **What must the recipient establish, decide or do?** Name the comparison, classification, publication, repair, decision, or other practical use.
2. **What is that use about?** Follow the required result back to the thing to be examined, acted on or referred to. Try changing that thing while leaving the wording in place. Name the subject, claim or source expression the use depends on. For a card, row, filename, diagram or field bundle, use §4.2.
3. **Which current pattern already governs the needed claim?** Name the predicate or judgment that would let the work proceed.
4. **What follows for the original work?** If the claim supplies the answer, give it. If it supplies one premise, establish what connects it to the other premises the recipient needs. A remaining gap can concern how the parts interact, which cases a model must distinguish, or an ordinary matter of fact. Select the disposition in §4.1 for the claim that is open.

#### E.24.CD:4.1 - Apply the first disposition that fits the case

Choose the first disposition that settles the claim you are considering. Several rows may supply different premises about the same undertaking. When the question depends on those premises together, establish how they fit and whether they suffice. The terms `situation`, `incident`, `current configuration`, `operating <system>`, and `emergency` are recognition cues, not kind names. Recover only the subjects, claims, and relations that the receiving work needs.

| Current need | Next use | Stop that follows |
| --- | --- | --- |
| The receiving use needs a governed claim or action. An existing pattern states it, or the remaining gap is a relation-bearing claim no current direct predicate closes. | Apply the existing subject pattern when it suffices. For the unresolved relation-bearing claim, apply `A.6.RCD` before proposing a relation kind. | Do not create an ontic, kind, candidate note, or disposition record. A local compound claim or predicate-definition episteme is neither a relation kind nor an occurrence; only a separately justified kind candidate proceeds through `E.24` and `E.24.UK`. |
| One exact ClaimGraph forms one claim-bearing whole about one exact EntityOfConcern under one effective ReferenceScheme. | Use `C.2.1` to identify that episteme. Other independently governed objects may be designated inside its claims without becoming extra EntityOfConcern fields or ontic slots. | If one EntityOfConcern for the whole ClaimGraph or one identity-bearing ClaimGraph cannot be recovered, keep the epistemes separate. State a collection, publication, representation, or other use relation only when its own predicate obtains; common use or co-publication does not identify one episteme. |
| Wording such as `situation`, `incident`, `current configuration`, `operating <system>`, or `emergency` groups several cues. | Recover the exact systems or holons, characteristic or state claims, actual part relations, and only the temporal or causal relations needed by the current use. Add actual `U.Transformation` or `U.Work` only when independently grounded under `A.3.4` or `A.15.1`. Use a possible-state episteme when possibility is the subject, and a separate C.2.1 description episteme only when claim-bearing orientation is current. | Their conjunction is neither `U.Situation` nor `U.IncidentSituation`. An episteme's EntityOfConcern and any grounding holon in a separately current `EpistemeEmpiricalGroundingRelation` neither identify the world-side subject nor become mandatory fields. Stop decomposition once the action-facing distinction needed by the receiving use is recovered. |
| A proposed subject exists only as an arbitrary fusion, co-presence, connected set, or chosen boundary. | Reject the bundle without forcing it through a construction record. If a constructed object survives as the current subject, apply `B.1`, `A.14`, and `C.13`, and apply `B.2` only when whole reidentification is current; recover its exact construction inputs, whole-forming relations, and identity rule. | Fusion, co-presence, connectedness, and a selected boundary alone form no durable whole. The no-mint result does not block an irreducible subject later shown to have its own identity and obtaining laws. |
| Repeated typed reasoning needs a local criterion, candidate judgment, or true-candidate set for one context slice. | Use `C.3`, `C.3.1`, and `C.3.2`. | The local kind, `KindSignature`, judgment, and optional extension stay distinct; neither a public `U.*` kind nor a classification-relation occurrence follows. |
| A card, record, table, diagram, file, or schema carries claims, is used as a description, conforms to a viewpoint, expresses an edition, represents something, or bears a form. | Use `C.2.1` to identify an episteme only when its constitution test passes. If it describes a method, structure, relation occurrence, or another subject, apply that subject's description pattern. Use `E.17.0` for actual view membership, `E.24.PUB` for publication, the subject-description pattern for its representation correspondence, `A.6.3.RT` for a representation transition, and `C.29` for an unresolved mathematical representation, transfer or reliance question. Several patterns can apply because they govern different objects or relations. | Visible shape does not identify the described subject or make any neighboring relation obtain. |
| A path, table, dashboard, schema, or other declarative form seems to authorize, dispatch, prove, prescribe, or perform something by its shape. | Use `C.2.P.DR` to name the visible expression, recover the direct object or relation, state its representation or correspondence use—or `none`—and block the unsupported action claim. | For a claim about effective authorization or dispatch, establish the act and the terms that confer that effect. A filled form might record an earlier act or contain the operative authorized entry. |
| Words such as `relation`, `slot`, `field`, `interface`, bare *role*, `function`, or `endpoint` still leave the object or claim unclear. | Use E.10.ROLE first for bare *role*; continue to A.6.RSIR when it denotes relation participation, a declaration place, an interface place, or a representation position. Use A.6.F for function wording and A.6.P or the pattern for the recovered relation. Then stop at that pattern. | An engineering word creates no subject kind, relation kind, participant, declaration, system-role kind, or assignment. |
| The subject and governing claim are already clear, but a word or phrase compresses them. | Repair the bounded wording through `F.19`; use `E.10` for any unresolved meaning. | A clearer name does not create a new subject, relation, or kind. |
| An already governed value needs a stable reusable name rather than a repaired sentence. | Use `F.18` after recovering the value, its kind and subject pattern, its effective reference scheme, and the local sense to be named. For relation-facing wording, settle any missing direct relation through `A.6.RCD` first. | A label or `NameCard` neither admits the value or a public kind nor makes a relation obtain. |
| One blocked use concerns an independently recoverable candidate, proposal, or source construct; named consumers show concrete cross-pattern duplication or disagreement pressure; and the available direct accounts leave that use open. | Open `E.24` and transfer only those detection facts. Let E.24 test identity, the minimal relation set, dependent reliance, non-duplication, declared use, and applicability limits. | E.24.CD neither requires those settlement results nor admits or rejects the ontic. A still-missing identity or relation rule can reach E.24's unresolved branch. |
| The subject, needed claim, or subject pattern cannot yet be recovered. | Keep the inquiry attached to the source expression or blocked work and name what is missing. | Do not hide non-settlement inside a candidate record, score, provisional `U.*` name, or “future ontology” list. |

When a durable public `U.*` kind is also proposed, `E.24.UK` returns its separate admission result. If the ontic and kind are both new, use the atomic co-decision already defined by E.24 and E.24.UK; neither result proves the other.

#### E.24.CD:4.2 - Recover objects hidden by a visible form

For a project card, row, schema or diagram, take a field or feature on which the work depends. For a proposed form, follow the rules for making an entry. What has to be known before it can be made? What follows whenever those rules produce that entry? For an existing entry, check how it could have arisen and, where needed, how it did. Compare what this can establish with what the recipient needs to infer. Look for another admissible way to produce the same entry with a different answer. If the answers differ, the entry alone leaves the exact answer open. Check what the recipient can establish in time from the rule, the other fields and independent sources together. If an action suffices, could one justified response serve throughout (E.18.1 §4.2 and E.24 §4)? Trace actual work where the claim needs it.

**When several forms describe related parts of the work, where do their entries meet?** Find the first decision that needs them together. Trace each entry back to the participant, item, event or relation it concerns. Check the rules for issuing and changing identifiers. What can each contributor know when making an entry? For existing entries, establish what actually happened and what the contributor knew then where the claim depends on it. What can the recipient use at the decision? Which matches would have to change together? Try another consistent way to match all the affected entries. Does it change what the recipient can conclude or do (SIE.5 §4.1.1)? If it does, find what establishes the correspondence. For proposed forms, work out how to supply that link in time. If several matches remain possible, retain unconditionally what follows under every remaining match. A needed link can be missing from every form. Use [F.0.2.OA §4.4](../12-part-f---the-unification-suite-concept-sets-sensecells-and-system-role/03-f-0-2-oa---build-a-shared-ontology-from-different-accounts.md#f02oa44---find-what-the-accounts-must-share) to find what the forms must let you recover or what must be established before filling them in. To decide whether its rule needs a shared definition, use §4.3 and E.24 §4.

Use the following questions only for the distinctions the work needs.

1. Which filled statements are claims, and what is each claim about?
2. Which entities or non-entity values are independently identified under their direct patterns?
3. Which predicates does the form allow someone to assert? How does each rule identify the participants? For a particular assertion, find whom or what it concerns and check independently whether the relation holds.
4. Which rules constitute the publication form? How is the content expressed, what carries it and what interpretation, if any, makes it a representation? Apply the relevant subject-description rule; use C.29 when a mathematical representation, transfer or reliance question remains unresolved.
5. Does the work need local classification of a candidate, or only a claim about an already governed feature?
6. For a suspected overread of the visible form, use `F.19`'s grounded-contribution test and state the correction that changes the needed claim or next action.

A field label is not a `SlotSpec`. `A.6.5` governs the declaration: a reusable `SlotSpec` appears only inside a `RelationSignature` for an already recovered direct relation and only when a named later use needs that declaration. A row value is not an actual relation participant merely because it occupies a column.

For a formal conflict, identify the claims, their common interpretation and the rules under which they cannot hold together. To exclude a way of working on these grounds, trace the constraints to the operations or terms that would require them to hold together. Check their meaning, units and scope. Does the conflict rule out every acceptable performance? Where different constraints apply to different alternatives, check which alternatives each conflict excludes. Retain the formal result even if its bearing on the work remains open (C.29 and §5.8 below).

#### E.24.CD:4.3 - Open E.24 when cross-pattern pressure is concrete

Open E.24 when these detection facts are recoverable:

- one blocked use or decision;
- one independently recoverable candidate entity, proposal episteme, or source-construct entity that carries the inquiry without presupposing a durable ontic;
- concrete duplication or disagreement pressure in more than one current pattern description;
- the named consumers that make shared coordination plausible; and
- what remains after checking the available direct accounts, including combinations of their claims.

Transfer those facts to E.24. E.24 tests the complete identity or constitution rule, minimal direct-relation set, dependent reliance, non-duplication, practical gain, declared use, and its applicability limits.

A missing settlement condition may lead to E.24's unresolved result; a missing detection fact instead leaves the E.24.CD inquiry open. Detection therefore does not require the author to settle the candidate before opening the settlement pattern.

If one route fails, can another subject pattern or a connection of existing claims do the work? If so, use it. Repeated words, copied fields or a useful schema can prompt inspection. Open E.24 only for the remaining gap with the other grounds above.

#### E.24.CD:4.4 - State one result and stop

A disposition for one claim can be reported in one sentence. If the request asks only which pattern governs it, naming the pattern and the decisive fact is sufficient. For a question about a practice, return what applying that pattern establishes for the practice, including a connection still to be made when the local result supplies one premise.

> For `<work or decision>`, apply `<subject pattern>` to `<exact subject or claim>` because `<decisive fact>`; next, `<action or stop>`.

When the available facts do not yet justify applying a pattern, say:

> For `<work or decision>`, leave `<exact subject or claim question>` unresolved because `<missing subject, predicate, or subject pattern>`; return when `<missing fact becomes recoverable>`.

Before adding a warning against a rival reading, apply `F.19`’s grounded-contribution test. Keep any exclusion the task itself requires and give its grounds. Use a longer explanation when the recipient needs it to decide a disputed point or to connect the result to the work in question.

Do not create an `OnticCandidateCluster`, candidate registry, scorecard, or mandatory disposition form. Continue at the applicable pattern or unresolved return; return to E.24.CD when the subject or practical use changes, or when a missing detection fact becomes available for the same inquiry.

### E.24.CD:5 - Archetypal Grounding

#### E.24.CD:5.1 - A candidate that opens E.24

Suppose a library's evaluation rule treats the assessed claims as unchanged after a change of layout alone, while its publication rule assigns those claims a new identity. Both need to say which claims a rating covers. Applying both rules leaves that question unsettled.

The editors propose a common identity rule for claim-bearing objects across descriptions, views and publications. Recover its actual terms and intended dependants. Use that identified proposal as the subject of the E.24 inquiry.

FPF's episteme ontology illustrates the resulting division of responsibility: C.2.1 governs `U.Episteme`; E.17.0, E.24.PUB, F.18, and the applicable subject-description or representation pattern keep viewpoint conformance, publication, naming and representation separate. In current FPF, use those established rules directly when they close the case. Cards and files do not become the episteme.

#### E.24.CD:5.2 - Local cooling-pump classification

A maintenance team repeatedly asks whether Pump #14 counts as a cooling pump in plant slice S-14. Pump #14 and its flow, heat-transfer, and operating-state features already have direct governors. The needed outputs are a reusable local criterion and a candidate judgment, not a durable ontology unit.

Apply C.3.2. A `KindSignature` may declare the criterion for repeated use; the judgment can be `true`, `false`, or `unknown`; a current extension is materialized only for a named set-consuming use. A measurement supports a claim about Pump #14's features but does not create its membership.

#### E.24.CD:5.3 - Problem card

A `ProblemCard@Context` under `C.22.2` is a problem-side episteme. It may carry a signal, hypothesis, forecast, scenario, anticipated-condition claim, affected-entity reference, evidence cue, constraint, proposed direction, assignment cue, source reference, or gate cue without creating an actual Problem.

An actual Problem is one obtaining `ProblematicForRelation` under `C.22.PFR`. A card may assert that predicate, but it may designate a current Problem occurrence only after C.22.PFR independently establishes the actual-condition relation, criterion-applicability relation, adverse truth, and occurrence identity.

Signals, hypotheses, forecasts, scenarios, anticipated conditions, and reviewable formulations remain under `C.22.2` or their exact forecast, scenario, temporal, or causal governor.

For a repair decision, keep the affected entity, evidence-use relation, any current local system-role kind and classification judgment, any exact obtaining system-role assignment, any separately governed responsibility relation, source-use relation, and gate or decision claim under their subject patterns.

Apply `E.18.1`, `E.23`, and the exact Work, search, evaluation, or continuation pattern when repeated problematization or later action is current. Establish the criterion and the state that makes the problem obtain or cease. Publishing a report about a physical defect leaves that defect to be checked separately. If the outstanding duty was to notify the customer by an authorized entry in an accessible register, that publication may satisfy the duty and end this particular deficiency.

Open `E.24` only if a different reusable subject-identity or relation gap remains after these direct claims are recovered; do not rediscover the actual Problem as a new ontic.

#### E.24.CD:5.4 - Record-shaped false candidate

A project schema contains:

```text
ChangeItem:
  status:
  owner:
  method:
  mechanism:
  evidence:
  result:
  target:
  source:
```

Use the schema as source material. Its fields do not establish an ontology. A proposal episteme, method, mechanism declaration, work plan, intended-work claim, performed-work occurrence, holder system, state claim, evidence item, result, affected referent, and source remain different objects. Recover only those that the meeting uses:

| Field cue | Object and relation to recover |
| --- | --- |
| `owner` | Apply E.10's bounded `owner` recovery, then name the recovered relation and participants, ordinary or quoted non-use, or blocker. An established architectural owner—for example, the module designated for one functional-architecture object—keeps that direct architecture relation. Organizational, policy, source-maintenance or stewardship, legal ownership, responsibility, authority, and commitment uses keep their own recovered relations. Only a claim recovered as work-facing local classification or assignment proceeds through E.10.ROLE to A.2 or A.2.1. The field alone creates no System, kind, assignment, ownership occurrence, responsibility, or authority. |
| `status` | Find what can receive that status under the rule. For an actual entry, trace its initial assignment or update to the object and revision it affected. For example, a review can accept a plan before anyone performs the work. Name the exact bearer and the governed state or status value, claim, gate disposition, decision result, or other current relation. Field presence implies no readiness, validity, gate passage, work authorization, or release. |
| `method` and `mechanism` | Keep an admitted `U.Method` and any qualifying `U.MethodDescription` distinct from the A.6.1 `U.Mechanism` declaration episteme and its declared operation family. For performance of the Method recover the Work and how it enacted that Method. Only if application of a declared operation is at issue identify the exact operation application and only its declaration-local argument or result bindings that obtain. If it concerns realization, identify the realizing entity and the obtaining mechanism-realization relation. Apply `A.6.1` when the row does not yet distinguish these readings. Shared wording identifies none of them. |
| plan, intended work, and actual work | Keep a `U.WorkPlan` or intended-work claim under `A.15.2`. Add a `U.Work` under `A.15.1` only for an independently grounded performed occurrence, whether ongoing with an open end or completed. A proposal, row, trace, or completion label does not make work occur. |
| `evidence` | First identify what the field points to; do not rename it to fit a pattern. Keep its direct kind: an episteme or evidence record, a carrier, the work that produced or interpreted evidence, a currentness relation, or a provenance relation. If it is an episteme and the meeting asks only about its bounded evidence-use or status-use for the claim, use `A.2.4` first. Use `A.10` when the source-to-use account remains implicit or must be retraceable; include only the record, carrier, work, currentness relation, and provenance relation needed for this claim. Use `B.3` only when a separate assurance claim is current. The field proves neither the claim nor the row's status. |
| `result` | Identify the result entity, value, or result episteme independently, then state the production, measurement, evaluation, decision, delivery, acceptance, or other result relation claimed. A result label creates no generic result object or relation. |
| `target` | Use the rule for setting or checking the target to tell a desired value or outcome from an entity the work is meant to affect. Identify what the field denotes and state an exact work-to-referent, change, effect, or other subject relation only when current. The field does not make the referent a work participant or changed entity. |
| `source` | Trace what the meeting would obtain from the source. For a cited claim, identify the source episteme or expression and the exact source-use relation. For a supply, identify what would come from where. Source presence is not evidence, authority, or currentness by itself. |

Not every row has every listed object, not every filled field is claim-bearing, and co-presence in one row does not constitute a larger subject. The filled row is one C.2.1 episteme only when one exact ClaimGraph forms a claim-bearing whole about one exact EntityOfConcern under one effective ReferenceScheme.

Otherwise keep the epistemes separate and state only the exact collection, publication, representation, or meeting-use relation that obtains.

A completed table can carry the meeting material. A reusable rule for arranging the columns can belong to its publication form. Neither the form nor its columns identify a `U.ChangeItem` or supply ontic slots. If the project later needs a local kind of records for a query, `C.3.2` may classify those records as records.

If a later blocked use has an independently recoverable inquiry subject, named consumers and concrete cross-pattern duplication or disagreement that available direct accounts leave open, open `E.24` to test the proposed shared subject. The schema's shape supplies none of those facts.

#### E.24.CD:5.5 - Current configuration around a holon

A maintenance review asks about “the current configuration around Pump #14.” Identify Pump #14 under its system governor, then recover only the characteristic or state claims, actual part relations, temporal phase, and other direct relations that the maintenance decision uses. If the work compares a possible configuration, identify the possible-state episteme and its direct state or configuration claims rather than asserting current actuality.

A separate C.2.1 description episteme may provide claim-bearing orientation. Its EntityOfConcern and any grounding holon in a separately current `EpistemeEmpiricalGroundingRelation` neither identify Pump #14 nor turn the surrounding claims into one world-side object. The holon and those current relations answer the question; their conjunction is not `U.Situation`.

#### E.24.CD:5.6 - Operating pump with connected parts

Pump #14 is operating while a sensor, valve, and controller are connected. `Operating` first cues a governed state claim; it does not establish `U.Work` or `U.Transformation`. Connectedness does not establish parthood. Identify the pump and connected entities, state the exact connection relations, and use `A.14` only for part relations whose predicates obtain.

Add dated maintenance or control `U.Work` when it matters to the claim. Establish under A.13 the performer or performers credited at the claimed scale and under A.15.1 the Work’s history, Method, time and containing System. Add F.6 only when the recovered situation account also needs precise assignment-bound attribution. A local system-role kind and its classification remain separate. A short situation-recovery sentence may omit identifiers its receiving use does not need.

If maintenance or control is merely intended, keep it as an A.15.2 WorkPlan or other modal claim; it creates neither Work nor assignment. Add an actual bounded change under `A.3.4` only when its changed referent, boundary, conditions, and change facts obtain. No bundle of system, state, connection, work, and change becomes a situation entity.

#### E.24.CD:5.7 - Multi-party emergency

An emergency report mentions a leaking vessel, an overheated subsystem, a suppression system, and response teams. Start from the question the report must answer. Recover the participating Systems and actual changes it depends on. If the question concerns their interaction, identify what the change in one permits or prevents in another.

For every dated response claimed as `U.Work`, establish the A.13 basis of the System or Systems credited at the scale of the response and admit the occurrence under A.15.1 on grounds that establish it took place (`E.24.CD:5.6`). For a claim about one contributor, identify what that contributor did. Use F.6 when the account needs exact assignment-bound attribution. Keep any local system-role classification separate.

Keep an intended response as a plan or other modal content until it occurs. State temporal relations through their temporal patterns and a causal relation through `C.28` only when that claim is current and supported.

Use a C.2.1 emergency-description episteme only when the receiving work needs claim-bearing orientation across those objects. The emergency word, the record, and the co-presence of several systems and works identify neither `U.IncidentSituation` nor another bundled whole. Stop decomposition once the response decision has the exact subjects and relations it needs.

#### E.24.CD:5.8 - Mathematical inconsistency under a declared formal substrate

Two specification epistemes state constraints that cannot both hold under one declared `FormalSubstrate` and applicability. Identify the exact claims or epistemes, name that formal substrate, and state the exact inconsistency or consequence relation under its direct formal governor. Use `C.29` when using the formalism as a mathematical lens leaves a representation, transfer or reliance question unresolved.

The formal relation may guide a later decision or repair-work occurrence, but it establishes no project-world event, work, transformation, causal relation, adverse episode, actual Problem, or situation entity. For a question about practicability, trace each constraint to the work it governs. Check whether both constraints apply together and limit the same quantity or choice, directly or through a dependency. Two teams may want delivery at incompatible times. Trace each proposed bound to what the team would do with the delivery. Check which bounds the work makes necessary and which have been agreed or imposed by a rule. If every acceptable performance would have to satisfy both constraints in that interpretation, their inconsistency rules it out. Check the meaning, units and scope before seeking a repair. For a direct question use E.11.PUA. From an accepted problem formulation, use E.18.1 to recover the result needed, who could change the work or revise its terms and how to check that the revised arrangement can serve the recipients and meet the terms still in force. Formal consequence is not causation.

Inconsistent descriptions do not make their world-side subjects inconsistent without a separately governed bridge claim. If the exact relation or substrate cannot be named, leave the formal claim unresolved rather than letting the word `inconsistency` stand for it.

#### E.24.CD:5.9 - Architecture diagram

An architecture diagram may carry claims about selected structures of one holon. If the diagram is selected as one claim-bearing whole, C.2.1 identifies that episteme.

The same episteme has `U.View` membership only when E.17.0 conformance obtains; its publication form and carrier use E.24.PUB; C.30.AD governs its architecture-description adequacy and correspondence to the independently recovered subject. Use A.6.3.RT if a representation transition is claimed, and C.29 for an unresolved mathematical representation, transfer or reliance question.

The diagram does not become the architecture, structure, or ontic by being visible. If the current work is to correct one architectural claim, apply the architecture and structure patterns directly.

#### E.24.CD:5.10 - Broad source word

A source says that a method “supports” production. Read what the source says the method would contribute or did contribute. Trace that claim to whatever grounds the source gives. A design proposal can describe what the method is expected to contribute. Check that expectation against the operation that would use its result. Identify separately anything the parties have undertaken to deliver. To establish use of the method on a production run, use observations or records of the run to compare the operations performed with the method as described. Check how they were combined, including any steps or connections that distinguish this method from its alternatives. If the evidence fits several methods, leave the choice between them open. For a direct claim about an intended or observed effect, the method used, its enactment, a capability, the use of evidence or another subject, apply the pattern that governs that claim. If the source word still compresses several claims, use E.10 and E.10.ARCH to retain it only with its bounded meaning or in quote-only or reduced use.

Do not open E.24 merely because `support` recurs, and do not invent `SupportRelation` as the candidate.

#### E.24.CD:5.11 - Score table and characteristic space

A completed score table may express an evaluation result over a declared characteristic space or serve a local reporting need. Recover the reusable form from the rules the table must satisfy (E.24.PUB). Use A.19 when the characteristic space itself must be identified and A.19.ECS when the work is constructing the evaluation characteristics for a contested comparison. For a calculation, trace the scores to the rules that assigned them. For instance, if the numbers indicate only order, changing their spacing can change a comparison of means while leaving the order intact. Use the table's adequate mathematical structure and operations directly. Use C.29 when a representation choice, transfer, or reliance question remains unresolved.

The table alone establishes neither the space nor admission of `U.CharacteristicSpace`. Where the criterion in A.19:5.1.1.1 applies, use `DeclaredCharacteristicSpace`.

### E.24.CD:6 - Bias-Annotation



This pattern favors early recovery of the real subject and the blocked work. It resists:

- **publication-form bias:** treating a card, schema, table, or record as the subject matter;
- **wording bias:** treating a repeated word as a kind or relation decision;
- **registry bias:** collecting possible ontics instead of disposing the current case;
- **scoring bias:** rating a candidate before its subject, identity rule, direct relations, and practical use are known;
- **semio-bias:** discussing forms and labels while the governed subject and claim disappear.

Name the work, the subject and claim you can identify, and the applicable pattern or missing fact. State the disposition, next action and stop or return condition. Open E.24 from the detection facts in section 4.3; the identity rule and relation set remain its settlement question.

### E.24.CD:7 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-E24CD-1` | The first-use disposition starts with a recognizable work or decision and the subject or claim that blocks it. |
| `CC-E24CD-2` | A visible card, row, schema, diagram, filename, or field bundle is not treated as the subject merely by form. |
| `CC-E24CD-3` | Independently governed objects and direct predicates are recovered before a new ontic or kind is proposed. |
| `CC-E24CD-4` | A current subject pattern is applied when it already closes the needed claim. A relation-bearing claim that no current predicate closes goes through A.6.RCD; a local compound claim or predicate-definition episteme is not thereby a relation kind or occurrence. |
| `CC-E24CD-5` | One C.2.1 episteme requires one exact ClaimGraph, one exact EntityOfConcern for those claims, and one effective ReferenceScheme. Otherwise epistemes remain separate, and co-use or co-publication supplies no shared identity. |
| `CC-E24CD-6` | Local classification uses C.3.2's kind, signature, judgment, and optional extension distinction and does not imply a public `U.*` kind or direct classification relation. |
| `CC-E24CD-7` | Episteme, view membership, publication form, representation, carrier, and publication occurrence remain separate and use their subject patterns only when current. |
| `CC-E24CD-8` | E.24 opens from a blocked use, an independently recoverable candidate, proposal, or source construct, concrete duplication or disagreement pressure across named patterns, named plausible consumers, and a gap left by the available direct accounts. E.24.CD supplies those entry facts; E.24 owns the identity rule, minimal relation set, dependent-use judgement, non-duplication result, practical gain, declared use, and applicability limits, and may return unresolved. |
| `CC-E24CD-9` | Any public U-kind question is handled by E.24.UK as a separate admission result; E.24.CD admits neither ontic nor kind. |
| `CC-E24CD-10` | No candidate cluster, registry, scorecard, or mandatory disposition form is created. |
| `CC-E24CD-11` | The result names the pattern applied and the subject or claim it governs, or a precise unresolved stop, and gives the next action or return condition. An added warning against a rival reading passes `F.19`’s grounded-contribution test. Required exclusions have their own grounds. |
| `CC-E24CD-12` | A record-shaped false candidate keeps holder, status bearer and value, method, mechanism, plan, work, evidence item and use, result and relation, target and subject relation, and source and source-use relation distinct; absent fields and row shape establish none of them. |
| `CC-E24CD-13` | Bare *role* uses E.10.ROLE and then the recovered branch; ambiguous relation, slot, interface, function, and endpoint wording uses its matching precision-restoration pattern. None becomes ontology by wording alone. |
| `CC-E24CD-14` | For an operative entry, establish the authority, act and conditions giving it effect. Use C.2.P.DR when the claim relies on the appearance of a form alone, and reusable naming starts in F.18 only after the governed value and any needed relation settlement are available. |
| `CC-E24CD-15` | Wording such as `situation`, `incident`, `current configuration`, `operating <system>`, or `emergency` recovers only the Systems, claims, Work, change, and temporal or causal relations needed by the current use; their conjunction creates neither `U.Situation` nor `U.IncidentSituation`. Every asserted actual Work has an A.13 basis for each System to which the work is attributed at the stated scale and is independently admitted under A.15.1 from its performance history, Method, time, and containing System. F.6 is added only when precise assignment-bound attribution is also current; local system-role-kind classification remains separate. Intended action stays plan or other modal content until its predicates obtain. |
| `CC-E24CD-16` | An arbitrary fusion, co-presence, connectedness, or a chosen boundary is insufficient on its own to establish a whole. Only a surviving constructed-object candidate is tested for exact inputs, whole-forming relations, and identity under B.1, A.14, C.13, and B.2 when reidentification is current. |
| `CC-E24CD-17` | Mathematical inconsistency names exact claims or epistemes, the declared formal substrate, and the direct inconsistency or consequence relation; it establishes no world event, causation, Work, Transformation, Problem, or situation. For a conclusion about practicability, apply §4.2. |
| `CC-E24CD-18` | A ProblemCard, signal, forecast, scenario, formulation, actual Problem, and later problematization or work remain under C.22.2, C.22.PFR, and their exact continuation governors rather than one card-derived ontic. |

### E.24.CD:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Card-to-kind jump | A useful card is promoted into a `U.*` kind because it has repeated fields. | Recover its claims, subject, form, and carrier; use C.2.1 or E.24.PUB as triggered. |
| Structural U-kind jump | A heading, title, filename, or ToC row keeps `U.*` because the spelling is convenient. | Recover the subject and use E.24.UK for the admission question; naming follows the result. |
| Column-to-participant jump | A field label is treated as a relation-participant meaning, or a filled field as an actual participant; either is called a `SlotSpec` because of column position. | Recover the direct predicate, its participant meanings and the rules for identifying the participants. For an actual occurrence, establish who or what participated. Keep the field as a representation element or participant designation; under `A.6.5`, declare a `SlotSpec` only inside a needed `RelationSignature` for that already recovered relation. |
| One-word candidate | A broad word is renamed and treated as settled. | Recover the subject and predicate; use F.19 when only wording remains and E.10 for unresolved meanings. |
| Local-kind inflation | A useful project criterion is promoted to durable public ontology. | Use C.3.2 and keep the local kind, declaration, judgment, and extension distinct. |
| Registry trap | The author keeps a list of possible ontics without deciding the blocked case. | State the blocked work. Apply the subject pattern that fits, or stop and name what remains unresolved. |
| Scoring before identity | A score form is filled before the subject and direct relation gap are known. | Recover the subject, identity rule, dependent uses, and missing coordination; use A.19.ECS when the work needs evaluation characteristics for comparing alternatives. |
| Repetition-as-admission | Several forms or patterns share a label, so an ontic is inferred. | Require the detection facts in section 4.3: a blocked use, an independently recoverable inquiry subject, concrete cross-pattern pressure, named consumers and a gap left by available direct accounts. Let E.24 settle identity and the relation set. |
| Negative-catalogue repair | The text lists only what the candidate is not. | State the positive subject, claim, direct pattern, and next action. |

### E.24.CD:9 - Consequences

Positive consequences:

- authors reach a subject pattern from a recognizable work situation;
- durable ontics are proposed from an identity and reuse gap rather than from form or vocabulary;
- local classification, claim coordination, publication, representation, and wording remain cheaper dispositions;
- cards, records, tables, and schemas remain useful source material and detection cues without becoming ontology by appearance;
- no candidate registry or score ritual is added to routine authoring.

Costs:

- choosing a subject pattern requires identifying the subject and needed claim; an unresolved stop identifies what is missing;
- some attractive names are lowered to local kinds, source wording, epistemes, publication forms, or representations;
- a proposal for a durable ontic requires the full E.24 decision and, when current, a separate E.24.UK admission result.

### E.24.CD:10 - Rationale

Ontic candidates rarely arrive as pure ontology. Look for them in project tables, cards, schemas, diagrams, source packets, draft rows, examples, and repeated words. Those forms reveal working concerns, but they do not decide what exists, what relation obtains, or what FPF kind is needed.

The first-use disposition identifies where a particular claim can be settled. The original commission determines whether that identification finishes the work or supplies part of a wider explanation or design.

Keep direct claims in their direct patterns; use C.2.1 only when one exact ClaimGraph, one EntityOfConcern for those claims, and one effective ReferenceScheme constitute an episteme; and use C.3.2 for local classification.

Keep publication in E.24.PUB, subject-description correspondence with its applicable pattern, representation transition in A.6.3.RT and unresolved mathematical representation, transfer or reliance questions with C.29. Use C.2.P.DR to block action inferred from declarative form; resolve ambiguous wording through A.6.RSIR, A.6.F, A.6.P, or E.10; and name only an already governed value through F.18.

Open E.24 when the detection facts in section 4.3 make shared ontology a live question that those simpler applications do not close.

This order keeps the first move affordable and falsifiable. Another author can see which fact selected the applicable pattern or unresolved stop and what to do next. A list of candidate fields or scores would make the form look authoritative and invite optimization of the record instead of settlement of the subject.

### E.24.CD:11 - SoTA-Echoing

| Source family | Current lesson for E.24.CD | FPF decision |
| --- | --- | --- |
| Shimizu and Hitzler 2024, and Eells, Dave, Hitzler, and Shimizu 2024. | Current modular-ontology and micropattern work favors ontology units that are understandable, extensible, aligned, reusable, and small enough to assemble. | Inspect repeated subject identity and direct-relation rules across named dependent uses; do not treat word frequency, common nouns, or record fields as admission evidence. |
| Norouzi, Hertling, Waitelonis, and Sack 2025. | Current process-ontology ODP extraction work shows that process-like and workflow-like forms can expose implicit design patterns that domain experts need to examine. | Recover the objects and predicates hidden by process, record, card, and field-list forms and check them against their subject patterns. |
| Nayyeri et al. 2025, and Oyewale and Soru 2026. | Current data-model-to-ontology and enterprise-KG work shows that schemas, documentation, relations, provenance, and validation can reveal ontology candidates while also encouraging schema-shaped overreads. | Treat project databases, tables, schemas, and enterprise data models as source material and detection cues for selecting the applicable subject pattern, not as ontology decisions; require bounded scope, agreement with each current subject pattern, and expert validation. |
| CYC microtheory line. | Lineage-only caution: context-bounded knowledge modules are a useful analogy for contradiction locality and scope-bounded ontology fragments. | Do not cite CYC as current decisive support for FPF ontic design and do not import CYC architecture as FPF law. |
| OWL, SKOS, RDF, and triple-store practice. | Infrastructure and expression lineage: these lines carry ontology descriptions, vocabulary links, queries, and serialization forms. | Use them as expression and publication caution only; they do not substitute for `U.Ontic`, do not show that labels are ontology, and do not answer FPF ontic modularization by themselves. |

Reopen this source comparison when a newer ontology-engineering or data-model-to-ontology source changes the selected criteria for reusable subject identity, minimal relation sets, bounded scope, validation, or source-form overread; do not reopen it merely because a new vocabulary, serialization, or KG tool appears.

### E.24.CD:12 - Relations

- **Builds on:** `E.24` for durable ontic settlement; `E.24.UK` for separate public U-kind admission; `C.2.1` for exact episteme constitution; `C.3`, `C.3.1`, and `C.3.2` for local typed projection; `E.24.PUB` for publication; the applicable subject-description pattern for representation correspondence, `A.6.3.RT` for representation transition, `C.29` for unresolved mathematical representation, transfer or reliance and `C.2.P.DR` for declarative-form overread; `A.6.5` for `SlotSpec` declaration and participant-designation discipline; `A.6.RSIR`, `A.6.F`, `A.6.P`, `E.10`, and `E.10.ARCH` for bounded ambiguity repair; and `F.18` for naming after the governed value is settled.
- **Coordinates with:** `A.6.RCD` when the missing piece is a relation-bearing claim that no current direct predicate closes. A local compound claim or predicate-definition episteme is neither a relation kind nor an occurrence; only a separately justified kind candidate proceeds through `E.24` and `E.24.UK`. It also coordinates with `E.17.0` for actual view membership; `A.1`, `B.1`, `B.2`, `A.14`, and `C.13` for a surviving constructed-whole question; `A.3.4`, `A.15.1`, the temporal patterns, and `C.28` for actual change, work, temporal, and causal claims; `A.6.0` and `C.29` for formal-substrate and mathematical-lens use; `C.22.PFR`, `C.22.2`, `E.18.1`, and `E.23` for actual Problem, problem-side formulation, and later problematization; `A.19` for the selected space; and `A.19.ECS` for evaluation-characteristic construction.
- **Used by:** DRRs and authoring work that must decide whether a recurring construct uses an existing subject pattern, remains one or several bounded epistemes, becomes a local typed projection, applies description or publication handling, receives wording repair, opens E.24, or remains unresolved.

### E.24.CD:End
