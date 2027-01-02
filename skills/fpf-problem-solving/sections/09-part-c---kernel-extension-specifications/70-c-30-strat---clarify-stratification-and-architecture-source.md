## C.30.STRAT - Clarify Stratification and Architecture Source Labels

> **Type:** Architectural precision-restoration subpattern under `C.30`
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain-name.** Stratification and architecture-operation source-label repair.

**Intent.** Help a reader decide what a source label such as `layer`, `level`, `tier`, `stack`, `ladder`, `rung`, `block`, `expert`, `cache`, `router`, or `gate` means in one sentence. Keep useful local language, but recover the object, relation, or claim before relying on it. This pattern introduces no universal kinds for these source labels or for stratification.

**Builds on.** `E.10`, `E.10.ARCH`, `E.8`, `F.19`, `F.18`, `C.30.P`, `A.22`, and `C.30`.

**Coordinates with.** `C.30.ASV`, `C.30.LCA`, `C.30.TFS-REL`, `C.30.ILC`, `A.6.M`, `A.6.F`, `E.18`, `C.16.P`, `C.16`, `A.19.SPR`, `C.2.P`, `E.17`, `C.29`, `C.28`, `A.10`, `G.6`, `B.3`, `A.20`, `A.21`, `A.15`, `A.2`, `G.5`, and `C.11`.

**Result boundary.** A practitioner receives a concise sentence or note that names the recovered object, relation, or claim and its useful conclusion. Name a next action or stop or return condition when it changes the intended use. Include a blocked overread only when it passes F.19's plausible-reader test.

### C.30.STRAT:0 - Use this when

Use this pattern when a source uses a compact architecture or stratification label and that word alone does not tell you what technical claim is being made.

Typical labels are `layer`, `level`, `tier`, `stack`, `ladder`, `rung`, structural uses of `vertical` or `horizontal`, and architecture-operation words such as `block`, `expert`, `cache`, `router`, and `gate`.

**What goes wrong if missed.** A useful local label is treated as ontology. A `layer` is assumed to be a composition scale, control layer, publication layer, scale window, or module boundary without deciding which. A `stack` is treated as architecture; a `block` as a module; an `expert` as a system-role kind or performer; a `cache` as a state or memory relation; a `router` as a decision policy; a `gate` as a gate decision. Word shape establishes none of these.

**What this buys.** The reader can keep the source word while making its meaning and safe use explicit. Once the object, relation, or claim is clear, use the pattern that defines, constrains, or tests it.

**First useful move.** Find what the reader needs to establish or do. Trace one use of the labelled thing in the source (§4.1). Where that use settles the meaning, explain what follows and any action still needed. Keep ordinary wording that already does this. If several readings still fit, say what follows under all of them and how to distinguish them (§4.1, step 7).

**Not this pattern when.** Do not detour through C.30.STRAT when the object, relation, or claim is already clear. Do not use it merely because a familiar word appears. Ordinary source prose with no FPF claim remains ordinary prose or a quotation.

When the task is to write a connected explanation using two or more structures, apply C.29.PO:4.3.1 after recovering the source meanings. In an N-tier architecture one machine may host several logical layers. Giving the reader both the function and its deployment lets them follow a move to another machine.

### C.30.STRAT:1 - Problem frame

Architecture and engineering sources use compact labels because they work in local practice. Neural-network prose says `block`, `expert`, `cache`, or `router`; control architecture says `layer`; organizations say `level` or `tier`; documentation says `section`, `stack`, or `view`; scale prose says `level`, `resolution`, or `coarse-graining step`.

These words are good recognition cues but poor stand-alone kinds. The same label can point to a selected structure, module relation, control relation, transformation-flow element, characteristic or scale, publication grouping, state, evidence claim, decision, or nothing beyond ordinary prose.

The repair question is: what does the label name in this sentence, what use does the recovered claim support, and which existing pattern supplies the needed definition, constraint, or test?

### C.30.STRAT:2 - Problem

A compact label can carry a useful source-local meaning while leaving the intended technical claim unclear to its receiver. Recover the claim and its use without inferring a kind from word shape or replacing an already clear domain term.

### C.30.STRAT:3 - Forces

| Force | Tension |
| --- | --- |
| Source-language usability vs ontology | Practitioners need compact local words; a technical claim needs the object or relation, its participants or bearer, its scope, and its allowed use. |
| Pattern placement vs applicable rule | C.30 placement does not decide the applicable rule: the recovered claim may belong to control, modules, flow, scale, publication, state, evidence, work, or decision. |
| Known meaning vs detour | When the object or relation is already clear, use its pattern directly. |
| Precision vs action | A type-correct result is still inadequate if it leaves the receiving question unanswered. |

### C.30.STRAT:4 - Solution

Try the instruction or inference in the terms of the work. Use §4.1 where the label leaves a choice unresolved. Once the meaning is clear, try a local repair before making a separate note. For example: `Here “gate” names the neural-network path selector; it selects which expert receives this token.` That sentence can be the complete result. Use E.18 when the receiving question needs the selected transformation-flow organization, path or crossing.

A sufficient sentence can be compared, handed on, or revisited as it stands. Retain a compact note when organizing the repair helps that use:

```text
StratificationSourceLabelRepairNote:
  sourceLabel:
  boundedTextSpan:
  recoveredObjectRelationOrClaim:
  actualParticipantsOrBearer?:
  sourceUseDisposition:
  patternRef?:
  repairedWordingOrDemotion:
  admissibleUse:
  stopOrReturnCondition:
  blockedOverread?:
  remainingReaderUse:
  disposition: direct-pattern-use | local-rewrite | ordinary-source-label |
    quote-only | reduced-use-cue | blocked-use | incomplete-rewrite
```

`groundedOverread?` is an alias for the same optional `blockedOverread?` value, selected through F.19's plausible-reader test.

The note is neither the selected structure nor the relation, claim, publication, or pattern result it points to. Omit it when the sentence is enough.

#### C.30.STRAT:4.1 - Recovery sequence

1. **Read the sentence and label.** Keep enough source context to tell what the sentence is doing; retain a copy when it is needed for the repair.
2. **Try the cheap exits.** Stop with ordinary wording or a quotation if it already serves the intended use. If the source already gives the technical term one clear local meaning, keep that term and use its rule directly. If one local rewrite makes the meaning clear, write it and stop. A controlled vocabulary or preferred-word list is not by itself a reason to replace useful domain language.
3. **Recover plausible meanings.** Treat the label as a designation, not as the object, relation, or claim. If it belongs to a named model, viewpoint, standard, or local vocabulary, recover that source-local convention first. Read what someone does with the labelled thing. Where the source uses a drawing, try changing how it shows a connection while keeping the arrangement fixed. Then vary the arrangement while leaving the drawing unchanged. For a claim about organization, follow the work that would depend on it. Locate the participants or the bearer of the property, what is said about them, when and where it applies and how the source is used. Where a change might concern more than one relation, vary each separately where possible, then vary them together. Check what would still work and which choices a rule has already settled (§4.2). If the source cannot settle which account is meant, keep the alternatives open. Include literal and metonymic readings when both are plausible.
4. **Choose by the recovered meaning.** Use the row in C.30.STRAT:4.2 that matches the recovered claim; separate several claims when they need different rules. Do not choose from the label alone. A standard or model may settle the label inside its declared use, but neither its status nor its popularity extends that meaning to another subject or source.
5. **Open only the needed rule.** Name the participants, relation, structure, characteristic, state, publication, evidence, work, decision, or other object that makes the claim true or false. Do not copy every possible field into the result.
6. **Return to ordinary wording.** State the recovered claim. Name the next pattern only when its contribution matters. Try cutting words and reread the result in context. Using only the remaining context and the conventions available to the reader, identify the referent again and derive the conclusion. If several readings fit, compare what follows on each (step 7). Restore anything needed for that use.
7. **State the result.** Give the useful conclusion and any next action or return condition the receiving use needs. Stop if the question is answered. Include a blocked overread only when it passes F.19's plausible-reader test. Where readings compete, try the next step on each reading. Keep what all support. Trace the first consequential difference back to a claim, instruction or convention that would distinguish them (C.30.P §4.1). If the needed meaning or use remains unresolved, state that limit through quote-only, reduced-use, blocked, or incomplete-rewrite disposition.

#### C.30.STRAT:4.2 - Recovered meanings and patterns to use

| Recovered meaning | Common source labels | What must become clear | Pattern to use |
| --- | --- | --- | --- |
| Control structure | `layer`, `level`, `tier`, sometimes `gate` | Which relation the design specifies or which control relation actually obtained, what the participants do, and the relevant rates or locality. A claim of supervisor-subholon feedback needs its B.2.5 basis. | `C.30.LCA` for the control account. Use B.2.5, dynamics, temporal, evidence, assurance or gate patterns for those further claims. |
| Selected structure or structural view | `layer`, `level`, `stack`, `block`, `view` | Trace the connections selected for the work. Establish how the chosen view depicts them, which it leaves out and when to return to the source. Use an `ArchitectureClaim` for claim content. Cite an `ArchitectureRelation` only when that relation obtains. | `A.22`, `C.30`, `C.30.ASV`, or the applicable C.30 subpattern. |
| Module, interface, or substitution | `block`, `cache`, `router`, `expert`, sometimes `layer` or `stack` | Module boundary, interface specification, substitutability relation, variation point, conformance relation, or reliance boundary. | `A.6.M`; stop using C.30.STRAT once that relation is clear. |
| Function or transformation flow | `block`, `expert`, `cache`, `router`, `gate`, sometimes `layer` | Identify the transformation or required effect, the participants, and any transfers the claim uses. For a graph node or path, identify what it represents. A flow valuation measures or assigns a value under its declared rule. | `A.6.F`, `E.18`, or `C.30.TFS-REL`. |
| Levels of model abstraction or refinement | `level`, `more concrete model`, `more abstract model` | The two models, their common inquiry and interpretation, which ways of filling in the details still satisfy the earlier assertions, whether the new model admits at least one completion and only such completions, and which answer ceases to be possible if the step is strict for that inquiry. | `B.5.MR:4.2–4.3` |
| Characteristic, scale or mathematical lens | `level`, `tier`, `ladder`, `rung`, `layer`, `stack`, `block` | What was measured or classified, on what scale and by what rule? For a score, identify the scoring rule. When changing resolution or grouping measurements, identify the range and the information the decision still needs. For a mathematical analysis, state what it establishes and when to stop. A measured value or band alone says nothing about how the system is divided into levels. | `C.16.P`, the applicable characterization pattern, or `C.29`. Use C.29.PO:4 for an ordering, a name for a position or an interpretation of *scaleless*. |
| Episteme, publication, view, or source use | `stack`, `layer`, `section`, `view`, `cache`, `gate` | Description episteme, publication unit, face, form, carrier, source-currentness or source-use relation, source-return condition, or ordinary publication label. | `C.2.P` for a remaining epistemic distinction; otherwise use `C.2.1` for episteme content, `E.17.0` for `U.View` membership, `E.17` for reader-facing publication of an accepted account, `E.24.PUB` for publication availability, or the pattern defining the source-use claim. |
| State, currentness, time, or dynamics | `cache`, `stable`, `level`, `readiness`, sometimes `gate` | Bearer, state frame and values, validity window, currentness relation, dynamics, temporal aspect or rate band, authored temporal-claim adequacy, and reopen condition. | `A.19.SPR` only while the state-family meaning is unresolved; otherwise `A.3.3`, `C.27.TA`, `C.27`, or the applicable state or temporal pattern. |
| Evidence, assurance, gate, work, decision, or causal use | `gate`, `proof`, `safety`, `decision`, `work`, `effect`, or any label used as authority | Evidence path, assurance argument, constraint-validity record, gate decision, Work occurrence, decision record, causal-use record, and any limits imposed by the applicable pattern on that claim. | `A.10`, `G.6`, `B.3`, `A.20`, `A.21`, `A.15.1`, `C.11`, `C.28`, or the applicable neighboring pattern. |
| Ordinary source-label non-use | any source label | No FPF claim remains after the sentence is read in context. | No precision-restoration pattern; keep ordinary wording, quote it, reduce its use, or block reliance. |

**Functional layers and modular levels.** A functional layer groups functions by what they contribute or are intended to achieve. A module interface states conditions under which another module can use or replace what it supplies. To speak of modular levels, name the order, such as enclosure by a composite module or an acyclic dependency among modules. Two peers may exchange data through a well-defined interface. Their exchange alone supplies no higher or lower module. Dependencies can leave some modules unordered. When a numbered level for each module matters, state how the levels are assigned. A functional layer can span several modules and a module can serve several functions. Use A.6.F for the functional contribution and A.6.M for the module and interface claims.

**Does reuse help as demand grows?** Vary demand and the diversity of inputs separately where possible. Trace what work is saved and which costs remain or grow. Identify any formal bound and which assumptions would have to hold in use. For a count of function calls under memoization with exact keys, distinguish first requests from repeats and establish what remains stored after each request (§4.5a).

**Parts, extent and model abstraction.** To move from a part to its whole, identify what the proposed whole does or expresses and how the part contributes to it. Check which relation makes it a constituent of this kind of whole (A.1 §4.3). For installed equipment, use the assembly record and the connections in the installation to check what it is actually part of. “Review the installed instrument, then the rack assembly of which it is a component” makes that move. A spare instrument stored in the same rack would require a different account. “Use a simpler model of this instrument” can leave the assembly untouched. A system breakdown may define numbered *system levels* relative to a reference whole and a rule for assigning depth. With technical readers who use *holon*, *holon scale* identifies where in a specified part–whole relation the inquiry takes place. For another kind of whole, establish its own relation. A method can admit a sampling technique; records of a particular job can show that the crew used it on Friday. When the question is about size, state the physical quantity and basis of comparison. B.5.MR compares what two models admit for the same inquiry.

“Separate the layers” could ask a team to separate responsibilities in the code or to put components on separate hosts. Several logical layers can run on one physical tier. Trace what the team needs to change or keep working. On paper, vary the division of responsibilities in the code and the placement on hosts separately where possible, then together. Compare what each arrangement would allow with the intended use and check whether a rule already fixes either choice. A stack diagram can show order of calls, dependence, or simply which techniques are used together. To infer precedence or support, identify the connection that gives that inference. [Microsoft, N-tier architecture](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier)

Two occurrences of the same tagged sensor in different boxes can denote one sensor serving two systems. Check its identity and function in each. An inventory table and two system schematics can agree about that arrangement. Removing a duplicated icon, correcting an inaccurate inventory and installing a second sensor are different assignments. A.22:4.3a supplies the test for orientation in a representation.

In a functional account, *functional layer* names the local kind of grouping defined by its organizing contribution. Identify the organizing function and the membership criterion. An analyst can group observations in one layer of a model to locate information loss. In a design, identify the functions allocated to the proposed observation layer and the estimates it is to deliver. For a claim about an operating installation, trace who or what produces the estimates and how the intended users obtain them. Different Methods can realise the same functional layer. When the source uses *layer* to designate the repeatable Method itself, identify that Method under A.3.1. Call the Method composite when its construction admits the specified constituent Methods and organizes their contributions under B.1.5.CM. If the layer denotes a functional grouping, the composition claim concerns its implementing Method. Membership of that Method in a further encompassing Method needs its own basis. A supervisor's command to a controller may establish a control relation across layers while both perform separate Methods. Use C.30.LCA or C.32.LCA for that relation. Library.Reference:6.2.2 collects the working terms for these different uses.

When a source names several functional layers, ask what orders those groups for the present claim. A grinding operation can supply material to packing; two different grinders can supply packing independently. A supervisor can set the speed limit that local regulators apply; their observations can travel back. Receiving a result and being subject to a control decision are different relations, even when the same network carries both messages. On a flowsheet, a layer may instead group symbols, dimensions or labels that a reader can show or hide. If a controller actually loads a diagram as its program, trace its interpretation and commands as part of the operating arrangement. E.18:5.1, E.18.2:4.3 and C.43:4.1.1 supply the corresponding subject tests.

**When a level claim matters.** When an explanation, comparison or design relies on a sentence such as “X is at level L” or “A is above B,” name the subject at stake (the `EntityOfConcern`), what is being ordered, compared, grouped, or mapped, the relation or scale mapping that gives the claim its meaning, when it applies, and whether the sentence asserts, proposes, assumes, or illustrates the claim. Apply the same test when `layer`, `tier`, `band`, `scale`, or `stage` carries the stronger claim.

A named model or standard may provide this mapping within its declared use; its status does not extend the claim beyond that use. The source word may remain, but these facts—not the label—carry the claim.

A list, diagram row, first-then order, carrier section, curriculum, scale label, stage sequence, or coarse-grained description does not establish a subject level by form. If the facts are missing, keep the wording local or illustrative and block reliance on the stronger level claim.

**When orientation carries the claim.** Try redrawing the same connections left to right. An instruction to follow a signal from sensor to controller can survive that redraw. An instruction to place a sensor above the liquid requires a height reference in the installation. Check what the marks denote and what orientation expresses under the drawing convention (A.22:4.3a). Keep literal spatial directions under their reference frame. For a Method-architecture question, C.30.ASV:4.5a helps choose the structure; the axis does not choose it.

#### C.30.STRAT:4.2a - Same-sentence claim boundary

One sentence may use a source label while making several claims. Split them instead of adding a local catalogue of everything the label does not prove. C.30.STRAT repairs the label; the applicable pattern defines, constrains, or tests each separate claim. The table above lists common destinations, not a mandatory reading list.

For a dated Work claim, recover the performer basis under A.13 and independently admit the Work under A.15.1. Use F.6 afterward only for assignment-bound attribution. The source word *expert*, ordinary practitioner action or instrumental use of a pattern does not require inventing those identities.

#### C.30.STRAT:4.3 - Source-label cue table

Trace what the source says someone can do with the labelled thing. Try the next step on the readings suggested by the table and the source (§4.1, steps 3 and 7). It is not a required sweep of every meaning; stop when the intended claim is recoverable.

| Source label family | Recovery discipline |
| --- | --- |
| `layer` | Do not choose by the word. Test control structure; selected structure or structural view; module or interface; scale or mathematical lens; and publication or source-use meanings. |
| `level` | Before relying on “X is at or above level L,” name the subject, what is being ordered, compared, grouped, or mapped, the relation or scale mapping that gives the claim its meaning, when it applies, and whether the claim is asserted, proposed, assumed, or illustrated. List order, a diagram row, first-then sequence, carrier section, curriculum, scale label, stage sequence, or coarse-grained view supplies none of these. Then test holon or aggregation use only when a named relation or structure pattern defines it; when the level concerns what two models permit for one inquiry, use B.5.MR. Otherwise test characteristic or scale, ordinal classification, organization scope, Work scope, evidence scope, publication grouping, or ordinary source-label non-use. |
| `tier` | Test deployment, service, organization, classification, aggregation, and publication meanings. When the sentence makes one of those claims, use the pattern that defines or tests it; `tier` itself is not the ontology. |
| `stack` | Test signature or slot construction, relation set or relation chain, architecture or control arrangement, aggregation arrangement, virtualization arrangement, deployment arrangement, publication-section ordering, or ordinary source-label non-use. A stack is not architecture by itself. |
| `ladder` and `rung` | Recover the arrangement and the meaning of a position within it. Pearl’s ladder separates three classes of causal questions under C.28:4.1. For a claimed ordering, choose and justify the comparison in C.29.PO. A class required by an external policy uses that policy’s stated conditions. |
| `degree`, `grade`, `rank`, `hierarchy`, `scaleless` | What does the word let the reader determine here? In a simple undirected graph, a node’s *degree* counts the edges meeting it. For a *grade*, *rank* or *hierarchy*, find the rule that assigns a class or orders the elements (C.29.PO:4.3). In systems thinking, *scaleless reasoning* can mean following a connection across the scales the question calls for (C.39.SA:4.1). For a method used independently at several sizes, or a model transformed under physical rescaling, see C.29.PO:4.4. A source that distinguishes *cross-level* for positions on one axis from *cross-scale* for interactions between axes uses its own definition of those axes. |
| `block` | Test module or interface, selected structure or structural view, function or transformation flow, mathematical lens or coarse-graining, evidence, causal use, gate, and decision meanings. |
| `expert` | In MoE-like prose, first test submodel, subholon, specialized transformation, path-selection relation, candidate-selection relation, ordinary wording, or source-label non-use. If claim-bearing wording still means only “role,” use `E.10.ROLE`; then recover independently any local system-role kind, separate System-classification judgment, obtaining assignment, performer System, Work occurrence, complete F.6 basis only when assignment-bound Work attribution is at issue, responsibility or authority relation, or another subject relation. Infer none from `expert`. |
| `cache` | Test module-interface, flow buffer or path, state or currentness, capacity characteristic, latency characteristic, memory characteristic, reuse characteristic, source-currentness, publication cache, temporal-aspect or rate-band claim, authored temporal-claim adequacy, or ordinary source-label non-use. |
| `router` | Test path selection, flow relation, transformation function or selection function, module-interface relation, candidate selection, decision, ordinary label, local system-role kind, separate System-classification judgment, obtaining assignment, or Work only when that claim is being made. |
| `gate` | Test constraint-validity record or gate-decision record, gating function, path selection, flow relation, publication label, or ordinary source-label non-use. A source label `gate` is not gate passage. |

#### C.30.STRAT:4.4 - Choose by recovered meaning

C.30 placement does not decide the recovered meaning. After recovery, use the rule that defines, constrains, or tests the object or claim.

**What does the gate control?** Follow one input through the rule. Does a score select a destination, scale a contribution, decide whether to update stored state or stop further work? Trace what each alternative leaves available to the next operation. A component skipped on this step may still supply its earlier state. Where destinations have limited capacity, keep the input fixed and vary the other requests that can arrive with it. Apply the rules for admission and overflow to the whole group. Could the preferred destination stay the same while a different result reaches the user? To design for simultaneous demands use [C.32.LCA §4](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca4---solution). To identify what actually reached the user use [C.30.TFS-REL §4](74-c-30-tfs-rel---use-transformation-flow-structures-and-networ.md#c30tfs-rel4---solution).

#### C.30.STRAT:4.5 - Worked cases

| Wording | Repair |
| --- | --- |
| `The module layer is stable.` | Find out what the maintainer wants to keep stable. If clients must work across a replacement, identify the interface guarantees they rely on. Check whether the replacement meets them for the calls those clients can make, including calls the new contract would exclude. If the author means that the same diagram has been published for two releases, compare the two diagram editions. Use only the matching pattern: for example `A.6.M`, `C.16.P`, `C.29`, `C.2.P`, `A.19.SPR`, `A.3.3`, `C.27.TA`, or `C.27`. |
| `The expert routes the token.` | Trace what determines where this token goes. For a fixed assignment, look up the rule and apply it to the token. For a scoring rule, follow the scores through selection and any limit on capacity. Check which submodels, if any, receive the token and which operation made that choice. In mixture-of-experts prose, test submodel or subholon, specialized transformation, path selection, architecture-to-flow relation, candidate selection, ordinary wording, or non-use. Only an unresolved claim-bearing use of *role* opens `E.10.ROLE`; any system-role kind, classification, assignment, performer, Work, responsibility, or authority claim must be established independently under its pattern. |
| `The cache proves the architecture scales.` | Recover the cache's subject, the scaling claim and grounds appropriate to that claim. A formal bound may follow by derivation under stated assumptions; empirical performance and named assurance claims need their own grounds. Use only the corresponding domain, measurement, evidence or assurance branch. |
| `The LCA upper layer guarantees safety.` | First decide whether `layer` names a control relation. If so, C.30.LCA records the relation, participant meanings, rate band, and relevant locality or model-use boundary. Safety, evidence, assurance, dynamics, temporal, and gate claims remain separate. |
| `The architecture description places service logic in the application layer.` | Recover the description's declared viewpoint or model-kind convention and what `application layer` means there. It may be a useful grouping in the description. State separately any claim that the described system itself has an obtaining layer, dependency, module, control, or flow relation; neither the diagram position nor architecture-description conformance establishes that world-side claim. |
| `Our operating model has strategic, coordination, and execution levels.` | To decide who can reassign work, inspect the delegation between the roles. To decide which shifts a dispatch rule permits, compare models of that decision. A disciplinary model may permit either shift while a site's standing instruction permits only the early shift. The latter is a more concrete model for that choice under B.5.MR. Writing “either shift” as `shift ∈ {early, late}` with those meanings makes the alternatives explicit. It still permits both. Restricting the choice to the early shift can be done in words. Staff at several ranks can use the very same rule. To establish when one order was actually dispatched, inspect the occurrence. If the three terms only name sections of a document, use them as headings. |
| `This gate selects the winning architecture.` | A neural-network gate or router uses `A.6.F` or E.18; an internal-constraint result uses A.20; a project gate decision uses A.21; a selector-facing set-result declaration uses G.5, while a local choice among already available options uses C.11. The label alone decides none of these. |

#### C.30.STRAT:4.5a - What a cache saves — a worked repair and a proof of the call count

For `The cache proves the architecture scales`, do not hide the split inside one formal record. Read it as three candidate claims:

1. `cache` may name a state-bearing module, interface arrangement, flow buffer, or ordinary source label; the sentence does not yet decide which;
2. `proves` needs grounds appropriate to the claim: a formal derivation under stated assumptions, support for an empirical claim, or the argument required by a named assurance use. Retain proof wording only within the established scope;
3. `scales` requires a characteristic and bearer, comparison or scale construction, architecture scale-preference claim, or mathematical-lens use.

If the source describes reuse of a stored response, a compact repair could read “Trace what a request retrieves from this cache and which work that saves. Compare that saving with the lookup and storage costs as demand rises. To check a promised response time, include waiting and the work still needed on a miss.” If the source leaves the meaning of *cache* open, keep that limit on the interpretation. Check any stated limit and the loads it covers. If the source only says “scales”, try varying the number of requests and the number of distinct inputs separately. Trace what that changes in the computation. For a practical comparison, follow the change to what users still need to do under heavier load. Keep that test separate from what the source actually claims. Identify what ‘cache’ refers to through `A.6.M`, `A.6.F`, E.18, `A.19.SPR` or `A.3.3` as appropriate. Use `C.16.P` for an unclear characteristic and `C.31.ASAP` to compare architecture preferences under scale. Return to `C.29` for unresolved mathematical formulation, transfer or reliance. Use `A.10` for a replayable source use, `G.6` for a citable provenance path and `B.3` for a named assurance use. A sufficient answer to one question remains usable within its boundary.

For a formal result, suppose a memoizer processes requests one at a time, starts with an empty cache, uses exact input keys for a pure deterministic function `f`, stores each computed result, and retains all entries. On a hit it returns the cached value without calling `f`; on a miss it calls `f` once and stores the result.

To count calls, separate a first request for an input from a repeat. The empty cache starts with no entries. Each new input adds just its own result. A repeat finds that result and leaves the entries unchanged. Thus after every request the cache contains exactly the inputs seen so far as keys, each with its value `f(x)`. That statement is the invariant. Neither the number of keys nor the results for different inputs need be constant. Therefore `N` requests with `k` distinct inputs cause exactly `k` calls to `f`. With distinct inputs `k = N`. Fewer calls than one per request require repeats. This derivation can finish that mathematical question without measurement or an assurance record.

Eviction or state-dependent outputs change the premises and require a different argument. The result alone predicts neither wall-clock speed nor the behavior of an implementation that has not been shown to satisfy the premises.

#### C.30.STRAT:4.6 - Lowering and reopen conditions

A repair remains usable while its source meaning, applicable rule and conclusion remain clear for the intended use. Reopen or narrow it when the label begins carrying another relation or claim, the object becomes clear and makes this detour unnecessary, the interpretation was chosen from word similarity rather than evidence, or the repair still fails to answer the receiving question.

Use ordinary wording or quotation when that is the intended result. Narrow or block a stronger use when its needed object, rule or support cannot be recovered; an adequate answer needs no invented next action or return condition. Include a blocked overread only when it passes F.19's plausible-reader test.

### C.30.STRAT:5 - Archetypal Grounding

| Template element | `U.System` illustration | `U.Episteme` illustration |
| --- | --- | --- |
| Source-label cue | A neural-network source says an `expert block` sits above a `router layer`. | A publication note says a `cache layer` keeps a diagram or view current. |
| Recovery result | Check what ‘above’ means in that source before inferring any routing direction. Learn which operation chooses the receiving submodel for a particular token. For top-one routing, use the scores and tie rule to find the preferred expert. Check the other tokens competing for its capacity and the admission rule. On overflow, does the token go to another expert, wait or pass through a residual connection without that expert’s contribution? | Identify the revision in question from the work the diagram will support. A past installation may call for the revision used then, even if the source has since changed. Compare that revision with the one from which the cache entry was generated. For the question at hand, trace a connection from the source to the diagram. Check its participants, direction and any condition on its use. Use an intact copy of the right revision when every connection the answer depends on can be read this way. |
| Next move | Use `A.6.M`, `A.6.F`, E.18, C.30.TFS-REL, G.5, or C.11 only for the recovered claim. | Use the episteme/publication route in C.30.STRAT:4.2, or A.19.SPR, A.3.3, C.27.TA, or C.27 only for the recovered claim. |

### C.30.STRAT:6 - Bias-Annotation

Recover the claim from its source use instead of word shape. Keep ordinary prose and already clear domain terms; a known meaning uses its rule directly.

### C.30.STRAT:7 - Conformance checklist

| ID | Check |
| --- | --- |
| `CC-C30STRAT-1` | The source word remains a source label until an object, relation, claim, or ordinary non-use is recovered. |
| `CC-C30STRAT-2` | The repaired sentence makes its meaning, needed participants or bearer, and useful conclusion recoverable. Add a next action or return condition only when the use needs it; an optional blocked overread passes F.19's plausible-reader test. |
| `CC-C30STRAT-3` | No universal kind is minted for layer, level, tier, stack, ladder, rung, block, expert, cache, router, gate, or stratification. |
| `CC-C30STRAT-4` | The recovered meaning selects the applicable rule; the label and C.30 placement do not. |
| `CC-C30STRAT-5` | A known object or relation uses its pattern directly, without a restoration detour. |
| `CC-C30STRAT-6` | Several claims compressed into one sentence are separated; they are not forced under one label or invented common head. |
| `CC-C30STRAT-8` | The engineer gets a usable sentence; a compact note is optional when it helps the receiving work. |
| `CC-C30STRAT-9` | A consequential level claim names the subject, says what is being ordered, compared, grouped, or mapped and how, states when the claim applies, and marks it as asserted, proposed, assumed, or illustrative. No list, diagram row, first-then order, carrier section, curriculum, scale label, stage sequence, or coarse-grained description supplies that claim by form. |
| `CC-C30STRAT-10` | A label is treated as a designation in one bounded source use. Any model, viewpoint, standard, or local-vocabulary meaning is preserved in that use without becoming a universal kind or relation. |
| `CC-C30STRAT-11` | An architecture-description element is distinguished from the architecture or other world-side subject it describes; any claimed subject relation is stated and tested separately. |
| `CC-C30STRAT-12` | Clarify a label when its plausible readings change what the recipient can explain, infer or do. Keep a well-defined local term and identify the relation that supports the reading. |

### C.30.STRAT:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Source label as ontology | `layer`, `block`, `expert`, `cache`, or `gate` is treated as a kind by name. | Recover the object or relation, or keep ordinary source wording. |
| C.30 takeover | Every structure-like word is treated as an architecture claim. | Choose from the recovered meaning; use the rule for the control, module, flow, scale, publication, state, evidence, work, or decision claim. |
| Standard-label overreach | A standard or popular model uses `layer` or `level`, so its local convention is treated as a universal subject structure. | Preserve the convention inside its declared source use; state and test any wider object, relation, mapping, or architecture claim separately. |
| Controlled-language purge | A preferred-word rule deletes a clear domain term or replaces it with formal apparatus although no reader action was at risk. | Keep the term. Where plausible readings would change the conclusion, its grounds or the action, clarify just that difference (§4.1). |
| Level by layout | A list, vertical diagram, first-then flow, carrier section, curriculum, scale label, stage sequence, or coarse-grained description is treated as a subject stratification. | Keep the wording local, or name the subject, say what is being ordered, compared, grouped, or mapped and how, state when the claim applies, and mark it as asserted, proposed, assumed, or illustrative; then use the pattern that defines or tests that claim. |
| Expert-as-role false positive | `expert` in mixture-of-experts prose is treated as a system-role kind, assignment, performer, Work, responsibility, or authority by word alone. | First test submodel, transformation, path selection, candidate selection, or ordinary non-use. If a claim-bearing use of *role* remains, use E.10.ROLE; identify each claimed system-role kind, classification judgment, assignment occurrence, performer System, or Work occurrence under its pattern; assert a responsibility, authority, or other relation only when its defining predicate independently obtains. |
| Gate-as-decision false positive | A gating function, UI label, or source word is treated as gate passage. | Use A.20 or A.21 only for constraint-validity or gate-decision claims; otherwise use the applicable function, flow, publication, or ordinary-label result. |

### C.30.STRAT:9 - Consequences

| Benefit | Trade-off or mitigation |
| --- | --- |
| Local labels remain usable without becoming root kinds. | Clarify the label only where different readings change what follows, why or what to do. Keep ordinary prose that already serves its purpose. |
| A compressed sentence no longer hides several claims under one word. | The repair may name several applicable patterns, but only for branches that the sentence contains. |

### C.30.STRAT:10 - Rationale

Stratification words compress local practice. That compression is useful for recognition and unsafe as a substitute for an object, relation, or claim. C.30.STRAT therefore keeps the source word, recovers what it means in the sentence, and returns the reader to the technical rule.

### C.30.STRAT:11 - SoTA-Echoing

The sources below contribute designation discipline, the architecture-description distinction and bounded use of controlled language. Their combination helps recover the claim while preserving a sufficient ordinary sentence. A standard's scope still bounds the distinctions it supplies.

| Source or practice | By-value decision | Contribution carried into this pattern | Limit and receiving loci |
| --- | --- | --- | --- |
| [ISO 704:2022, *Terminology work — Principles and methods*](https://www.iso.org/standard/79077.html) | Published terminology-work standard checked 2026-08-22. **Adapt:** distinguish objects, concepts, definitions, and designations before standardizing a term; do not require a terminological entry for every ordinary sentence. | Treat `layer`, `level`, `gate`, and their neighbours first as designations in a bounded source use. Recover the object, relation, or claim before choosing a technical pattern. | A designation is not the thing or claim it helps name. Applied in recovery steps 2-4, the cue table, CC-C30STRAT-1/10, and the standard-label anti-pattern. |
| [ISO/IEC/IEEE 42010:2022, *Architecture description*](https://www.iso.org/standard/74393.html) | Published architecture-description standard checked 2026-08-22. **Adopt narrowly:** distinguish an entity's architecture from an architecture description and recover the viewpoint or model-kind convention used by the description. **Reject:** using this standard as a system ontology, architecting Method, or proof that a described layer exists in the world. | When a label occurs in an architecture description, recover first what the description element means in its declared model or viewpoint; state separately any world-side structure or relation the sentence claims. | Architecture-description conformance is not architecture truth. Applied in recovery steps 3-5, the architecture-description worked case, the level-claim boundary, and CC-C30STRAT-11. |
| [ASD-STE100 Issue 9 (2025), *Simplified Technical English*](https://www.asd-ste100.org/) and its [scope explanation](https://www.asd-ste100.org/about_STE.html) | Controlled natural language checked 2026-08-22. **Adapt:** use short direct sentences and disambiguate a word when misunderstanding changes action; preserve subject-specific nouns and verbs. **Reject:** applying its controlled dictionary as a universal FPF vocabulary or deleting clear domain terms by lexical rule. | Keep the cheap exit and shortest repair; split compressed claims; preserve an already clear source-local technical term. | Controlled-language conformance cannot choose ontology and is not needed for every prose use. Applied in recovery steps 2 and 6, CC-C30STRAT-8/12, and the controlled-language-purge anti-pattern. |
| FPF `E.10`, `E.10.ARCH`, `F.18`, `F.19`, and the subject patterns | Internal contributions. **Adopt:** use F.19 to start with what the reader needs to do. Use E.10 to notice ambiguous wording. Identify the things and relationships the work depends on before choosing terms. Keep the local meaning and return to the pattern that defines or tests the claim. | One short repair states the recovered meaning and useful conclusion, with any needed action, return condition or blocked overread justified through F.19. | The combined use preserves a sufficient early exit and directs unresolved claims to their subject rules. Reconsider it when those rules change the needed repair. |

Reopen only the affected cue, worked case, check, or pointer when a source changes. Reopen the wider pattern when a current approach demonstrates a meaning-recovery method that is more reliable at comparable reader effort, or when the present method misses a consequential reading or would send clear ordinary language through unnecessary formal repair. To establish such a failure, follow the source convention and the steps in §4.1 to the first conclusion or repair they would license. For a claim about how often readers actually err or how much effort they spend, use comparable work records.

### C.30.STRAT:12 - Relations

- E.10 supplies wording cues; E.10.ARCH helps recover a still-unresolved FPF meaning or relation.
- C.30.P is the broader architecture and structure wording repair; C.30.STRAT is the narrow recurring source-label case.
- Use A.22, C.30, C.30.ASV, C.30.LCA, C.30.TFS-REL, or C.30.ILC only for the selected structure, architecture relation, view, control, flow, or conflict question each pattern defines or tests.
- Use A.6.M for recovered module and interface relations; A.6.F for recovered function claims; E.18 when the selected transformation-flow organization, path or crossing is needed; C.16.P, C.16, C.29, C.31, or C.31.RSA for recovered characteristic, scale, mathematical-lens, reusable-locus, bespoke-residue, or report-only-share claims.
- Use the episteme, publication, and source-use routes in C.30.STRAT:4.2; A.19.SPR for unresolved state wording; the applicable state rule, A.3.3, C.27.TA, or C.27 for recovered state, dynamics, temporal, or rate claims; C.28 for causal use; A.10 and G.6 for evidence; B.3 for assurance; A.20 for internal-constraint results and A.21 for gate decisions; A.15.1 for Work; A.2 for system-role kinds; G.5 for selector-facing set-result declarations and C.11 for local choice among already available options.
- C.33, C.34, and C.35 handle captured, lost, preserved, generated-carrier, or discovered-carrier structure when those claims are at issue.
- A recovered level claim returns to the pattern that defines or tests its subject relation or mapping. C.30.STRAT establishes no level by itself.

Stop when the repaired source label supplies the needed meaning and conclusion. Use the defining or testing pattern for each recovered object or claim, and keep its rules there.

### C.30.STRAT:End
