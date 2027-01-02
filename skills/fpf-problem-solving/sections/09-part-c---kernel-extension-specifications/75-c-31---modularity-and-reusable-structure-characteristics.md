## C.31 - Modularity and Reusable Structure Characteristics

> **Type:** Characterization pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.31:1 - Problem frame

Use this pattern when modularity or reusable-structure language is doing work in an architecture discussion and the practitioner needs to know which few characteristics matter, what they explain, which changes might help, and whether any measurement or comparison is admissible.

**Which decisions can I leave to separate designers?** Start with a change that one designer might want to make. Follow its effect to what others will have to supply. Find which choices they each need to make for themselves and what the parts must do together. Look especially at decisions that are still open or have already changed. Trace who can propose a different division of the work (§4.1.1). A [combination that defeats that function](75-c-31---modularity-and-reusable-structure-characteristics.md#c31411---which-choices-can-remain-independent) can reveal a missing interface or force a common decision. Section 4.1 gives the optional `ModularityVectorLite` form.

For a problem in service, locate a step where work stops, waits or has to be repeated. Compare what that step needs with what each supplier provides. If a dependence on another part could explain the problem, try changing that dependence (§4.1). A difference in what you would need to check, change or do again suggests a characteristic worth investigating. A local indicator with its limits can suffice for a report.

Claim-use boundary: before relying on a characteristic for comparison, causal explanation, assurance, selection or another further use, establish the grounds required by that claim. Making a qualified local account available to an audience preserves its limits; publication alone does not turn it into a measurement or a selection result. Add only the information on which the receiving use depends.

What goes wrong if C.31 is missed:

- "modular" becomes a binary label;
- a single modularity score hides incompatible characteristics;
- interface publication is confused with substitutability;
- internal cohesion is improved while evidence reuse gets worse;
- bespoke residue moves from templates into work or assurance; and
- complexity language becomes a commensurable score without a declared characteristic, scale, measurement basis, comparison basis, or admissible-use boundary.

What C.31 buys in practice: the practitioner can choose the modularity characteristic that matters, identify a warranted repair, and determine what further measurement, evidence, causal, scale, selection or accounting grounds the intended use requires.

For a question limited to one of the following, use the indicated pattern instead of C.31:

| Question | Pattern |
| --- | --- |
| Source-label recovery | `C.30.STRAT` |
| Module-interface relation repair | `A.6.M` |
| Reusable-structure accounting | `C.31.RSA` |
| General measurement admissibility | `C.16` |
| Quality-family claim | `C.25` |
| Architecture scale-preference claim | `C.31.ASAP` |
| Mathematical-lens use | `C.29` |
| Candidate architecture synthesis | `C.32` |
| Selection | `G.5` for selected-set result declaration; `C.11` for local choice |

### C.31:2 - Problem

Architecture work often asks for more modularity, better reuse, lower coupling, more explicit interfaces, cleaner allocation, or less bespoke residue. These phrases point to engineering work, but they do not name one scalar property.

Modularity can improve along one characteristic while worsening another. A design can reduce external coupling and increase interface alphabet size. A platform can standardize interfaces and create unhelpful rigidity. Evidence reuse can improve while functional-to-module allocation remains tangled. A report can show a high reuse share while hiding source-return work or residual uncertainty.

Describe the few properties that determine what can be changed independently and what must still work together. They can explain the difficulty or suggest a repair. A small vector can retain those distinctions. It does not promise that every characteristic is measurable now, comparable across cases, causal, admissible for decision use, or evidence-backed.

### C.31:3 - Forces

| Force | Tension |
| --- | --- |
| Fast architecture repair vs measurement admissibility | Practitioners often need the next modularity move before a full measurement template exists. |
| Characteristic plurality vs scalar pressure | Different modularity interpretations have different subjects, scales, evidence, declared measurement or comparison basis, subject-pattern needs, and risks; one score hides that plurality. |
| Useful proxy vs proxy substitution | A cheap share, count, or graph interpretation can guide local repair, but it may become a false quality, evidence, or decision claim. |
| Module-interface view vs broader structure | Modularity can involve functions, flows, control, work, evidence, data, placement, or scale, not only modules. |
| Local repair vs cross-case use | A local diagnosis can stop at report-only use. Cross-case comparison needs the bearers, characteristic and comparison rule under C.16, with C.25 when a broader quality claim is made. G.5 governs a selected-set declaration and C.11 a local choice. E.24.PUB governs publication and audience availability; E.17 applies when a source-backed face and return are needed. |
| Complexity pressure vs complexity ontology | Residual pressure and growth signals are useful, but complexity is not one commensurable architecture characteristic. |

### C.31:4 - Solution

C.31 defines and constrains modularity and reusable-structure characteristic assertions as C.16-compatible characteristic heads, composite descriptions, lens-backed characteristic interpretations, temporal or scale-sensitive characteristic interpretations, causal-use-sensitive characteristic interpretations, or report-only proxies. It starts from action guidance and adds fields for beyond-local-repair use only when a use being made requires them.

#### C.31:4.1 - Which dependencies matter? Using `ModularityVectorLite`

What must someone establish or do? They may need to explain a delay, replace a module, qualify an interface or service a variant. Try varying what one participant supplies while the other does the same job. Compare using it directly, asking again, adapting it or doing without it where these are possible. Look for a difference that changes the answer or action. Use §4.5 to find a way to describe or measure it. For a substitution, trace the part’s contribution through the receiving equipment to the service the replacement must sustain. Use operating records or the proposed use to establish the loads, surroundings and interactions the part would face. Vary its response to find how closely the part must fit and how it must behave to sustain that service. Check any prescribed limits separately. Compare replacements over that range. A shared interface name can help find candidates. A check that covers the required fit and behavior can establish technical eligibility directly. If the governing rule makes that result sufficient for admission, apply it. If the installation requires a separate acceptance decision, recover who holds it and whether they accepted. To claim that changing the interface would save work, compare the installation, migration and qualification work under the alternatives over the same planned uses. `ModularityVectorLite` can retain the account.

If the proposed change is selection, pruning, distillation, ablation, block substitution, memory or cache placement, gating, routing or architecture search, what will actually change? Identify the block, layer, expert, cache, router or gate in that design. Recover the affected relations and the work they support. An operation can point to a change in the options available or in a flow across an interface. A benchmark on its own need not tell you which one. For ambiguous terms use C.30.STRAT.

**Could we remove a connection?** Trace the connection to the result someone uses. How much could that result change and still serve? Even when today's output stays the same, try the next permitted change. Can the design still make it? A zero weight can receive an update. Pruning can prevent that update, while a rule for growing new connections can restore the option. To claim a saving, follow the work into the implementation. Does it skip the operation, free its storage or still process a zero? To find what can replace the original, try carrying over just the arrangement, just the settings where they still fit, or the method of preparing a replacement.

**What design did pruning suggest?** Look for where connections survived. With the same number available, try a different distribution across the parts. To compare the structures, ask how each would serve if trained from scratch under the same training policy and budget. To assess the advantage of keeping the weights, hold the structure fixed and compare starting with those weights against a fresh start. If the budget is for computation, count work per update. The same number of passes over the data can cost more in one design. To choose how to obtain the next model, include any work still needed to find its structure ([C.38 §4.1](104-c-38---construct-comparable-ways-to-obtain-one-result.md#c3841---follow-the-seven-step-same-result-sequence)).

A change in preparation can leave all the connections in use unchanged. In model distillation, identify what the teacher supplies during training and what the learner must obtain when serving a request. Does the learner need the same observations, the same choices or just a way to achieve the required effect ([C.40 §4.7](122-c-40---develop-branching-search-from-reusable-material.md#c4047---develop-a-way-by-what-its-use-produces))? A smaller learner changes the design in use if it changes the connections that matter there. Distilling a training set can change what the training process needs while leaving the learner's design intact.

```text
ModularityVectorLite:
  describedHolonRef:
  architectureQuestion:
  intendedArchitectureUse:
  claimScopeRef?: U.ClaimScope
  qualificationWindowRef?:
  architectureClaimRef?:
  selectedStructureRefs:
  structureKindRefs:
  liveCharacteristics:
    - characteristicRef:
      characteristicScaleRef?:
      evidenceRefs?:
      comparisonBasisRef?:
      currentCue:
      repairDirection:
      claimUseClass:
      forbiddenOverread?:
  observedProblem:
  repairDirection:
  relatedClaimPatternLocatorsIfClaimed:
  nonAdmissibleOverread?:
  stopCondition:
```

A diagnosis can finish a request to locate a modularity problem. If the commission asks which change would reduce service or qualification work, compare the work required with and without the change for the same required service under comparable external conditions. Keep a fixed installed fleet when the commission fixes it. Where an alternative changes the fleet or the number of service calls, include the work that actually follows from each arrangement. An identified repair supplies a candidate for that comparison.

`relatedClaimPatternLocatorsIfClaimed` locates a governing pattern; it supplies neither the claim nor its grounds. Further use needs the subject, assertion and applicable rule. Rule identity is required only under section 4.3. Architecture scale-preference claims use `C.31.ASAP`.

##### C.31:4.1.1 - Which choices can remain independent?

**Which decisions should a module hide?** Start with a proposed change, an open choice or a decision you had to revisit. If you have none in mind, take a replacement, new use or failure the design must accommodate. Follow it back to a choice of part, connection or rule that could make a difference. Start with decisions that are hard to settle or likely to change. For each, find all the work that depends on its outcome, even at different stages. Try assigning the decision to one module. Find who relies on the function and follow their work to the point of use. Try varying what the module supplies there to see what those users could still accomplish under the expected operating conditions. State the proposed interface behaviour and the choices left to each designer. Hold that behaviour fixed and change the hidden decision. If others must revise their choices or recover that decision to do their work, find the dependence that escaped the interface. Compare revising the interface, supplying the function another way and making the choice together. If anyone has committed to the old behaviour, establish who could agree to a change.

**Who could propose a different boundary?** Trace a promising change across the responsibilities for design. Who can investigate its consequences on both sides and negotiate a different interface before it is fixed? If each group can vary only what lies behind its own side of today's interface, their separate searches cannot supply that change. A stable interface can protect independent improvements and still keep that proposal out of consideration. If you want to reopen the boundary, [find a way for the designers to explore it together](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives). Conversely, when designers coordinate across an apparently independent boundary, recover the decision they share. Would varying it on one side alone defeat the other's use? A contact can reveal a missing dependence or simply be a means of exploring alternatives. Try the test in [§5.1](75-c-31---modularity-and-reusable-structure-characteristics.md#c3151---is-the-alternative-qualified-for-field-service).

For an account of who made a choice, separate the organization and its relations from the allocation of work. Recover actual performers for the dated work through A.13 and A.15.1. State the role classification, assignment and F.6 references when relying on that particular assignment. A description of modules need not establish any of these claims.

**Cohesion and coupling.** For functional cohesion, name the capability a module supplies. Start with one use. Follow the work that provides the capability, from a request to a response or through the period of a continuing service. Check the other uses covered by the claim before assigning a part exclusively to one purpose. Trace each result back to its suppliers. Try leaving out each contribution in turn, allowing for substitutes. Where several parts could cover for one another, try losing their contributions together. If a part serves only a different purpose, try separating it. If several purposes share one changeable decision, try keeping that decision in one place. For coupling, identify whose change takes away which options from whom, through which dependence and under what conditions. A shared premise can force two teams to recheck their decisions even when both may retain their designs. For the same proposed changes compare the options lost, decisions to reopen and work to redo, including work transferred outside the boundary ([C.32.ACS §4.2](83-c-32-acs---architecture-characteristic-criteria-set.md#c32acs42---criteria-set-construction)). Keep the sets when their members matter. For counts, fix the units, changes and exposure. Density by relation type (§4.5) can locate an inquiry. Merging everything eliminates external edges even if every substitution now requires qualifying the whole.

**Which options would we lose by replacing a part?** Fix the starting arrangement and the conditions of use. For each version of the part, find the arrangements of the rest of the whole in which it can serve. Keep the other parts, their connections and their permitted responses together. Include what must hold during the changeover itself. Follow continuing duties, outstanding requests and those that could arrive before the replacement is ready. Check how the available parts can meet those demands together and in time. If the old version fits an arrangement and the new one does not, that arrangement shows exactly where the substitution would cost an option. To preserve every old option, the new version must fit at least all the old arrangements. A version can gain options too. To consider a later change back, start again from the new arrangement.

**Which details can we leave out of the description?** Suppose the recipient must tell exactly which arrangements fit, given only that description and the common conditions. Two versions can share a description for this purpose exactly when the same arrangements fit both. Any difference would require two answers from the same description. If they agree, giving the common set suffices. To find a simpler description, try a property the recipient can check. If two versions with that property disagree on a fit, the property alone fails. Otherwise show how to recover the common answer from the property and the common conditions, using what the recipient already knows. For a complete finite catalogue, for instance, retain one entry per property value with its set of fits. For one guaranteed arrangement, try to find one that fits every version still possible. If the recipient can use it throughout, that decision needs no further distinction. If the versions are models, a match today need not let you [recover the same model or the same options after further edits](103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie41---what-must-come-back). To [design for independent choice](79-c-32---architecture-candidate-synthesis.md#c324---solution), trace which changes the recipient needs to be able to make without consulting the other designers. Check separately which options anyone has undertaken to keep available.

**If every supported choice is to remain available**, can the designers freely combine their choices? Here we want to preserve **every acceptable complete design**, including every option that appears in one. Keep the common conditions fixed. Take a complete design known to work for each choice and try combining the chosen parts. One incompatible mix defeats independence. To find the finest disjoint grouping that preserves all choices, take a finite set of decisions with at least one acceptable whole design. You need a way to find an unsupported mix or establish that none exists and to decide whether a partial choice has any acceptable completion.

1. Begin with a separate group for each decision. A group's options are exactly the combinations within it that occur in acceptable whole designs.
2. Find a mix with no acceptable completion. Drop one group's choice whenever the rest still have no completion, allowing the dropped choice to vary freely. Stop when dropping any remaining choice permits a completion.
3. Join the remaining groups. Any split would let each side take its part of this conflict from an acceptable design. Independent selection would recreate the conflict. Repeat with the joined options until all mixes work. Each join was necessary and each reduces the number of groups.

**From a complete finite list.** With at least one acceptable design, count each distinct combination once. Equality with the product of the groups' option counts proves free combination. If the product exceeds that count, a mixture is missing. [Recover the calculation and find a missing mixture without listing all mixtures](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia441---what-if-we-know-all-the-acceptable-combinations).

A log of successful trials rarely gives that complete list. Use the conditions for acceptable changes to prove compatibility or exhibit a conflict. Keep uncertain combinations open. For one workable arrangement, a restricted menu or an [order of adoption](87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md#c32mwa431---what-can-practitioners-adopt-separately), the designers may need much less freedom. To [let teams adopt changes in either order](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia42---who-can-choose-the-order), which arrangements must you keep available? If only the old and new arrangements must remain available but other acceptable mixes are allowed, tying just two groups together can exclude a conflict. [Could you keep these two changes separate](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia43---must-these-two-changes-go-together)?

**What should the designers settle together before working separately?** Keep the teams and their assignments. What must remain available, and who may choose it when? If the customer chooses a result and the teams can choose how to deliver it, start with the question about results below. If at least one particular design must remain available, can the teams agree on a few settings first, then choose their parts independently without producing a combination that fails?

Suppose we have a complete finite list of working designs for the same conditions. Each specifies every decision at issue, including the interfaces. Each decision belongs to one team. The teams are to settle the same set of decisions each time. Pick from decisions they can settle together and communicate in time. The agreement communicates just the chosen settings. Take as agreements the distinct combinations of settings of those decisions found in the promised designs. Each promised design must be possible under some agreement. After agreement, each team may freely choose any version of its part that occurs in a promised design with those settings.

**When every working design is promised**, take two working designs. Copy one team's entire part from the first into the second, leaving the rest alone. If the result fails, list **all decisions on which the two designs differ**. The teams must settle at least one decision on this list in advance. Otherwise both designs would fit the same agreement and the teams could make that very combination. Repeat for each team and each ordered pair of working designs.

Why does meeting every list suffice even with many teams? Set the agreed values from any working design. Starting there, copy in one team's part at a time from designs that agree on those values. Each result works. Otherwise the design reached so far and the one supplying the next part would have produced a list we missed. Since the result is itself on offer and still has the agreed settings, we can repeat the argument. Every original design remains possible too. Its own settings let each team take its part from that design.

**When only some designs are promised**, first check that each works. The teams can limit their offers to their parts of these designs. A mixture may work without being promised, so the previous argument can lose its starting point for the next transfer. Give each team one promised design. Consider every such assignment, allowing repetition. Assemble each team's part from its chosen design. For each failed assembly, list the decisions that vary among these contributing designs. Again we must settle at least one on each list. Otherwise the teams could take those parts under one agreement. Conversely every failure under one agreement would give a list we missed. Use [C.31.IA §4.4](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia44---how-can-we-divide-the-decisions-without-losing-a-promised-arrangement) to consider changing the teams' assignments instead.

**What must wait?** If a customer must be free to select any one of several specified designs *after the same agreement*, leave out every decision on which those designs differ. Do this for each group of designs subject to such a promise. If several groups must stay available together, treat them as one group. Each group then fits one setting of all the remaining decisions. A list with no eligible decision left rules out this form of agreement. Otherwise pick one decision from a list still missed and repeat. Where the teams can settle only certain sets together, find an allowed set containing the decisions picked and respecting the promises. If none fits, go back and try the other choices, including earlier ones. Rule out an agreement only when every way to meet the lists is excluded. Compare what each agreement commits the teams to do. A common setting keeps the designs compatible with the agreement. To honour the customer's choice, can the teams still learn it and supply the required parts in time from the same preparation ([C.32 §4](79-c-32---architecture-candidate-synthesis.md#c324---solution))?

**Can we avoid listing all the failures?** For a proposed set of decisions, group the promised designs by their agreed settings. Within each group count the distinct options each team can offer. In the full table of working designs count the distinct designs made up entirely of these options, including any that were never promised. Compare this count with the product of the teams' option counts. The product counts every possible mixture once because the assignments are disjoint and cover the design. Stop multiplying as soon as the product exceeds the count. Equality in every group means that all mixtures work. A smaller count of working designs lets us [construct a missing mixture](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia441---what-if-we-know-all-the-acceptable-combinations). Take one promised design supplying each of its parts within this group. These designs give a list the proposed agreement missed. Use it to decide what else to settle.

If the teams can settle any subset of the eligible decisions, test the full set first. A failure now excludes every subset. Removing decisions would still allow the offending mixture. After success, try dropping decisions, retaining each reduction that works. When no single decision can be dropped, no proper subset of the remaining decisions will work, for the same reason. A different agreement may still need fewer decisions.

**What if the customer chooses a result and we can choose how to deliver it?** Start from the allowed preparations and the designs each would still let the teams deliver. For each promised result find the preparations under which at least one such design delivers it. Can the teams agree on one preparation common to every result? For a single later request this suffices if the teams learn the request in time and can then choose and deliver a suitable design together. This can retain the choice of results even where no one agreement retains every design. For independent responses, earlier preparations or different information, [verify the plans for the actual handovers](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives).

**Can each author change a different step?** Must we [finish the work](105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943417---what-will-i-still-be-free-to-invent) under any mix? At a handover, list what is still due and which steps the incoming performer can take. Follow each step to what would still be due and possible afterwards. Separate situations that would otherwise give the same entry different continuations. For the following argument assume a complete finite account of the situations in which work remains. Allow any of them as a start, a fresh choice of step at each visit and every listed outcome of that step. Each situation must say enough about the past that every listed continuation is still possible whenever we get there. Require a next move wherever work remains, a response to every demand and at least one outcome per move. Trace what the next performer or recipient relies on after each step and what the applicable procedure prescribes. For every outcome, including delays and failures, check that each step delivers what is due then and preserves any applicable limits. It must either complete the job or reach another listed situation that accounts for all the work still due. Draw an arrow to each such next situation.

**Will whoever takes over know which steps are still open?** For each decision, compare the situations the performer cannot distinguish then. Only steps allowed in all of them can be offered for free choice. If one step will do, look for a common one. To preserve every choice where it is allowed, make differences in the permitted steps apparent before the decision. Check the resulting procedure for completion and time, including the work of finding out.

* Can we order the situations so every arrow goes forward? A return would require a situation to precede itself and would let us repeat the same steps indefinitely. To look for a return, repeatedly set aside every situation with no arrow to a situation still on the list. If some remain and none can be set aside, follow arrows among those left. A situation must recur because the list is finite. If the list empties, put the last group removed first, then the preceding one and so on. This orders the situations by decreasing length of the longest path left. Without a return a path visits each situation at most once. Each arrow goes forward and every sequence must finish. For a local change check the revised choices against the order, what the step must deliver and the limits it must respect. Establish that it leaves the other steps and their grounds intact. A step against the order may still work. Look for a way back after removing superseded steps. If you accept the change, restore a valid order before relying on the order again.
* **What must I know about the unchanged part?** At the situations where the parts meet, find which can lead to which through the unchanged part without completion. Combine these connections with the proposed arrows. Expand each connection to recover an actual path. Conversely, every return through both parts still shows up when we shorten its unchanged stretches this way. Check internal cycles too. Changes harmless alone can close a cycle together.
* If we can add any single arrow between shared situations, we need access to each such answer. Suppose two accounts with no cycles disagree on whether A can reach B. Try adding a step from B to A without completion. Only one now permits a return. We can keep a smaller graph that implies the answers or recover them on demand.

**Which changes can we make independently under a deadline?** Take finitely many moves and outcomes with known additive times. Once returns without completion are ruled out, work backwards. For each outcome take the step time plus the allowance at the next situation, using zero after a finish. At each situation allow the largest such sum across all allowed moves and outcomes. This is the longest possible time to finish, since a longest continuation is possible after the step leading to it. Compare with the deadline at each required start. Keep those allowances. Authors can now change steps independently if every new sum fits the allowance where the step starts and the progress order and other assumptions hold. This proves the bound again. If one sum exceeds its allowance, update affected bounds before reusing them. Spare time elsewhere may suffice.

**How much freedom can we offer?** Group the situations the performer cannot distinguish when choosing. Test each offer throughout the group, including the steps you must keep open. Alongside those steps try one common permitted response for each demand the performer can distinguish. For demands the performer cannot tell apart, try one response that meets what is due now in every such case. Include a common next move wherever work remains, even before a demand arrives. Try building the order just described and calculating the longest times. If this fails, vary the responses together. For a finite menu you can test all such selections. Every successful offer must contain one of them. Try adding steps to a successful selection, checking how each affects that order and the longest times. Use a common order and time allowances that respect the deadlines. Offer a step throughout a group if it delivers what is due at that step, respects the applicable limits, advances in this order whenever work remains and fits the allowance for every outcome in every situation in the group. Check that each demand still has a response. A fresh choice among the retained steps at each visit then works. To seek more freedom, vary the order and allowances together. Every family that works under fresh choice has such a common order and allowances: apply the two constructions above to the union of its steps. Thus a conflict with one allocation of time can call for a new allocation. A cycle in the required steps rules out every allocation.

**What can stay fixed?** If someone fixes a whole method in advance, keep that choice in the situation and restrict the starts accordingly. Some cycles may then be impossible. Update affected connections before reuse. Compare maintaining the order or the connections with checking afresh. [When a change of shift matters](75-c-31---modularity-and-reusable-structure-characteristics.md#c3152---can-the-next-shift-choose-its-own-inspection-procedure).

#### C.31:4.1a - Which properties decide whether a replacement will serve?

**How far does the diagnosis take us?** For each proposed substitution, take the fit and behaviour needed in service (§4.1). Compare the operating range and interactions for that use with those covered by the evidence. Establish which aspects of fit and behaviour the evidence confirms or rules out within that overlap. Where it gives no verdict the replacement may still work. Identify the missing evidence. If prior qualification is mandatory, withhold approval until the applicable criteria are met.

Ask which substitutions would change the repair. Look for the condition that rules one out and the work it would take to remove that obstacle. Retain a characteristic if losing it could conceal a different choice or a need for another check. Where two proposals have the same value for every retained characteristic and call for different repairs, recover the distinguishing condition or limit the use of the account to what the two share. [§5.1](75-c-31---modularity-and-reusable-structure-characteristics.md#c3151---is-the-alternative-qualified-for-field-service) gives a filled account.

#### C.31:4.2 - Characteristic classes

Identify the classes that apply to the characteristic use. They distinguish requirements and can overlap: a measured temporal relationship used causally needs its measurement, time-window and causal grounds.

| Class | Use | Boundary |
| --- | --- | --- |
| `DirectCharacteristic` | A C.16-governed characteristic can be named with subject, scale, unit or unitless interpretation, declared measurement basis, comparability basis, and repair action. | It is not automatically a score or decision selector. |
| `CompositeCharacteristicDescription` | The head is a bundle or description with sub-slots, such as function-module alignment or flow-boundary alignment. | Do not treat the bundle as one raw measure. |
| `LensBackedCharacteristic` | The head depends on a model description or mathematical lens, such as a compression, RG, or coarsening lens. | Use C.29 when mathematical representation choice, transfer or reliance remains unresolved; use an adequate domain treatment directly. |
| `TemporalOrScaleCharacteristic` | The head depends on time window, repeated instance, scale variable, aggregation scope, or source-return condition. | Apply `C.31.ASAP` for architecture scale preference, `C.27` for temporal adequacy, and `C.18.1` or `C.19.1` when scale-law or general BLP preference claims are being made. |
| `CausalUseSensitiveCharacteristic` | The interpretation is used to claim effect or intervention success. | Apply C.28 before relying on the claim causally. |
| `ReportOnlyProxy` | The interpretation is only a local diagnostic or communication aid. | Preserve its stated scope and relevant limits; use the applicable subject rule before stronger reliance. |

In C.31, `declared basis` and `comparability basis` name C.16-compatible measurement or comparison fields. They are not generic reason words and are not substitutes for evidence, assurance, cause, source, decision, or architecture-description relations.

#### C.31:4.3 - Measurement-head mapping

Take the name of the quantity (the measurement head) back to the observation or calculation that supplies it. Trace a count to one item and the rule for including it. For a share, recover the population as well. Check whether the same item can occur on several lists and which occurrences to count. For a score, see §4.8. If the meaning or permitted operations still need clarification for the comparison or decision, use C.16 to establish the following correspondence. Reuse an adequate existing account. The form is optional.

```text
MeasurementHeadMapping:
  sourceHead:
  knownMeasureFamilyOrPractice:
  fpfCharacteristicKind:
  scaleType:
  unitPolicy:
  declaredBasisNeeded:
  requiredEvidence:
  evidenceRelationRefs?:
  evidenceProvenanceRelationRefs?:
  sourceRelationRefs?:
  evidenceClaimAbsentBecause?:
  commonFalseUse?:
  nonAdmissibleUse?:
  repairAction:
  relationFunctionClaimRef?:     # only when this use depends on rule identity
  authoritySourceRef?:           # only when a non-pattern source carries relevant authority
```

Use an ordinary PatternID to locate the rule.

Under E.10 L-EPI-PUB, relationFunctionClaimRef identifies the defining or constraining ClaimGraph only when interpretation, comparison, migration, publication or reuse depends on that rule identity. It is not a demand to establish a separate relation-function individual.

When an external standard, policy or other non-pattern source carries the relevant authority, use authoritySourceRef for that source instead.

A count or share under a single agreed specification needs no extra rule-identity claim merely to report it. Identify what is counted and how the specification is applied. For a share of a fixed nonempty population, bound the qualifying count over the classifications still possible and use the same denominator throughout. For the measurement basis see [§5.1](75-c-31---modularity-and-reusable-structure-characteristics.md#c3151---is-the-alternative-qualified-for-field-service).

Where two editions classify the same observation differently, recover their rules under §4.3, using `authoritySourceRef` for an external standard. Reclassify under a common rule or bound the effect of the difference on the comparison. Claim only the order that holds throughout the bounds. The comparison still needs the observations and their measurement basis.

This mapping prepares a C.16-compatible measurement or a report-only interpretation; it does not supply observations or a measurement procedure. Recover the evidence or source relations that the claim relies on. Use `evidenceClaimAbsentBecause` only when the receiving use needs an explanation of that absence; a local cue needs no invented evidence claim. Sharing a bounded account preserves its existing qualification.

#### C.31:4.4 - C.31 characteristic card

Use the full card when retaining or comparing the characteristic requires these distinctions. An existing adequate account can carry them:

```text
ModularityCharacteristicCard:
  characteristicRef:
  subjectRef or relationSubjectTuple:
  characteristicClass:
  scaleRef:
  unitInterpretation:
  declaredBasisRef:
  comparabilityBasisRef:
  requiredEvidence:
  evidenceRelationRefs?:
  evidenceProvenanceRelationRefs?:
  sourceRelationRefs?:
  evidenceClaimAbsentBecause?:
  proxyRisk:
  auditQuestion:
  nonAdmissibleUse?:
  repairAction:
  relatedClaimPatternLocators:
  relationFunctionClaimRef?:     # same rule-identity condition as MeasurementHeadMapping
  authoritySourceRef?:           # relevant non-pattern authority, when used
```

A measurement or comparison states the characteristic, bearer, scale, unit interpretation, measurement or comparison basis, and evidence on which it relies under C.16. Retain relevant limits and any warranted repair. When source material is used as evidence, identify that source relation. A checklist, dashboard label or inherited score supplies no missing basis. The optional card organizes this content; it does not make a qualitative diagnostic cue a measurement.

#### C.31:4.5 - Seed characteristic heads and repair actions

Ask which repair the intended use could require. Read a defect signal as a reason to investigate. Establish the obstacle, check whether changing the structure can remove it and compare that change with retaining the structure (§4.1).

For a proposed division, put the same parts on the two axes of a dependency matrix. For each pair try changing a design decision in one part. Follow its effects (§4.1.1). Record **which** decision depends on which other one, through what relation, how you know and which row and column stand for each side. Distinguish a dependence you ruled out from one you have yet to investigate. Group the parts on both axes in the same order. Examine the entries outside the diagonal groups. A dense cluster suggests a boundary to try. A single entry outside it may force every replacement to wait. Compare alternative groupings on the same changes (§4.1.1). If a shared component connects many otherwise separate parts, check that the chosen index distinguishes that structure from direct mutual dependence. Keep constraints involving several parts together even when no pair rules out a choice.

For an open interface, who can obtain the specification and have the right and means to implement and test against it? Which alternatives actually qualify, in which operating conditions? For a product line, name the decisions left to each variant, how each is made and what restricts their combinations. Try generating the required variants from the common design. A missing variation, conflicting ways to set it and a one-off departure call for different repairs. Compare the cost of maintaining the variation with the cost of handling the exception. [Check an alternative for field service](75-c-31---modularity-and-reusable-structure-characteristics.md#c3151---is-the-alternative-qualified-for-field-service).

**Would a finer division finish the same job sooner?** Identify the work that must still run in sequence outside the parallel phase. Let it take *s* time and let one worker take *w* for the rest. If that work stays fixed and no worker exceeds the original rate, *n* workers need at least *w/n* for the parallel phase. The total therefore takes at least *s + w/n*. To predict that very time, show that the workers can divide the work evenly, each sustain the original rate throughout their share and finish without further delay. For two realized divisions of the same work, find how far each elapsed time exceeds its own ideal bound. Subtract the **increase** in that excess from the ideal saving. Trace it to rates, uneven loads, communication, waiting or extra work. Count only the change in elapsed time caused by these delays, allowing for overlap. If even the lower bound exceeds the deadline, try more workers where the deadline exceeds *s*. While *w* is positive, no finite number can meet a deadline at or below *s* under these conditions. Change the sequential work, the rate, the job or the deadline. A partition that pulls work out of the sequential part changes the bound. For a stream of orders, compare arriving work with the capacity and timing of each shared service before promising shorter waits. [OPS.8 §4](../../dpfs/management-dpf-suite/ops/36-ops-8---coordinate-queues-and-buffers.md#ops84---solution) develops the queueing question. [§5.1](75-c-31---modularity-and-reusable-structure-characteristics.md#c3151---is-the-alternative-qualified-for-field-service) tests a deadline for one job.

The following heads cover common questions.

| Characteristic head | Intended characteristic interpretation | Typical scale or value form | Declared measurement or comparison basis | Defect signal | Repair direction | Escalation trigger |
| --- | --- | --- | --- | --- | --- | --- |
| `InternalCohesionDensity` | Density of typed relations inside a proposed module. | ratio or graph-derived value | typed dependency graph or DSM | proposed module has insufficient typed internal dependency basis | split the proposed module, move relations, or reclassify as component relation | comparison, clustering, or publication use |
| `ExternalCouplingDensity` | Cross-boundary dependencies per module or interface. | ratio or distribution | typed dependency graph, interface graph, integration defects | hidden external dependencies dominate module boundary | expose dependency, revise interface spec, split context, or accept bounded exception | integration risk, assurance, or release claim |
| `InterfaceAlphabetSize` | Count or entropy-like variety of interface types. | count or entropy-like value | interface registry | too many interface variants erase modular benefit | reduce variants, introduce interface grammar, split context, or document exception | platform grammar, candidate selection, or publication use |
| `InterfaceStandardizationShare` | Share of interfaces conforming to declared specifications. | ratio or percentage | conformance tests and specifications | standardization is low where reuse needs it | define or narrow standards, add conformance tests, or stop at local exception | cross-case comparison, certification, or procurement decision claim |
| `InterfacePublicness` | Openness, publication, and vendor-neutrality value. | ordinal or category | standards, API specs, licensing, access terms | open label lacks substitutability relation, substitution policy, conformance expectation, or interface specification | recover interface spec, substitution policy, and conformance expectation | open-architecture claim, procurement decision claim, or publication claim |
| `SubstitutabilityWidth` | Number or diversity of compatible alternatives for a slot or interface. | count or diversity value | approved implementations, vendors, tests | a required alternative is unavailable | repair interface spec, loosen unnecessary coupling, or mark single-source exception | competition, platform, or decision claim |
| `ModuleTypeReuseRate` | Instances per module type or template. | ratio or count | product-line records, bills of material, template records | reuse is claimed only by repeated naming | define module type, allowed variation, and measurement basis | cross-case reuse or product-line publication |
| `TemplateCompressionGain` | Description saving from template plus parameters compared with instance-by-instance descriptions. | ratio or bits under declared method | corpus or model-description method | compression erases safety, law-domain, or source distinctions | recover needed source distinctions or split the template; use C.29 for an unresolved representation choice, transfer or reliance question | lens-characteristic or effect claim, publication, or decision use |
| `FunctionModuleAlignmentCharacteristic` | Functional elements and module relations align without unmanaged many-to-many exceptions. | vector, ordinal, or bundle description | functional view and module relation records | allocation hides many-to-many exceptions | split function from module claim, revise allocation, or add correspondence | candidate decomposition or quality-composition claim |
| `FlowModuleBoundaryAlignmentCharacteristic` | Flow topology crosses declared interfaces rather than hidden channels. | vector, ordinal, or bundle description | transformation-flow structure refs and interface refs | flows bypass declared module boundaries | expose crossing, revise interface, or apply C.30.TFS-REL for the bounded architecture use of the selected transformation-flow structure | publication or assurance claim about that architecture use |
| `ControlStructureSeparationCharacteristic` | Control responsibilities, rates, and boundaries are explicit enough for the architecture move. | ordinal or vector | LCA or control description and temporal adequacy basis | control relation is hidden inside module label | apply C.30.LCA, C.27, A.3.3, or B.3 when a control, temporal, dynamics, or assurance claim kind is being made | stability, assurance, or gate use |
| `HiddenCouplingDiscoveryRate` | Hidden dependencies discovered after integration or change. | rate | defect and change records | dependencies appear late | expose side channel, revise interface spec, add sentinel, or reopen boundary | integration risk, repeated release, or assurance claim |
| `CrossBoundaryChangeReach` | How many modules, views, or work items a local change touches. | distribution | change-impact records | local change travels farther than claimed | split relation, add interface grammar, revise allocation, or source return | release, decision, or comparison claim |
| `WorkRepeatabilityShare` | Delivery, operation, or test work under repeatable method descriptions. | ratio | work records and method descriptions | work repeats as bespoke effort | describe the repeatable Method in a `MethodDescription` under A.3.2 or accept exception | work planning, evidence reuse, or scale use |
| `EvidenceReuseShare` | Previously obtained evidence used again for a specified claim on another instance or in another use of the same instance. | ratio | evidence records and qualification conditions | a result is credited outside its qualified use, or a covered result is needlessly obtained again | reuse the earlier result when it covers the claim. When an instance needs its own observation, reuse the procedure and obtain that observation. | certification, safety-case, or assurance claim |
| `RegulatoryBespokeResidue` | One-off regulatory or acceptance content not covered by reusable structures. | ratio or ordinal | safety, approval, or regulatory records | each instance needs new regulatory argument | isolate residue, add reusable evidence package, or keep bounded exception | safety case, approval, or publication claim |
| `LearningTransferCoefficient` | Improvement carried from one instance or run to later ones under a declared learning or reuse arrangement. | slope or elasticity for a declared measure and comparison | comparable performances, what was reused and the help available | shorter time may reflect a prepared template, a tool change or easier work | for a capability claim, establish what the specified performer can now do and which choices and assistance account for it. Use C.27 for temporal adequacy and C.28 for a causal claim. | development, benchmark or scale-preference use |
| `BespokeResidueShare` | Share of structure not covered by reusable templates or rules. | report-only share unless C.16 measurement basis is declared | RSA description and exception register | residue is hidden under reuse score | use C.31.RSA and source-return condition | accounting, comparison, or decision claim |
| `RGFlowStability` | Stability of characteristic vector across declared coarse-graining scopes. | vector or ordinal | declared multi-scope architecture graphs | coarse-graining hides lower-scope hazards | use C.29 for unresolved representation choice, transfer or reliance, and C.31.ASAP for an architecture scale-preference claim | RG, scale, or lens transfer use |
| `ExceptionCurveSlope` | Change in one-off exceptions over a scale variable. | slope | exception records against scale variable | increasing exceptions may offset savings or preserve necessary variation | compare handling costs and benefits with the available shared solution. Use C.31.ASAP for a scale preference | scale preference, publication, or decision claim |

#### C.31:4.6 - Claim-scoped residual heads

C.31 uses residual heads only as qualitative repair cues. These heads do not create one complexity characteristic.

| Head | Meaning | Related claim pattern locator and assertion requirement | Risk | Repair direction |
| --- | --- | --- | --- | --- |
| ComplexityGrowthPressure | Pressure to add, split, mediate, or stabilize a declared aggregation scope, interface grammar, control relation, evidence scope, work-method scope, abstraction scope, or source-return condition. | C.30.ILC, C.31.ASAP when an architecture scale-preference claim is being made, G.5, C.11 | treating more apparatus as progress | name the pressure and the repair direction; use set-return or decision patterns when the corresponding claim is being made |
| `FrustrationResidual` | Persistent cross-scope residual after attempted local repair or a stated reason for its insufficiency. | `C.30.ILC`, C.29-local cross-scope lens claim | turning a lens-backed interpretation into proof | use C.30.ILC to distinguish a failed local repair from a limit on all eligible repairs. Use C.29 for an unresolved mathematical step |
| `ConflictResidualSlope` | Residual grows or shrinks over declared scale variable, scale window, or coarse-graining scale. | `C.31.ASAP`, `C.29`, `C.27`, `C.18.1`, `C.19.1` | treating two points as universal law | declare window, lens-use boundary, and measurement basis or stop at report-only |
| `DeclaredScopeAdditionCost` | Added work, evidence, change-policy, latency, observability, accountability, or interface cost from a new declared aggregation or control scope. | `C.16`, `C.31`, `C.30.LCA` | ignoring the cost of added structure | identify cost bearer and apply the measurement pattern if used for comparison |
| `BespokeResidueGrowth` | One-off exceptions grow with deployment spread, regulation, or project repetition. | `C.31.RSA`, `C.31.ASAP` when an architecture scale-preference claim is being made | assuming all bespoke work is bad | split useful exception from repairable residue |
| `InterfaceAlphabetGrowth` | As variants multiply, track the extra work of supporting them alongside any gains in reuse, substitution or integration. Where you can compare the changes, check whether the added work grows faster than the benefit. | `A.6.M`, `C.31` | premature standardization | check what each variation enables and whether shared rules cover it at lower cost |
| `SourceReturnCost` | Frequency or cost of returning from a compressed, indexed, coarse, extracted, or accounting view to source-side structure records. | `C.29`, source-return discipline, `A.10` | over-compression | retain the needed distinction or enable a timely return. Compare retrieval and maintenance costs |
| `ControlNestingDepthRisk` | Nested control relations create latency, accountability, observability, stability, or assurance cost. | `C.30.LCA`, `C.27`, `B.3`, `A.3.3` | LCA-as-proof | apply control, temporal, assurance, or dynamics subject patterns when the corresponding claim is being made |

#### C.31:4.7 - Proxy-risk discipline

**Can the loss itself silence the warning?** Who can improve the reported number and what would they have to do to improve the result instead? Compare incentives to change the work, select easier cases or stop reporting difficult ones. Try improving the score while leaving the work unchanged. Follow one case from the original demand to what was done and what was counted. Where can a case enter, leave or change category? For a decision that relies on the indicator, identify which divergence would matter and how to detect it. The card can retain these as `proxyRisk` and `auditQuestion`. An observed divergence blocks the unsupported value inference; the measured proxy can remain a valid report within its scope. If the same omission can remove the evidence of failure, compare with the source or an independent observation covering that omission. Treat the following questions as leads until the connection is established.

| Head | Proxy risk | Audit question |
| --- | --- | --- |
| `ExternalCouplingDensity` | Teams hide dependencies instead of reducing them. | Did integration failures or source-return events fall? |
| `InterfaceStandardizationShare` | Premature standardization blocks useful variation. | Did exception slope or workarounds rise? |
| `InterfacePublicness` | Open label without substitutability. | Are alternative implementations viable under declared conditions? |
| `TemplateCompressionGain` | Compression erases safety, law-domain, or source distinctions. | Which source distinctions change a decision? Group cases that give the same template entry to a user with the same prior information. If some alone require a return to source, that entry cannot identify them exactly. Could checking the whole group still work in time (§4.1.1)? |
| `EvidenceReuseShare` | Reused evidence becomes stale or mis-scoped. | Does evidence remain valid in the new context? |
| `RGFlowStability` | Coarse-graining hides lower-scope hazards. | Can the coarse description detect the need to check a local hazard? Check against the underlying structure. |

#### C.31:4.8 - Rejected shortcut

The expression `ModularityScore = average(all measures)` is not admissible as a C.31 result. A local score is admissible only when the scoring method, codomain, polarity, characteristic basis, comparability basis, and use boundary are disclosed through the governing scoring or comparator pattern. Without those grounds, attribute the reported score to its source. To assess modularity return to the relevant characteristics in `ModularityVectorLite`.

#### C.31:4.9 - Lowering and currentness conditions

Lower or reopen a `ModularityVectorLite`, `ModularityCharacteristicCard`, or report-only proxy when any of these conditions changes the characteristic use:

- proxy audit worsens, such as more integration failures, workarounds, source-return events, stale evidence reuse, or bounded exceptions;
- measurement basis, comparability basis, scoring method, codomain, polarity, unit policy, or declared characteristic basis changes;
- evidence relation, evidence-provenance relation, source relation, evidence-claim-absent reason, or source-return condition changes;
- described holon, architecture question or intended use, ClaimScope or qualification window, architecture claim, structure kind, characteristic head, or repair direction changes;
- a report-only proxy is used to support a stronger comparison, assurance, causal, selection or scale-preference claim; publishing its qualified local meaning does not create that stronger use;
- `C.31.RSA`, `C.31.ASAP`, `C.16`, `C.25`, `C.29`, `C.30.STRAT`, `A.6.M`, `C.30`, `C.30.ASV`, `A.10`, `B.3`, `A.20`, `A.21`, `G.5`, or `C.11` changes the boundary for the neighboring claim being made.

Admissible repair results are:

- keep the result report-only;
- split or rename the characteristic head;
- update basis or evidence fields;
- revise the repair direction;
- change `relatedClaimPatternLocatorsIfClaimed`;
- lower a score to a local proxy; or
- stop the unsupported use and establish the required subject claim under its applicable rule.

### C.31:5 - Archetypal Grounding

Modularity has distinct action-guiding characteristics. Use them to identify the next repair.

A product architecture can have high interface standardization and still poor substitutability. A software-system architecture can reduce external coupling while increasing hidden data custody. A safety-case architecture can reuse evidence while increasing regulatory bespoke residue. Each case needs a different characteristic and a different repair.

Suppose the second field replacement took half as long. That can settle a question about the two recorded durations. The second crew may have found the correct wiring adapter in a prepared kit. For a claim that a technician has learned to select an adapter, establish what they could do previously and how they selected a suitable adapter on a different qualifying job with the help allowed there. A tool can display the candidates while leaving the consequential choice to the technician. A service that can depend on prepared kits may itself have gained a repeatable way to complete replacements even while the technician’s independent selection remains unestablished.

A DSM or dependency graph can substantiate a modularity interpretation, but the graph does not by itself say which dependency kind matters, what scale applies, whether the interpretation is comparable, or what action follows.

For the architecture question at hand, identify the module interfaces or other structures of the holon to be characterised. The holon may be a system (including an organisation), an episteme, a work occurrence, a discipline or another admitted kind. Try the test for a hidden decision (§4.1.1) on a safety argument. Vary the justification for a claim while preserving its stated conclusion. Does a later inference rely on an assumption about independence buried in the old justification? If so, expose that assumption or revisit the inference.

Publication-family material uses the episteme and publication patterns. A MethodDescription is an episteme; a Method uses A.3.1, and any relation asserted for it uses the pattern that defines that relation.

C.31 heads, cards, vectors, and report-only proxies are characteristic records, declared-measurement-basis records, comparability-basis records, or report-only records about those structures.

#### C.31:5.1 - Is the alternative qualified for field service?

A pump maker is considering an interface change. Which observations justify a substitution now, and which only suggest what to change? Apply [§4.1a](75-c-31---modularity-and-reusable-structure-characteristics.md#c3141a---which-properties-decide-whether-a-replacement-will-serve).

```text
ModularityVectorLite:
  describedHolonRef: ProductPlatform@FieldPumpFamily
  architectureQuestion: which structural repair would reduce field-replacement and certification burden?
  intendedArchitectureUse: choose the next modularity repair for field service and procurement
  claimScopeRef?: field-service and procurement architecture claims
  qualificationWindowRef?: 2026Q2
  architectureClaimRef?: ArchitectureClaim@PumpControllerPlatform
  selectedStructureRefs: PumpControllerModuleInterfaceStructure, PumpControllerEvidencePackageStructure
  structureKindRefs: ModuleInterfaceStructure, EvidencePackageStructure
  liveCharacteristics:
    - characteristicRef: InterfaceStandardizationShare
      currentCue: three field variants need different wiring adapters behind ports with the same API name.
      repairDirection: identify the electrical differences the adapters accommodate and which variants must remain in service before changing the shared interface.
      claimUseClass: local repair cue
      forbiddenOverread: the public API label is not substitutability or procurement suitability.
    - characteristicRef: SubstitutabilityWidth
      currentCue: both candidate boards fit the connector and passed a bench signal test. A is qualified for the required signal, rate and wiring throughout this enclosure's operating temperature range. B's rating excludes the required maximum.
      repairDirection: if qualification across this range is required, only A qualifies. Establish the range for another enclosure before transferring that judgement.
      claimUseClass: eligibility of the two boards for this signal and wiring throughout the specified operating range
      forbiddenOverread: the alternate-board count is not a selection result.
    - characteristicRef: EvidenceReuseShare
      currentCue: the electrical result covers A in this wiring and operating range. A different enclosure can expose the board to a higher temperature.
      repairDirection: use the electrical result within its qualification. Compare the field enclosure against the qualified thermal conditions before commissioning any further test.
      claimUseClass: local repair cue with possible evidence-package use
      forbiddenOverread: reused evidence is not assurance sufficiency.
  observedProblem: the team says the platform is modular because interfaces are public and evidence is reusable, but field replacement and certification still create variant-specific work.
  relatedClaimPatternLocatorsIfClaimed: A.6.M for the module-interface relation; C.31.RSA if report-only share becomes reusable-structure accounting; A.10 or B.3 only if an evidence-use or assurance-use assertion is being made.
  stopCondition: A meets the stated full-range qualification. The choice for the platform still requires a comparison of work and costs.
```

Excluding an unqualified board leaves its actual performance outside the rating open. Would changing the interface save field service costs? Compare the adapter, migration, service and qualification work on **both** sides for the same required service (§4.1). Greater standardization can increase service costs.

Suppose the maker also reports the fraction of field interfaces that conform. In [§4.3](75-c-31---modularity-and-reusable-structure-characteristics.md#c3143---measurement-head-mapping) count each installed interface once, take all installed interfaces in the tested fleet at the inspection date as the population and divide the number passing the specified conformance tests by the size of that nonempty population. This gives the conformance share if the tests classify every interface correctly. With some untested and all tested cases classified correctly, count confirmed passes for a lower bound and add the untested interfaces for an upper bound. Divide both counts by the same total. State the specification, how the tests establish conformance and the limits of that evidence. If another edition counts a partial pass as conformance, go back to the results and apply the same rule to both fleets before comparing the shares. Neither share tells the buyer whether board B qualifies for the hottest enclosure.

**Who would consider changing the plug?** Suppose the wiring group chooses the pin assignments and sends them straight to production. The board designers may propose only boards that work with that wiring. They can make different boards interchangeable by hiding the internal layout behind a common pin assignment and signal specification. A different assignment that would eliminate an adapter lies outside their brief. The wiring group may already be free to propose it. Could they discover the saving on the board side? For the next design, suppose the chief engineer extends the brief so either group may propose a different pin assignment. Before fixing the wiring, let the two groups compare proposals against the field variants still in use. It might cost more to rewire the installed pumps than to keep the adapter.

The field crew finds that electricians call the board designer before connecting a replacement. What do they ask? If they must discover which unmarked pin carries the return signal, two boards can pass the same documented tests yet require different wiring. Restore that distinction to the specification or make the wiring independent of it. If the call merely books an inspection, investigate the wait separately. [§4.1.1](75-c-31---modularity-and-reusable-structure-characteristics.md#c31411---which-choices-can-remain-independent) distinguishes finding a design from changing a board within it.

**Can a second crew halve a replacement time?** The field job requires twelve minutes for isolation and restart outside the replacement tasks. Those tasks take eighteen minutes for one technician. Two equally fast technicians working on separate modules would still need at least nine minutes between isolation and restart. Even with a perfect split and no extra checks, the job would take at least twenty-one minutes. To promise fifteen, the team needs a change beyond that split. The adapter kit might reduce the work itself. Establish the revised work and rates before using [§4.5](75-c-31---modularity-and-reusable-structure-characteristics.md#c3145---seed-characteristic-heads-and-repair-actions).

#### C.31:5.2 - Can the next shift choose its own inspection procedure?

A repair shop accepts a job after a wiring inspection and a signal test. When only one check remains, the next shift may perform it and finish in four minutes. It may instead redo the previous check in two minutes. If it does, the shop requires the other check to be the last, so the crew can still finish in six minutes. The foreman proposes to let each shift make that choice anew, including after a handover.

Apply [§4.1.1](75-c-31---modularity-and-reusable-structure-characteristics.md#c31411---which-choices-can-remain-independent). Under that proposal repeating the previous check leaves the **same** check due and allows another repeat. The shifts can keep doing this indefinitely. A promise to finish within six minutes depended on a commitment about the next step. Work orders that distinguish “repeat still available” from “finish now” can enforce that commitment: on a repeat the first changes to the second, whoever takes over. Allow six minutes in the first situation and four in the second. These times assume no further delay. If a repeat requires handing the job over, add that time before making the promise. To leave both choices open under a shorter deadline, the shop has to shorten the repeat or the remaining work, or start earlier when the due time is fixed by the clock. If the inheriting shift cannot tell which order it has, finishing directly serves both but leaves no such freedom.

### C.31:6 - Bias-Annotation

| Bias risk | C.31 repair |
| --- | --- |
| Scalar bias | Refuse one modularity score unless scoring method and comparability basis are declared. |
| Measure-first bias | Identify the characteristic question and warranted repair; use measurement when its result can answer that question. |
| Interface-publication bias | Treat public interfaces as only one possible basis for substantiating substitutability. |
| Proxy bias | Identify and check the divergence that matters when a decision relies on a proxy. |
| Complexity umbrella bias | Keep residual heads claim-scoped and apply scale, RG, or lens subject patterns when those uses are being made. |
| Source-label bias | Preserve an already clear source meaning. Use `C.30.STRAT` when a label still hides the characteristic subject, structure, scale or admissible use. |

### C.31:7 - Conformance Checklist

| ID | Check |
| --- | --- |
| `CC-C31-1` | The first diagnostic pass identifies the problem, the characteristics that could explain it and what the evidence establishes. When a repair is called for, identify what change is warranted or what remains to be established. An adequate ordinary account can finish; extend it when another distinction changes the receiving use. |
| `CC-C31-2` | Each characteristic head under evaluation is classified as `DirectCharacteristic`, `CompositeCharacteristicDescription`, `LensBackedCharacteristic`, `TemporalOrScaleCharacteristic`, `CausalUseSensitiveCharacteristic`, or `ReportOnlyProxy`. |
| `CC-C31-3` | A measurement or comparison has the C.16 meaning, operations and supporting basis required by its use. Recover an unresolved measurement head through section 4.3; an adequate existing account needs no new form. Rule-identity dependence requires relationFunctionClaimRef; an ordinary locator does not. Non-pattern authority uses authoritySourceRef under E.10. |
| `CC-C31-4` | Each selected characteristic contributes to the architecture answer or a warranted repair. Any further claim retains its subject and governing rule. |
| `CC-C31-5` | Report-only proxies retain their scope and the limits on what a reader can infer or do. Stronger reliance requires its own grounds; publishing the bounded report does not enlarge them. |
| `CC-C31-6` | A decision that relies on a proxy addresses the relevant divergence risk and how it is checked. |
| `CC-C31-7` | Complexity, residual and growth heads retain their scope and grounds. Use the relevant subject pattern for a further claim; C.29 is needed when mathematical representation choice, transfer or reliance remains unresolved. |
| `CC-C31-8` | No C.31 text treats modularity as a single quality proof, assurance proof, gate result, causal proof, or architecture decision. |
| `CC-C31-9` | For a score you use as a result, disclose scoring method, codomain, polarity, characteristic basis, comparability basis, and use boundary through the subject pattern. A quotation can establish what someone reported. |
| `CC-C31-10` | A source-dependent use retains the source contribution, assumptions and limits needed by its claim. Use G.2 when a current comparative SoTA basis is needed; a familiar method or bounded historical result does not require a new source row merely to be used. |
| `CC-C31-11` | Source labels retain their clear local meaning. Use C.30.STRAT only for unresolved stratification or structure meaning that changes the characteristic use. |
| `CC-C31-12` | A vector, card, or report-only proxy states a lowering or reopen condition when proxy audit worsens, measurement or comparability basis changes, evidence relation, evidence-provenance relation, or source relation becomes stale, characteristic head changes, or a related subject pattern changes. |

### C.31:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| `ScalarModularityScore` | A single score claims architecture quality. | Recover the properties that could change the answer (§§4.1–4.1a). State them directly or use `ModularityVectorLite`. To rely on the score itself, justify it under its subject pattern. Without that basis, report only who gave which score. |
| `UntypedMeasureList` | A table of heads appears without characteristic, scale, declared measurement basis, or repair action. | Classify heads and create C.16-compatible cards only where the recovered claim needs them. |
| `MeasurementBeforeRepair` | The practitioner is asked for full measurement before one useful move exists. | Follow a required change or use to the step that could fail or impose extra work. What must be available or changed elsewhere for that step to succeed? Compare changing that dependency with leaving it in place (§§4.1, 4.5). Measure the relevant properties when the task requires it. |
| `OpenInterfaceEqualsModular` | Interface publication is treated as modularity. | For substitution, check whether the replacement can do the required work over the conditions of use, including the changeover (§4.1.1). To assess openness, establish who can obtain and implement the specification (§4.5). Use A.6.M for a disputed interface relation. |
| `ComplexityAsOneCharacteristic` | Algorithmic cost, graph-connectivity cost, policy and approval cost, evidence-maintenance cost, and cognitive cost are averaged. | Keep residual heads claim-scoped and apply lens or measurement patterns when those uses are being made. |
| `ProxyBecomesValue` | A report-only proxy becomes a beyond-local-repair claim. | Try improving the reported value while leaving the work unchanged (§4.7). Check for that divergence against evidence the indicator could miss. Keep the bounded report and justify any stronger claim under its own rule. |

### C.31:9 - Consequences

Benefits:

- Vary one design choice while keeping the interface promises. A lost option or a decision someone else must revisit can reveal where to change the interface, hide the choice or decide it jointly (§4.1.1).
- Cheap repair remains possible before measurement.
- Characteristic, declared-measurement-basis, comparability-basis, proxy-risk, and subject-pattern boundaries are visible.
- DSM, MOSA, platform, product-line, and architecture-operation sources can inform practice without importing their ontology wholesale.

Costs:

- Familiar score language often has to be downgraded to report-only use.
- Cross-case comparison needs the applicable measurement and comparison grounds, with quality, source, evidence or decision work when that claim requires it.
- Some "complexity" statements need a characteristic, a lens-backed interpretation, or a residual cue.

### C.31:10 - Rationale

C.31 is a characterization pattern because modularity and reusable-structure talk changes engineering action through characteristics: coupling, cohesion, interface variation, substitutability, reuse, evidence reuse, hidden coupling, source-return cost, and residual growth. Their use depends on recovering the subject and relevant structural relation, then adding scale, measurement or comparison grounds only for the claims that need them. The account should explain the answer or warranted repair and the limits on that conclusion.

The small first inquiry preserves affordability. A practitioner may need one relation to repair, one interface grammar to tighten or one residue to account for. These distinctions determine whether measurement could improve the next move; a complete diagnostic answer can stop without a full card.

The pattern rejects a single complexity or modularity score because selected heads are not automatically commensurable. When a local score is useful, it belongs under disclosed scoring, comparator, characteristic, declared-measurement-basis, and subject-pattern discipline.

### C.31:11 - SoTA-Echoing

| Source or practice | Question and contribution | Adopt and adapt for C.31 | Rejected overread | Practitioner implication |
| --- | --- | --- | --- | --- |
| [Parnas on decomposition](https://www.cs.lafayette.edu/~gexia/cs301/resources/parnas.html) | Group processing stages or hide a changeable decision? A single decision can run through many stages. | Adopt the search for such decisions **before** dividing the work. Adapt the test to the recipient's choices (§4.1.1). | A name or a hierarchy of calls can conceal dependence on a format or order. | Try changing the decision while the recipient keeps every promised option. Reopen the boundary if the recipient must still know the decision (§5.1). |
| [Olteanu, Koch and Antova, §6.1](https://www.cs.cornell.edu/~lantova/papers/icdt2007_long.pdf#page=26) | Prime factorization of finite relations. | §4.1.1 derives forced joins when all acceptable designs must remain available. [C.31.IA §4.4](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia44---how-can-we-divide-the-decisions-without-losing-a-promised-arrangement) develops the comparison for a restricted offer. | Observed designs alone need not delimit support. | Establish the range before excluding a mix. |
| [Parnas on decomposition](https://www.cs.lafayette.edu/~gexia/cs301/resources/parnas.html) and [Kenig and Mizrahi, §1](https://doi.org/10.4230/LIPIcs.ICDT.2025.8) | Which decisions should be shared when the teams are fixed? | §4.1.1 adapts Parnas's distinction between system decisions and work left to the modules. We derive the lists of differences from failed transfers. Meeting every list is the hitting set problem as defined by Kenig and Mizrahi. | The test covers advance agreement on actual design decisions. A different interface or further negotiation changes the problem. | Trying one familiar agreement can cost less. Search when it would commit a valuable choice too early. Keeping only the needed settings may help, but even listing all failures can be costly. |
| [Haeupler and colleagues, §2](https://arxiv.org/pdf/1105.2397#page=3) and [Goranci, Henzinger and Peng, §1](https://arxiv.org/pdf/1702.01136#page=2) | Cycle detection and reachability between selected vertices. | In §4.1.1 keep the paths relevant to independent changes. | Preserving reachability alone can lose duration. | Look for a way back before admitting a step. |
| [Design structure matrices](https://dsmweb.org/design-structure-matrix-dsm/) | Where would joint design help? Clustering reveals dense internal ties. | Adopt grouping by typed dependencies (§4.5), then test for lost options (§4.1.1). | A single external dependency can obstruct every replacement. | On unexpected propagation look for missing entries and joint conditions that pairs alone cannot show. |
| [Cabigiosu and Camuffo, *Measuring Modularity*](https://doi.org/10.1109/TEM.2016.2614881) | Would another product measure suggest the same organization? The measure can affect the inference about suppliers. | Adopt comparing measures for the actual use (§§4.3, 4.5). | One index cannot establish how the groups work together. | When measures suggest different repairs, trace the design decision to the groups (§4.1.1). |
| [Jung and Simpson on modularity indices](https://doi.org/10.1080/09544828.2016.1252835) | Can our index distinguish the architectures in question? Some indices miss a common bus. | §4.5 adapts the comparison to the distinction needed for the repair. | Success on one architecture type need not transfer. | Check discrimination again before using the index on a new type of matrix. |
| [MOSA Implementation Guidebook, February 2025, Appendix C](https://www.cto.mil/wp-content/uploads/2025/03/MOSA-Implementation-Guidebook-27Feb2025-Cleared.pdf) | Can another supplier build a replacement? Interface information and rights to use it matter as well as standards. | Adapt that distinction to the checks of access, conformance and substitution (§§4.1, 4.5). | A compliant connector cannot qualify a product. | Recheck on changes to rights, suppliers or service (§5.1). Use actual acquisition terms for procurement. |
| [SEI, *Variability in Software Product Lines*](https://www.sei.cmu.edu/library/variability-in-software-product-lines/) and [the SPLE survey](https://arxiv.org/abs/2605.21353) | Which variations belong in the common design? A shared mechanism can save repeated work but incur support costs even where nobody exercises the option. | Adapt variability management to check what variants can actually be made, including exceptions (§4.5). | Counts of reused parts and tools alone cannot show the saving. | Reconsider a missing variant or two conflicting rules for a variation. Use C.31.RSA for the accounting. |
| [Conway, *How Do Committees Invent?*](https://melconway.com/Home/Committees_Paper.html) and [Colfer and Baldwin, *The mirroring hypothesis*, partial mirroring](https://doi.org/10.1093/icc/dtw027) | Who can explore a different interface? A division of design work can narrow the search. Knowledge can extend beyond assigned components. | §4.1.1 adapts Conway's test to the proposals that need joint investigation and uses the exceptions to look for actual means of coordination. | Reject inferring a module boundary from the organization chart or a technical dependence from a conversation. | Try reopening the decision while it is still possible to change both sides. Reconsider the explanation if the designers already had a way to do that (§5.1). |
| [Amdahl on parallel work](https://www.cs.cmu.edu/~18742/papers/Amdahl1967.pdf), [the fixed-work bound](https://cvw.cac.cornell.edu/parallel/efficiency/amdahls-law), [Yavits et al.](https://arxiv.org/abs/1306.3302) and [Lu](https://arxiv.org/abs/2603.20654) | Would more parallel work meet a deadline? Synchronization can outweigh the saving. The work or the relative rates can also change. | §4.5 adapts the fixed-work bound to exclude an inadequate split before costing every exchange. Compare what the added coordination actually delays. | Reject proportional improvement by counting workers, modules or processors. A limit on speedup does not predict a queue. | Recalculate if the load, sequential part or available rates change (§5.1). For a changed flow use E.18 or C.30.TFS-REL, for a disputed mathematical transfer C.29. |
| [Campbell on social indicators](https://www.sciencedirect.com/science/article/pii/014971897990048X) and [Manheim and Garrabrant on Goodhart effects](https://arxiv.org/abs/1803.04585) | Could pressure to improve the measure reward a different change from the one intended? | Adapt the incentive question to each measure (§4.7). Check for cases the measure can no longer reveal. | An accurate report of selected cases can mislead. | After a change to incentives or reporting, check the result against evidence that would still expose the loss. |

**Source-use and refresh.** A source row identifies a contribution and its limits. A historical method or result can support a use within its established premises; it does not establish the current comparative standing of an approach. When the question depends on present acquisition rules, a changed interface standard or newer comparative evidence, recover that basis through G.2 or the applicable source rule before relying on it. A source citation supplies no missing measurement, conformance test or decision premise.

Reopen only the dependent characteristic, comparison or repair when its source meaning, assumptions or applicable rule changes. For example, a changed substitution specification can alter InterfaceStandardizationShare and SubstitutabilityWidth while leaving an earlier counted population intact. A queueing-model change reopens the dependent bottleneck inference; it does not erase an independently observed dependency. Preserve unchanged source uses and bounded historical results.

### C.31:12 - Relations

| Pattern | Relation |
| --- | --- |
| `C.30.STRAT` | Recovers unresolved stratification or structure meanings in source labels when those distinctions change the C.31 use. |
| `A.6.M` | Repairs a module-interface claim when its meaning or required substitution conditions remain unresolved. |
| `C.31.RSA` | Governs reusable-structure accounting, bespoke residue, and report-only shares. |
| `C.31.ASAP` | Governs architecture scale-preference claims after C.31 names the scale-sensitive characteristic, scale variable or window, and repair direction. |
| `C.16`, `A.17`, `A.18`, `A.19` | Govern characteristic, scale, coordinate, score, unit, comparability, and measurement admissibility. |
| `C.25` | Governs broader quality-family Q-Bundles when modularity is used in a quality claim. |
| `C.30` and `C.30.ASV` | Govern architecture claims and structural views that supply C.31 subjects. |
| `C.33`, `C.34`, and `C.35` | Use C.33 to find which dependencies a description reveals or hides. Use C.34 to check which conclusions about the modules or the work remain warranted after changing the description, model or implementation. Use C.35 to recover the kind of a generated or discovered result and assess its adequacy for the next architecture use. C.31 remains the pattern for modularity, reuse, proxy-risk, report-only, and characteristic use. |
| `C.30.ILC` | Governs cross-scope residual and frustration recognition when architecture move triage is being made. |
| `C.29` | Resolves mathematical representation choice, transfer or reliance questions for compression, RG, epiplexity or graph-based interpretation when the ordinary treatment is insufficient. |
| `C.27`, `C.18.1`, `C.19.1` | C.27 governs temporal-claim adequacy, C.18.1 scale-law lens binding, and C.19.1 scale-based comparison, preference, or waiver. For temporal or set-dynamic claims involving learning transfer, exception slope, or scale-window movement, use the applicable branch. |
| `C.28` | Governs causal-use claims. |
| `A.10`, `B.3`, `A.20`, `A.21` | Govern evidence provenance and reliance, named assurance claims, internal-constraint results, and named gate decisions, respectively. Safety and release claims use their direct domain patterns. |
| `C.32.P2S` | Uses C.31 modularity and reusable-structure characteristics when problem pressure must continue into candidate synthesis, decision, realization, and actual-structure feedback; C.31 still governs only characteristic and report-only modularity use. |
| `G.2`, `C.32`, `G.5`, `C.11` | Define SoTA-basis, candidate architecture synthesis, selected-set declaration, and local-decision predicates, respectively. Candidate-generation or architecture-synthesis claims use the Method and conditions in C.32 or another applicable synthesis pattern. C.31 records only modularity or reusable-structure characteristic use and report-only boundaries. |

### C.31:End
