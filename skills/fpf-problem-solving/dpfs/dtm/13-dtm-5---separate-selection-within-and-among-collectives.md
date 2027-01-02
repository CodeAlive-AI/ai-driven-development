## DTM.5 - Separate Selection Within and Among Collectives

**Type:** Method
**Status:** Stable

### DTM.5:1 - Problem frame

**Use this when** a variant becomes more common within each participating group, yet its overall prevalence changes differently—or when a claimed advantage of a collective is being used to explain which variants continue.

A shortcut can gain users inside every team while teams that use it less contribute more of the next period's procedures. Conversely, a practice can be costly to a current member while supporting a group's continued operation. These situations require distinguishing units of continuation and the processes that change their weights.

Trace the receiving units to their sources. That can settle a question about origins even when the shares of credit remain open. To explain an aggregate change, separate shifts in contribution weights from changes in what was passed on. Establish which parts, if any, have a supported selection mechanism. The decomposition alone does not establish causation or justify privileging a higher level.

For comparing the current performance of two organizations without a question about differential continuation, use the existing evaluation and choice methods.

### DTM.5:2 - Problem

An overall mean mixes changes within groups with changes in the groups' contributions to what continues. Calling either component “group success” leaves its unit unclear: more copied methods, more learners, survival of the same organization, or more successor organizations.

The same arithmetic can also arise without selection. Reconstruction, unequal exposure, recruitment or a changed measurement can alter the mean. A useful account must therefore distinguish the bookkeeping identity from the causal explanation.

### DTM.5:3 - Forces

| Force | Tension |
| --- | --- |
| Groups influence continuation | A chosen grouping can create an apparent group effect without a group-level cause. |
| Aggregate change is observable | Its contributing events may have different sources or mixed parentage. |
| Within-group advantage matters | It may conflict with what makes a collective continue or contribute. |
| Selection language is compact | It can conceal changes of counted unit and normative recipient. |

### DTM.5:4 - Solution

*What continues? → What did each source contribute? → What changed in what it passed on? → Would the explanation survive another defensible allocation? → What can we usefully change?*

#### DTM.5:4.1 - Decide what the next population counts

Name the earlier population, the receiving population and the interval or transition connecting them. Specify the continuing unit: an executed method variant, a learner retaining it, a transmitted procedure instance, or a collective with an identified successor relation.

A group can supply many transmitted instances without producing a new group. Count instances for variant continuation and successor groups for collective reproduction. To infer one count from the other, establish the number of instances contributed through each successor, how joint contributions enter the count and which contributions travel outside that route (§5.3). Check what survival, revenue or an evaluation score actually measures before using it for either question.

C.36 supplies the cultural relations; DTM.1 identifies the variant and affected work. Return to DTM.2 if the available record shows only copies of descriptions while the claim concerns continued execution.

#### DTM.5:4.2 - Recover contribution weights and within-group change

Establish the source relation at the detail the question requires. For a particular procedure, follow a step back through the versions its authors used. Look for the proposed source in drafts and in the exchanges that preceded the change. A match alone leaves independent invention possible. For a change in a population mean, supported group counts and means, or bounds on them, can suffice even when individual continuations cannot be identified. Equal membership gives no grounds on its own for equal contribution.

**How many sources and how many results?** Identify the sources of each distinct receiving unit. For a question about participation, count that unit once for every source that helped produce it. For the number of results, take the union. If only the separate counts survive, check which results might be shared. With free overlap among sets of distinct results, [count each result once](../../sections/09-part-c---kernel-extension-specifications/149-c-44---engineer-attention-control-for-work-with-multiple-dem.md#c4446---build-try-and-maintain-the-arrangement). The total ranges from the largest individual count to the sum, capped by the size of the population if known. For [two contributions in a known population](../../sections/09-part-c---kernel-extension-specifications/98-c-36---cultural-evolution-and-cultural-evolution-engineering.md#c3642---how-changing-what-reaches-participants-or-who-works-together-can-change-a-practice), what else can the totals tell you? Knowing who contributed can settle one question and leave the division of credit open (§5.5).

For an additive decomposition of a total, account for every receiving unit once. Allocate a shared unit's weight according to a rule justified for that use. A convention can settle an accounting question. Actual inheritance or borrowing requires evidence of the source relation. Where shares remain unresolved, preserve the known sources and any justified bounds. Distinguish the part attributed to the identified groups, any external part and gaps in coverage.

Locate the first difference between what reached the recipient and what they reconstructed, retained and passed on. Could recruitment or observation alone change the recorded distribution? Follow the source through to the choice while alternatives were still available. A difference introduced during reconstruction needs no preference for the changed form (§5.2).

#### DTM.5:4.3 - Decompose the aggregate change

For a property with meaningful differences and weighted means, let π_g be the source population's weight in group g, z_g its initial mean, w_g its contribution per source unit to the covered part of the receiving population, and Δz_g the change in the corresponding transmitted mean. Divide the contribution credited to each group by its original amount in the same source units used to form π_g. Thus π_g w_g is the group’s credit per unit of the whole source population. For example, if source units are equally weighted people and the credits count procedures, divide each group’s credited procedures by its original head count to get w_g. Use groups with positive source weight. The weights π_g sum to one. For this calculation the mean contribution w̄ must be positive. The source-attributed contributions must cover that part without omission or double counting.

For a group assigned zero continuation weight in this decomposition, the weighted transmitted mean and `Δz_g` for that group are undefined. Keep its initial weight and mean in `z_old` and the covariance, with `w_g = 0`. Sum transmitted means and changes only over groups with positive contribution. A known source may receive zero weight under an accounting convention. If the weight denotes an observed count, a missing record warrants zero only when the evidence establishes absence.

The covered mean and its difference from the initial mean satisfy:

~~~text
z_cov = Σ_{g: w_g > 0} π_g w_g (z_g + Δz_g) / w̄
z_cov − z_old
  = Cov_π(w,z) / w̄ + Σ_{g: w_g > 0} π_g w_g Δz_g / w̄.
~~~

First keep the old group means and give each group its share of the contributions, `π_g w_g / w̄`. Subtracting the old mean gives the first term because the covariance is the weighted mean of the products minus the product of the weighted means. Then replace each contributing group’s earlier mean by its transmitted mean. This gives the second term. The intermediate mean enters once with each sign and cancels (§5.1). With complete coverage, `z_new = z_cov`.

**Could changing the division of credit reverse the first term?** Keep the receiving units, their weights and values fixed. Imagine assigning each unit its sources’ **earlier** means in the proportions credited to them. The weighted average of those assigned values is just the intermediate mean above. This lets us bound it before committing to one allocation (§5.5).

If each unit’s credit can be allocated independently to any of its eligible sources, take the smallest eligible earlier mean for each unit and average with the receiving weights. Repeat with the largest. No split among those sources can give a value outside their range, and choosing the respective extremes attains both bounds. Subtract the old mean from each bound. For the second term subtract those first-term bounds from the observed change in the covered mean, reversing their order. The two terms must still add to that change. If both terms matter together, use the same allocation for both.

If each allocation must respect minimum shares, first check that they fit within one unit of credit. Allocate them, then place the remaining weight at the appropriate extreme if permitted. If sources have common limits across units, find both extremes with those limits enforced jointly. A common sign over the entire range can settle the direction. If the possible values include both signs, find which assignment would change the answer and what could establish or exclude it. An allocation rule used for bookkeeping can settle the calculation while leaving the mechanism open.

For partial coverage, let c be the covered fraction of the receiving population (0 < c < 1) and z_ext the mean property in the rest, using the same counted unit and weighting convention. Include the contribution from outside the coverage.

~~~text
z_new = c z_cov + (1−c) z_ext
z_new − z_old = c (z_cov − z_old) + (1−c)(z_ext − z_old).
~~~

An unknown external composition requires its own bounds. For a binary variant share and known c, the possible new share lies between c z_cov and c z_cov + 1−c until the external composition is constrained (§5.4). If the receiving population is nonempty and entirely external to the identified groups, its mean is the external mean. If there are no receiving units at all, the count of continuations is zero. A mean property among those continuations and a change to that mean are undefined. MMP and the relevant mathematical methods supply the calculation.

In the decomposition of `z_cov − z_old`, call the covariance term the between-source change and the weighted mean of the transmitted changes the within-contribution change. For partial coverage, scale both by c and account for the external part separately. The decomposition does not establish what caused the observed contributions or changes. If the units are collectives, redefine z and w for collective continuation before using either term (§5.3).

For a question needing no scalar aggregate, retain the corresponding source and change table. Do not invent a total score solely to use the formula.

#### DTM.5:4.4 - Test the proposed selection mechanisms

Did any units arrive from outside the groups? Account for their contribution to the mean separately ([§4.3](13-dtm-5---separate-selection-within-and-among-collectives.md#dtm543---decompose-the-aggregate-change), [worked example in §5.4](13-dtm-5---separate-selection-within-and-among-collectives.md#dtm554---external-arrival-changes-the-receiving-mean)). For within-group selection, identify the process by which variants contribute differently under the group's conditions. For a between-group explanation, identify what group property changes survival, contribution, recruitment or successor formation.

Could a difference in access, support, age or observation completeness produce the same decomposition? Trace the occasions available to each group, how choices were made within them and what was actually observed. Check contact with the source separately from exposure to the material (§5.1 and [C.36 §4.2](../../sections/09-part-c---kernel-extension-specifications/98-c-36---cultural-evolution-and-cultural-evolution-engineering.md#c3642---how-changing-what-reaches-participants-or-who-works-together-can-change-a-practice)). Use MMP.16 and the applicable research method to compare the predictions with existing records. Seek further evidence if the remaining explanations imply different answers to a question that matters and the observation could distinguish them.

**Where could a change matter?** Hold the opportunities to contribute fixed and compare choices and results within them. Then keep those responses fixed where justified and change who gets the opportunity. Which change could account for the difference? When access itself changes responses, compare them under the new conditions. Before recommending an intervention, establish what could bring about the required change and which other contributions depend on the same support (§5.1).

#### DTM.5:4.5 - Return the decomposition to the work question

For a question about who supplied a practice, return the identified source relations and any material uncertainty about their coverage. For a question about aggregate change, state the counted units, source weights, population covered, components of the change and any supported explanation. If coverage or external composition is unresolved, return the supported range or restrict the claim to the covered part. If the commission includes changing the practice, ask which feasible change addresses the relation that matters.

A practice favored within teams but associated with lower total contribution can persist locally. A collective's growth can also coexist with costs to its members. Ask who bears those costs and which outcomes the participants value. If claims to the same hours for members’ own work and for sustaining the collective compete, use D.3 to explain the conflict and D.4 to compare responses. A count of contributions alone cannot decide priority.

Use DTM.3/.4 to examine dynamic continuation and DTM.6 when another variant changes the contribution mechanism. Stop with the descriptive decomposition when causality remains unresolved and that description is sufficient for the receiving use.

### DTM.5:5 - Archetypal Grounding

#### DTM.5:5.1 - Within-group increase is canceled by changing contribution weights

Take two equally weighted source groups. Their initial shares of variant B are 0.2 and 0.8. Along each group's transmitted contribution the B share increases by 0.1. The groups supply relative transmitted-instance counts of 2 and 1.

The initial overall B share is 0.5. The receiving share is:

~~~text
(2 × 0.3 + 1 × 0.9) / 3 = 0.5.
~~~

Before allowing either share to change, reweight the earlier values to get `(2 × 0.2 + 0.8) / 3 = 0.4`. The contribution-weight change is −0.1 and the within-contribution change is +0.1. They cancel. An unchanged aggregate conceals both changes (§4.3).

The weights count transmitted instances, not new organizations and not usefulness. The result does not establish why the low-B group supplied twice as much. Better results, broader access or a sampling difference are possible explanations requiring different follow-up.

If the two groups instead supply equal counts at the same transmitted shares, the new B share becomes 0.6. Return to the original 2:1 contribution counts. Suppose the first group had twice as many invitations to demonstrate and the same uptake per invitation as the second. Changing the learning method could leave that difference in opportunity intact. With equal invitations and twice the uptake, look for what differed at the demonstrations and how recipients chose. Check what would still hold if the audiences changed (§4.4).

#### DTM.5:5.2 - A copied method can change without being selected

Give each teaching group equal weight. Count one reconstruction of its procedure with that same weight. Suppose the reconstructed procedure omits a timing check that the teacher performs. With no change in weights, any change in the mean belongs to the within-contribution term. Under the rules for reading the notation, could a procedure without the check meet every instruction? If so, those instructions alone permit the omission. To explain this omission, examine what the learner had seen, what they could infer and what they actually did. Even access to a demonstration need not establish a deliberate choice (§4.2).

The next action is to study reconstruction with DTM.2 and the relevant learning or notation method. Calling the change selection would direct attention away from how the recipient obtained the new variant.

#### DTM.5:5.3 - Counting successor collectives answers another question

A project network may form successor teams with different arrangements. If the question is which arrangement becomes common among successor teams, count those teams and recover their formation relations. To find which procedure most workers later use, count workers using each procedure over the stated period. Frequent use by one worker can dominate a count of executions.

Most workers could use one source team’s procedure in just a few large successor teams. Suppose each worker belongs to one team and uses one procedure. Given the worker counts and procedure shares within each team, we can multiply each share by the size of that team and add to recover a count of users. Knowing only the number of teams that use the procedure leaves their sizes and the extent of use in each open (§4.1).

#### DTM.5:5.4 - External arrival changes the receiving mean

One procedure instance A continues from the identified source, with B-share z_old = z_cov = 0. One instance B arrives from outside that source set. The receiving population has two instances, so c=1/2 and z_ext=1. Its B-share is (1/2)×0 + (1/2)×1 = 1/2. A source-only calculation would return zero because it answers only for the covered part.

If the external instance's variant is unknown, the whole-population B-share lies between 0 and 1/2. Additional source tracing is needed if the requested explanation or decision depends on this uncertainty and no other evidence resolves it. If the external arrival cannot be traced, state what remains open. Neither result attributes the external arrival to selection within the original source.

#### DTM.5:5.5 - Two sources for one procedure

A receiving team combines one group’s inspection method with another’s scheduling rule. Both groups supplied material. Each helped produce one procedure. Only one procedure enters the receiving count (§4.2).

Suppose the question is whether procedures include a check. Earlier the groups had equal weights. None of the first group’s procedures included it and all of the second group’s did. The new procedure includes it. The share rises from one half to one. For this accounting exercise any split of the single procedure’s weight is allowed. Crediting a fraction `r` to the second group gives an intermediate mean of `r` (§4.3).

The first term is `r − 1/2` and the second is `1 − r`. The first can be negative or positive. Their sum stays one half. Even knowing that both groups supplied material does not establish which group received most of the weight. If the record instead establishes that the check came with the scheduling rule, we can name the source of that feature without deciding how to divide credit for the procedure.

### DTM.5:6 - Bias-Annotation

Grouping by a striking label can make an accounting effect look like a collective cause. Recover the source relations and plausible alternatives before asserting that causal level.

The phrase “higher-level success” also invites a value judgement. Name what continues and who benefits separately.

### DTM.5:7 - Conformance Checklist

- The earlier and receiving populations, interval and counted unit are identified.
- Group contribution is not confused with reproduction of the group itself.
- For a question about sources, establish the groups and the relations claimed. For an additive decomposition, justify the source weights or retain their uncertainty. The weighted within-source mean change in this decomposition is defined for groups with positive continuation weight.
- Does the conclusion cover the receiving population and count each contribution on the agreed basis? If part is unobserved, can a bound for the whole already settle the question? Otherwise give the supported result for the covered part and identify what remains open.
- The decomposition uses consistent units and does not serve as its own causal explanation.
- Reconstruction and differential exposure remain alternatives where they could change the answer.
- The practical conclusion retains conflicts among affected participants instead of assigning automatic priority to a level.

### DTM.5:8 - Common Anti-Patterns and How to Avoid Them

**The aggregate did not change, so nothing happened.** Recover both components and their possible cancellation.

**A profitable team has higher reproductive success.** Establish the continuation unit and contribution relation; profit may explain one, but does not define it.

**A covariance proves group selection.** For a causal claim, ask how group properties affect contributions. Test a rival explanation. Could unequal access alone produce the association (§4.4)? Stop at the decomposition if it answers the question.

**Every inherited change is selection.** Keep reconstruction and transformation distinct from differential continuation.

### DTM.5:9 - Consequences

The method exposes conflicts hidden in a population mean and prevents intervention at the wrong mechanism. It also limits overclaiming: a valid decomposition may leave the causal question open. Source attribution and comparable observations can be costly; their required precision follows the receiving decision.

### DTM.5:10 - Rationale

Multilevel change is not simply the same selection calculation repeated at larger scales. The objects counted, their contribution relations and the causal mechanisms can differ. An explicit decomposition makes those differences inspectable.

### DTM.5:11 - SoTA-Echoing

**What should we count?** We **adopt** the distinction in [Bourrat, *Multilevel selection 1, multilevel selection 2, and the Price equation*, §1](https://doi.org/10.1007/s11229-023-04285-1). Contribution through members and production of successor collectives can give different rankings. Bourrat examines how the accounts can be related under assumptions about composition. In §4.1 we require the actual relation before changing units (§5.3). A common ranking under one arrangement need not survive a change in group sizes.

**What if the source relation is shared?** [Borgstede, *A generalized Price equation for fuzzy set-mappings* (2025), Eq. 7 and applications](https://link.springer.com/article/10.1007/s12064-025-00438-7) allows graded membership and recurrence relations, including cultural transmission. We **adapt** the use of weighted links for a fixed, covered population. Weights need grounds. Counting each source’s involvement in full overcounts shared results. In §4.3 we ask what follows across possible allocations when no unique weights are supported (§5.5). Reopen the bounds when eligibility, coverage or limits across units change.

**Why separate the changes?** Following aggregate prevalence alone can hide opposing contributions (§5.1). The decomposition needs source weights as well as outcomes. Neither term identifies a cause. Before changing access or instruction, examine which responses would persist under the proposed change (§4.4).

### DTM.5:12 - Relations

- **DTM.1/.2** supply the variant, consequences, uptake and reconstruction distinctions.
- **DTM.3/.4** investigate coupled continuation and persistence.
- **DTM.6** models interactions that can change contribution weights.
- **C.36**, **MMP.16**, **D.3/D.4** retain cultural relations, discrimination of explanations and conflicts between interests.

### DTM.5:End
