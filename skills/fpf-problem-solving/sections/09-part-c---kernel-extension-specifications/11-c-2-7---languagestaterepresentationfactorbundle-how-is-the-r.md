## C.2.7 - `LanguageStateRepresentationFactorBundle` — How Is the Representation Organized?

> **Type:** Definitional (D)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain-name.** Language-state representation-factor bundle.

**Use this when** choosing a code, comparing representations or deciding what a recipient must be able to read. Start with what the recipient has to tell apart. For an existing code, follow a signal from the equipment or message to the recipient. When designing a code, try assigning distinct signals to two cases the recipient must distinguish, using the units they can read. What can the recipient inspect together, and how does the device or procedure turn the readings into a report? Identify the representation and its units at the step you are comparing (§4.1). Describe them directly if that suffices.

**What goes wrong if missed.** Two codes with the same fraction of units active can call for very different observations. A label such as “symbolic” can conceal a missing interpretation.

**What this buys.** Find which units carry the distinction a recipient needs, even when the rule for acting on it will be chosen later (§4.1.2).

### C.2.7:1 - Problem frame
What must a reader distinguish, and can the available signals tell those cases apart? Published position claims in the declared language-state chart over `U.CharacteristicSpace` must keep representation factors such as locality, sparsity, and symbolicity distinct.

### C.2.7:2 - Problem
Using `EncodingBasis` without its underlying factors collapses several independent choices. That makes comparison brittle and encourages one-factor stories such as distributed = informal or local = precise.

### C.2.7:3 - Forces
| Force | Tension |
|---|---|
| **Comparability vs reductionism** | Allow comparison while preserving the distinctions among factors. |
| **Compact core vs extensibility** | Keep a minimal starter bundle while leaving room for domain-specific refinements. |
| **Representation vs source and use** | Describe how information is represented while retaining the distinct claims about its source and use conditions. |

### C.2.7:4 - Solution
Keep the factors of `LanguageStateRepresentationFactorBundle` separate. A local alias such as `EncodingBasis` shall identify the factors and readings it summarizes.

#### C.2.7:4.0a - Factors and their readings

Each factor has its own Characteristic and Scale, bound in the chart under A.18/A.19. Distinguish the representation being assessed from its factor readings and the form in which you publish them.

#### C.2.7:4.1 - Minimal factor readings
| Factor | Question it answers | Typical values |
|---|---|---|
| `LocalityDistribution` | Which units distinguish the represented value on the declared encoding basis? Are you given an active address or reading preselected units? What combination suffices? | local / mixed / distributed |
| `Sparsity` | What share of the declared units is active or used for the value being represented? | sparse / mixed / dense |
| `Symbolicity` | How explicit are the symbolic structures and tokens? | symbolic / mixed / subsymbolic |

**Which units carry the distinction?** If you need an exact answer about the cases represented, could two cases requiring different answers yield the very same codeword? If so, even a complete reading alone will fail. When devising a code for specified rules, group the cases by the answers those rules require. Try giving each group a distinguishable signal the sender can produce from the information available. Check what can actually be read. For the following test fix the code, unit order and decoder. Suppose the recipient must recover one specified function of the codeword from exact readings at preselected positions alone. Take any two admissible codewords that require different answers. Mark the positions where they differ. The selection must include at least one marked position for every such pair. This suffices too. Among codewords matching the readings, all then give the same answer. To prepare for several rules, include a pair whenever any one of the rules distinguishes it. If the source reports active addresses instead, compare what those messages distinguish. Finding an active unit and reading a preselected unit are different operations.

For a binary code with exactly *k* active units among *n* positions, the active fraction `k/n` says how many units are on. The pair test says where to look. To call the code sparse, state the local criterion. To interpret a symbolic report, identify what the symbols designate and how the decoder uses their combination. Apply these judgements to the representation being compared. A list of active positions and a full vector can describe the same code even when their written lengths differ. If the source chooses which active address to send, compare the codewords compatible with its selection rule. The choice itself can reveal more than the state of that one position ([§5](11-c-2-7---languagestaterepresentationfactorbundle-how-is-the-r.md#c275---archetypal-grounding)).

##### C.2.7:4.1.1 - Why begin with these factors?

The three questions separate where to look, how many units are active and what rules give symbols their meaning. Use only the factors that matter (§16.1). They can vary separately without being statistically independent. To compare reconstruction errors, robustness or effects of interventions use the corresponding Characteristics directly. Add a factor under §4.3 if a further property of the representation matters.

##### C.2.7:4.1.2 - Which positions must we record before we know the rule?

Choose a fixed set of binary positions to record before a decision rule is selected. **How few positions will support every proposed rule on every admissible input?** Assume exactly *k* of the *n* positions are active, that every such combination is possible, that position readings are exact and that no other information about this input will be available.

Each rule asks whether at least *h* positions are active in a specified set *S*, for an integer *h*. Write *r* for the size of *S*. Its active count ranges from `max(0, k + r − n)` to `min(k, r)`. Fill the outside positions first to reach the lower end, the inside ones first for the upper. Ignore rules with constant answers.

**Start with all positions together. For each remaining rule split each group into positions inside and outside its set. With unrestricted selection, leave a largest final group unrecorded.** If its size is *b*, record the other `n − b` positions. Subtract their active count from *k*. This gives the count in the omitted group, which each rule includes in full or ignores. The splits take at most one membership test per position per rule. Verify that the chosen positions can be read together.

**Could fewer readings suffice?** Suppose two omitted positions fell on opposite sides of a split. Activate `h − 1` other positions inside that set and `k − h` others outside. Nonconstant means `max(0, k + r − n) < h ≤ min(k, r)`, so these counts fit even with the two positions set aside. Activate either omitted position. The recordings agree and the decisions differ. All omitted positions must therefore belong to one group. Any feasible selection of `n − b` positions meeting the rules is optimal. With access restrictions omit as many positions in one group as possible subject to reading all others together. If no such selection exists, the requested coverage is impossible.

**What if we learn the rule first?** With unrestricted access, a single nonconstant test splits the positions into just two groups. Record the smaller, using `min(r, n − r)` positions. If we can select positions after learning which test is required, the largest of these minima suffices and the most demanding test requires it. Constant answers need no readings.

**Can I change the rule after recording individual positions?** Under the same assumptions the split argument applies to any new nonconstant threshold. We can guarantee its verdict exactly when its set keeps all omitted positions together. For one recording we may know more. Let *b* count the positions omitted and *m* those active among them, found by subtraction from *k*. If the new set contains *u* omitted positions, add between `max(0, m + u − b)` and `min(m,u)` to the observed count inside the set. Both ends are possible by filling outside or inside first. If the answers agree, use that answer. Otherwise the recording leaves this case open. To compare the cost of recording fixed positions with that of receiving an answer from the supplier, [check what the supplier must observe and transmit](11-c-2-7---languagestaterepresentationfactorbundle-how-is-the-r.md#c275---archetypal-grounding).

#### C.2.7:4.2 - Non-collapse rules

Representation organization, articulation and closure are assessed under their own Characteristics; source and use claims retain their direct predicates. A distributed code can be computed from an identified trace; a symbolic note can leave its meaning unclear; a sparse representation can express a claim that remains open. Assess each relevant facet on its own grounds. The representation factors alone establish neither evidence for the claim nor permission to act on it.

#### C.2.7:4.3 - Extension rule
Authors may add extra local representation factors only if the extension is published as a factor addition rather than as a new master factor that erases the core factor bundle.

### C.2.7:5 - Archetypal Grounding
A model-state cue can use a highly distributed representation and be obtained from an identified recorded state; a symbolic note can be low articulation if its semantics are still vague.

**An announced address or a reading I choose?** Four lights can encode four states by lighting one. Eight can encode `8 × 7 / 2 = 28` states by lighting a different pair for each state. Both use a quarter of the lights. One active address identifies the first code’s state, while one fixed light read as off leaves three states open. In the second code, learning only that one specified light is on leaves seven possible partners. If the source always sends the lower address, receiving 7 identifies the other as 8. Yet to route alarms according to whether light 2 is on, that position alone suffices. The list `{2,7}` and vector `[0,1,0,0,0,0,1,0]` name the same pair in this order. Its meaning still depends on the decoder. Apply [§4.1.2](11-c-2-7---languagestaterepresentationfactorbundle-how-is-the-r.md#c27412---which-positions-must-we-record-before-we-know-the-rule) to the two rules below.

For the pair code, take “any light in 1–4” and “any light in 3–6”. Either rule known in advance needs four fixed positions. Together they split the panel into four pairs. Record, for instance, positions 1–6. **Six** are necessary even though only two lights are on. If the supplier can instead send both active addresses, the operator can also try a rule outside this family. That changes the operation at the source. Compare its cost and availability before changing the recorder.

The supplier might send just the two verdicts. Together they tell us whether any light in 1–6 was on. Can we tell whether light 1 was on? A negative first answer rules it out. But “yes, no” fits both `{1,7}` and `{2,7}`.

Suppose a decision aid uses the eight-position code above. Lights 2 and 7 together denote one alarm state. The operator looks up the pair, then reads the procedure for that state. On a panel where each light announces an independent fault, the same two lit positions could call for two separate checks. The codebook tells the operator which reading applies here.

A researcher can describe a distributed activation pattern in a symbolic hypothesis. Assess the model-side code and the hypothesis's expression separately; symbolic form alone establishes neither the hypothesis's articulation nor its warrant.

### C.2.7:6 - Bias-Annotation
The pattern resists inferring a stage or progression from one representation factor alone.

### C.2.7:7 - Conformance Checklist
- `CC-C.2.7-1` `LanguageStateRepresentationFactorBundle` **SHALL** be published as a factor bundle, not as a hidden scalar.
- `CC-C.2.7-2` Local aliases such as `EncodingBasis` **MAY** exist only with an explicit docking to the bundle's factors.
- `CC-C.2.7-3` Representation factors **MUST NOT** silently replace the source and use claims recovered through C.2.6 or `LanguageStateClosureDegree`.
- `CC-C.2.7-4` New local factors **SHALL** preserve the factor-bundle discipline.

### C.2.7:8 - Common Anti-Patterns and How to Avoid Them
- **One-factor myth.** Treating distributed/local or symbolic/subsymbolic as the whole story.
- **Progression collapse.** Equating representation shifts with formalization or closure.
- **Alias capture.** Letting `EncodingBasis` or a similar local alias erase the factor bundle.

### C.2.7:9 - Consequences
The benefit is cleaner comparison across schools, substrates, and publication forms. The trade-off is the effort needed to make the relevant factor readings explicit.

### C.2.7:10 - Rationale
Separate representation factors let the reader compare code organization while assessing articulation and closure and establishing the required source or use claims on their own grounds. The starter triple earns its place through the three receiving questions in :4.1.1. A direct selection of other representation Characteristics is preferable when it answers the task with less irrelevant assessment.

### C.2.7:11 - SoTA-Echoing
The triple is an FPF starting choice for :4.1.1, with bounded external comparisons:

| Source and status | Contribution and boundary |
|---|---|
| [Elhage et al., *Toy Models of Superposition* (2022)](https://transformer-circuits.pub/2022/toy_model/toy_model.pdf), pp.1–5, historical research basis | Feature directions can differ from neuron basis directions. This supports identifying the units and basis before interpreting locality or sparsity; the toy models do not establish the FPF triple for all representations. |
| [Fraser-Taliente et al., *Natural Language Autoencoders* (2026)](https://transformer-circuits.pub/2026/nla/index.html), Method and Discussion | The method maps activations to text and reconstructs activations from that text. Reconstruction and the interpretation of the explanation require their own assessment. This is a current case for selecting task-specific Characteristics alongside, or instead of, starter factors. |

### C.2.7:12 - Relations
- Builds on: `A.18`, `A.19`, `C.2.2a`, `C.2.LS`.
- Coordinates with: `C.2.6`, `A.16.0`, `A.16`, `A.16.1`, `B.4.1`, `B.5.2.0`, `F.9` for any Bridge and bounded-use claim, and `F.9.1` only for an optional stance note about that claim.
- Constrains: language-state position publication and bridge loss notes around representation shifts.
### C.2.7:13 - Worked Examples and Factor Interaction Notes

#### C.2.7:13.1 - Distributed but explicit
The pair code in §5 distributes the identity of the complete state across the two active positions. Together they identify one of 28 states. Knowing only that a particular light is on leaves seven possible partners. If the sender always reports the lower address, receiving 7 identifies the pair (§5). Publishing its unit order and complete decoding rule can make its interpretation highly articulated without changing the code's locality. A symbolic wrapper with an unspecified decoder would leave that interpretation unresolved.

#### C.2.7:13.2 - Symbolic but still low-articulation
A shift card tells the dispatcher to send the alert to `R2`. Two crew lists use that code, one for North and one for West. The symbol is legible on the card. To direct the call, the dispatcher needs the list in force for this shift and its entry for `R2`.

#### C.2.7:13.3 - Mixed representation publication
An operator decision aid may display alert codes beside text explaining a back-end model. Assess the alert code, the text and the model-side code on their stated units. A text summary of a distributed model does not inherit the model's distribution merely by describing it. If one bundle reports several components, identify which readings concern which component.

### C.2.7:14 - Authoring and Review Guidance

#### C.2.7:14.1 - Author prompt
What must the recipient distinguish, and which units and decoding rule are available to them? Select the questions below that bear on that use.

- how local or distributed is the representation?
- how sparse or dense is it?
- how symbolic or subsymbolic is it?
- which further property of the representation matters here? Keeping the reader’s task and the answers above fixed, try changing how the units are arranged or combined. What would the reader now have to inspect or decode differently? Describe any additional factor that explains the difference separately (§4.3).

#### C.2.7:14.2 - Review prompt
Which comparison do the reported factors support? Can the same readings call for different inspections (§4.1)?

#### C.2.7:14.3 - Cross-facet reminder
Check expression, closure, source and use on their own grounds (§4.2).

### C.2.7:15 - Extension and Migration Notes

#### C.2.7:15.1 - Local extension rule
A new factor needs its own question. Test it under §18.2.

#### C.2.7:15.2 - Migration from alias-heavy prose
Recover the factors behind an alias when the comparison, Bridge claim or later use depends on them (§16.3, §18.3).

#### C.2.7:15.3 - Boundary reminder
A change of code can leave the permitted use unchanged. Check its conditions (§17.2).
### C.2.7:16 - Factor-Bundle Publication Discipline

#### C.2.7:16.1 - Minimal representation package
Show the relevant readings, including local additions. Identify gaps that could affect the comparison or next action. An alias must not imply that an unreported reading is known.

#### C.2.7:16.2 - No hidden scalar rule
“Sparse-symbolic” may summarize identified readings. It cannot serve as a single score for ranking, Bridge comparison or progression.

#### C.2.7:16.3 - Alias docking rule
Keep the mapping from a local alias to each factor it summarizes explicit and stable.

### C.2.7:17 - Factor Interaction and Cross-Facet Reading Rule

#### C.2.7:17.1 - Interaction rule
Before inferring one factor from another give the relation and the code or model conditions that justify it (§4.1).

#### C.2.7:17.2 - Cross-facet non-substitution
A symbolic account can still be unclear (C.2.4), leave a choice open (C.2.5) or require acknowledgement by an operator (C.2.6).

#### C.2.7:17.3 - Bridge reminder
When a representation changes across practices, take each distinction the receiving work relies on. Interpret the source and its counterpart under their respective conventions. For an exact answer, could two situations requiring different answers now look the same to the recipient? To guarantee an acceptable action, group all situations that still look alike at the time of choice. Cross out any action that fails in one of them. Even if each pair shares an action, different pairs may share different actions. Can the recipient pick a survivor in time for each group ([C.40.OC §4](127-c-40-oc---characterize-a-subject-for-a-possible-change.md#c40oc4---solution))? Follow each interpretation to what the recipient would conclude or do (§4.1). For alarm codes, compare what the two decoders report and which check each instruction calls for. For a shift card, use the code list in force for the receiving shift. Follow `R2` through that list. Does it identify the intended crew (§13.2)? For a claim about what draws attention, look first for evidence of what recipients noticed with that display in comparable work. If this still matters and remains open, observe what they notice before prompting them. Use `F.9` for the Bridge and its bounded-use claim when the receiving use needs a semantic relation between local senses from different contexts; use `F.9.1` only for a separate optional stance note about that claim.

### C.2.7:18 - Review Matrix and Extension Tests

#### C.2.7:18.1 - Review matrix
An assurance reader should ask:

- are all claimed factors visible in the publication or cited source;
- does any alias hide the factor bundle;
- is one factor being used as if it summarized the whole representation state;
- has representation talk started to replace articulation, closure, or source and use claims.

#### C.2.7:18.2 - Local extension test
Does the proposed factor ask something the three existing factors cannot settle? Keep it distinct (§4.3).

#### C.2.7:18.3 - Migration test for source terminology
For a source term such as "symbolic", "distributed" or "encoding basis", retain its source-local meaning and scope. If an FPF comparison needs factor readings, establish which factors the source supports and leave the others unresolved. Mere citation of the source term needs no reconstruction into a complete bundle. Test any further cross-facet claim separately.

#### C.2.7:18.4 - Bundle-comparison reminder
Compare across contexts only on identified factors. If one context uses an alias, recover its mapping before claiming comparability.

### C.2.7:End
