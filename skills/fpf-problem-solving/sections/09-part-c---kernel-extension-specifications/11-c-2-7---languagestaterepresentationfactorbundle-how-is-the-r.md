## C.2.7 - `LanguageStateRepresentationFactorBundle` — How Is the Representation Organized?

> **Type:** Definitional (D)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain-name.** Language-state representation-factor bundle.

**Use this when** choosing a code, comparing representations or deciding what a recipient must be able to read. Identify the representation and its units. Describe them directly if that suffices.

**What goes wrong if missed.** Two codes with the same fraction of units active can call for very different observations. A label such as “symbolic” can conceal a missing interpretation.

**What this buys.** Find which units carry the distinction a recipient needs, even when the rule for acting on it will be chosen later (§4.1.2).

### C.2.7:1 - Problem frame
Published position claims in the declared language-state chart over `U.CharacteristicSpace` must keep representation factors such as locality, sparsity, and symbolicity distinct.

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

Before comparing factors, identify the representation and the units being described. A model-side code and its written summary need not have the same factors.

For example, four lights can represent four states with one light on. Eight lights can represent 28 states with a different pair on for each state. The active fractions agree, `1/4 = 2/8`. Neither sets a universal sparsity threshold. One active address identifies the first code’s state. One fixed light read as off leaves three states open. In the second code you need both active addresses or equivalent information. Yet if you route alarms with light 2 on to one queue and all others to another, reading light 2 alone suffices. **Locality for which distinction?**

The list `{2,7}` and the vector `[0,1,0,0,0,0,1,0]` express the same pair. If decoder D1 assigns that pair to S and D2 assigns it to T, the interpretation changes even with the same list. Preserve access to the unit order and applicable decoder. Rewriting the vector as a list leaves the underlying code and its factors intact. Counting written marks would change the comparison.

##### C.2.7:4.1.1 - Why begin with these factors?

The three questions separate where to look, how many units are active and what rules give symbols their meaning. Use only the factors that matter (§16.1). They can vary separately without being statistically independent. To compare reconstruction errors, robustness or effects of interventions use the corresponding Characteristics directly. Add a factor under §4.3 if a further property of the representation matters.

##### C.2.7:4.1.2 - Which positions must we record before we know the rule?

The designer can wire a fixed selection of lights to a recorder. Later the operator will choose a routing rule. Which positions let the operator apply **any of the proposed rules** to a past alarm? Count exact on/off readings. Assume every set of *k* lights among *n* can occur, exactly *k* are on in each snapshot and there is no other source.

Each rule asks whether at least *h* lights are on in a specified set *S*, for a whole number *h*. For *r* positions in *S*, the count ranges from `max(0, k + r − n)` to `min(k, r)`. At most `n − r` lights can be on outside. Ignore rules with constant answers.

**Start with all positions together. For each remaining rule split each group into positions inside and outside its set. With free wiring, leave a largest final group unrecorded.** If its size is *b*, wire the other `n − b` positions. Subtract their active count from *k*. This gives the count in the omitted group, which each rule includes in full or ignores. The splits take at most one membership test per position per rule. Verify that the chosen positions can be read together.

**Could fewer readings suffice?** Suppose two omitted positions fell on opposite sides of a split. Turn on `h − 1` other lights inside that set and `k − h` others outside. The count bounds for a nonconstant rule ensure room on both sides. Turn on either omitted light. The recordings agree and the routes differ. So all omitted positions must belong to one group. Under wiring restrictions omit as many positions in one group as possible subject to reading all others together. If no such wiring exists, the requested coverage is impossible. A feasible wiring attaining `n − b` is already optimal.

With free wiring, if the designer learns the rule before wiring, a single nonconstant test splits the positions into just two groups. Record the smaller, using `min(r, n − r)` positions. To be equipped for whichever test comes first, allow the largest such minimum if you can choose the wiring then. Constant answers cost no readings.

For the pair code, take “any light in 1–4” and “any light in 3–6”. Either rule known in advance needs four fixed positions. Together they split the panel into four pairs. Record, for instance, positions 1–6. **Six** are necessary even though only two lights are on. If the supplier can instead send both active addresses, the operator can also try a rule outside this family. That changes the operation at the source. Compare its cost and availability before changing the recorder.

The supplier might send just the two verdicts. Together they tell us whether any light in 1–6 was on. Can we tell whether light 1 was on? A negative first answer rules it out. But “yes, no” fits both `{1,7}` and `{2,7}`.

**Can I change the rule after recording individual positions?** For the same code a new nonconstant threshold works on *all* recordings exactly when its set keeps the omitted positions together. Splitting 7 from 8 can lose an answer. Yet on one recording you may know both are off. Let *b* now count the positions actually omitted and *m* those lit among them. If the new set contains *u* omitted positions, add between `max(0, m + u − b)` and `min(m,u)` to the observed count inside the set. Both ends are possible by filling outside or inside first. If the answers agree, use that answer. Otherwise the recording leaves this case open.

#### C.2.7:4.2 - Non-collapse rules

Representation organization, articulation and closure are assessed under their own Characteristics; source and use claims retain their direct predicates. A distributed code can be computed from an identified trace; a symbolic note can leave its meaning unclear; a sparse representation can express a claim that remains open. Assess each relevant facet on its own grounds. The representation factors alone establish neither evidence for the claim nor permission to act on it.

#### C.2.7:4.3 - Extension rule
Authors may add extra local representation factors only if the extension is published as a factor addition rather than as a new master factor that erases the core factor bundle.

### C.2.7:5 - Archetypal Grounding
A model-state cue can use a highly distributed representation and be obtained from an identified recorded state; a symbolic note can be low articulation if its semantics are still vague.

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
The pair code in :4.1 is distributed. Publishing its unit order and complete decoding rule can make its interpretation highly articulated without changing the code's locality. A symbolic wrapper with an unspecified decoder would leave that interpretation unresolved.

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
- which additional factor changes the intended comparison or use?

#### C.2.7:14.2 - Review prompt
Which comparison do the reported factors support? Can the same readings call for different inspections (§4.1)?

#### C.2.7:14.3 - Cross-facet reminder
Check expression, closure, source and use on their own grounds (§4.2).

### C.2.7:15 - Extension and Migration Notes

#### C.2.7:15.1 - Local extension rule
A new factor needs its own question. Test it under §18.2.

#### C.2.7:15.2 - Migration from alias-heavy prose
Expand aliases before comparisons, Bridge claims or later use (§16.3).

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
If a representation shift matters in transport across contexts, note that the shift may alter what is preserved or salient. Use `F.9` for the Bridge and its bounded-use claim when the receiving use needs a semantic relation between local senses from different contexts; use `F.9.1` only for a separate optional stance note about that claim.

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
