## DTM.2 - Build a Transmission Law from Exposure and Uptake

**Type:** Method
**Status:** Stable

### DTM.2:1 - Problem frame

**Use this when** a model predicts the spread of a way of working from contacts, messages or downloads, yet these events do not reliably produce use.

A standard can reach a group that lacks permission to adopt it. A demonstration can reach a learner who cannot yet perform its coordinated movement. A prompt can be copied into an AI workflow and then altered before it is executed. These differences change both the amount transmitted and what continues.

Build a law connecting observable exposure, uptake and the resulting variant. The first result is a defensible expected flow or transition probability, with the unresolved factors retained. It can be qualitative when the next decision needs only the missing condition.

A reliable count of recorded views can settle how many such views the notice received. To establish that a person in the intended group saw it, check what the counter registers, whose views it can include and whether the record or another observation establishes exposure for that group. Do not expand it into a model of competence or use unless the receiving question needs that result.

### DTM.2:2 - Problem

A single “transmission rate” can combine contact, exposure, opportunity, willingness, successful performance and later continuation. It may fit one data series while giving the wrong answer when teaching, permissions, compatibility or access changes.

Adoption and faithful copying also differ. Two practices can have equal uptake and very different future composition because recipients reconstruct or combine what they receive.

### DTM.2:3 - Forces

| Force | Tension |
| --- | --- |
| Few parameters are convenient | A parameter that combines different mechanisms may not survive the proposed change. |
| Contacts supply information | Repetition, independent endorsement and conflicting advice can change its effect. |
| A variant needs a traceable identity | Learning and adaptation may be productive transformations rather than copying errors. |
| Events must be observable | Available records often show publication or access, not performance. |

### DTM.2:4 - Solution

**Define the receiving event, reconstruct the path to it, then compose uptake with the resulting variant.**

#### DTM.2:4.1 - Name the event to be predicted

Choose an event that answers the work question: first trial, successful execution under named conditions, continued use over an interval, or ability to teach another participant. Distinguish these when one may occur without the next.

Specify who can undergo the event and the opportunity over which its probability or rate is measured. For a weekly adoption count, identify the groups not already using the practice and what counts as a first use during that week. For a transition between two working methods, identify both starting and receiving states.

Return to DTM.1 if “the variant” sometimes means the description and sometimes the performed method. MMP.7 and MMP.16 help model what records actually reveal and choose observations that distinguish competing event definitions.

#### DTM.2:4.2 - Recover exposure and the conditions of uptake

Trace how a recipient encounters an actionable variant. A contact matters only through what it makes available. Identify any condition whose absence prevents the receiving event: a needed capability, usable tool, compatible interface, time or authority, for example.

For one period let E be relevant exposure, G the required opportunity or support and U the uptake event through this route. If U requires both and P(E∩G) = 0, then P(U) = 0. Otherwise, when U requires both, use the chain rule

~~~text
P(U) = P(E) × P(G | E) × P(U | E,G).
~~~

Each factor refers to the recipients reaching that step. If independent invention or another channel can produce the same first use, count that use once. Distinguish exclusive paths, including joint contributions, or estimate the probability of their union.

A brief account such as “the group saw the method but cannot run the required tool” may finish this step. Estimate numerical terms only when they change the next use.

#### DTM.2:4.3 - Choose a contact law that matches the mechanism

Track those who have yet to adopt. If, in each of n periods, a recipient’s probability of uptake conditional on no earlier uptake is p, allowing for missed opportunities, the chance of still having no uptake is multiplied by 1−p each time. Uptake by period n has probability 1−(1−p)^n. One sufficient model is n independent opportunities, each of which would lead to uptake with probability p if the recipient had yet to adopt. A rate among those who attend can miss absences and exits.

When uptake needs reinforcement, use the relevant history: distinct supporting neighbours, repeated successful demonstrations, trust, resource availability or a shared commitment. Give repeated and independent sources the effects supported by the case. Repetition may cease to add information, and another contact can discourage uptake.

For a threshold, group the possible histories by whether they reach it. To predict uptake, average the conditional chances of uptake over the distribution of histories. For discrete histories, add the probability of each mutually exclusive history multiplied by its conditional chance of uptake. To predict only whether the threshold is reached, use the probability of the qualifying group. For a fixed number of independent yes-or-no opportunities with equal probability, all sequences with the same count have equal probability. Multiply the probability of one such sequence by the number of ways to place its successes.

For an eligible recipient, the first-use hazard h gives probability approximately hΔt in a short interval Δt. At constant h with no other exit this gives 1−exp(−hΔt). A competing exit shortens the opportunity. With only uptake and one competing exit, constant hazards h and d per unit time and h+d positive, the probability of uptake by t is the probability of leaving eligibility times the share leaving through uptake, `(1−exp(−(h+d)t)) h/(h+d)`.

To construct the population flow, count the eligible recipients once. In an illustrative fixed population of N participants, with fraction f already using the variant, homogeneous mixing may support an eligible recipient's hazard h=βf. Then:

~~~text
eligible recipients S = N(1−f)
new-uptake flow J = S h = N(1−f)βf          [events per unit time]
flow of population share j = J/N = βf(1−f) [share per unit time].
~~~

For example, if an eligible recipient encounters others at instantaneous rate c, a fraction f of those encounters are with users and the chance of uptake on such an encounter is q, the resulting uptake hazard is c f q. Here β = c q. The factor 1−f belongs to the eligible population, not again inside its per-recipient hazard. This is one two-state construction, not a universal law. Network, institutional or broadcast exposure may require recipient-specific hazards; sum those over the actual eligible set. New participants, departures and return to eligibility require their own transitions.

If competing variants or mechanisms could explain the same uptake, compare their predictions under the proposed change. Keep the rivals and any conclusion they support in common. If distinguishing them matters, use MMP.16 to check what existing records settle and which further observation, if any, could resolve the question. A fitted contact coefficient does not establish the missing mechanism.

#### DTM.2:4.4 - Describe what the recipient obtains

After determining uptake, specify whether the recipient preserves, reconstructs or combines variants. Compare what reached the recipient with what they took up or could reconstruct on the assumptions of the model. For the proposed procedures, derive the moves each allows from the same starting material. A move permitted by only one shows a difference. Where continuation depends on who chooses or teaches a step, follow what reached each participant before that choice. Could the recipient select the step on fresh work with the help that will remain, or only carry out a selection supplied this time? Use that distinction when deciding which variant to count (§4.1). For a claim about actual use, look for evidence of such a choice in the work. A move both allow can leave attribution open. Consider a new task only if it could settle a worthwhile remaining question. Check what the instructions or a helper supplied before attributing a revision to the learner. State which source, circumstances of reception and event your account of the change covers.

For discrete alternatives let K(i|j) be the probability that uptake from source variant j yields recipient variant i. Include an unclassified outcome whenever it is possible, or restrict both K and the incoming flows to classified uptake. Each source column sums to one. With accepted flows, failure before uptake has already reduced those flows. Include refusal in K only if starting instead from encounters before acceptance.

Use the source mix among accepted events. The source population alone need not have that mix (§5.1). Before forecasting a change, check who would now take up each source variant and with what help. If groups reconstruct it differently, divide the accepted events into groups so each event counts once. For each source and group multiply the expected number of accepted events by the chance that such an event gives the receiving variant under the new conditions. Use the chance over accepted events, so occasions with more events count for more. Skip combinations with zero expected count. Add the products. This gives the expected number of receptions of that variant. Retain an old chance only with grounds for its use there. For a group previously absent, try the full range of plausible responses before deciding whether you need a new estimate. Let j identify the source variant or combination and, when needed, the recipient group. With expected accepted flows a_j and each uptake counted once, the expected receiving flow is:

~~~text
b_i = Σ_j K(i|j) a_j.
~~~

This does not require copying fidelity or a fixed biological analogue. A revised procedure may be a useful result. When several sources jointly produce one method, replace the single-source column with a rule conditional on that combination. An unchanged title does not demonstrate an unchanged method.

#### DTM.2:4.5 - Connect observation and further transmission

Trace a recorded view or attempt to what triggered the entry. Check who could have made it, whether retries create more entries and which attempts could go unrecorded. State which records support each count or estimate. A download can identify access, a trial can identify attempted execution, and an independently checked result can support a performance claim. None automatically supplies the next event.

If uptake changes the recipient's ability or incentive to transmit, hand that dependence to DTM.3. If recipients stop using the variant, represent that transition separately from failure to adopt. The output is the event account plus the resulting law and its source of uncertainty; it is not a requirement to estimate every possible parameter.

Stop when the law supports the intended comparison. Return to the event path if a proposed intervention changes a factor that the current rate had combined with others.

### DTM.2:5 - Archetypal Grounding

#### DTM.2:5.1 - Transmission can reconstruct the practice

Suppose 100 eligible groups face a modeled one-period uptake probability of 0.3. Count one source per first use. Given uptake, suppose the source uses A with probability 0.6 and B with probability 0.4. We expect 30 first uses in all, 18 from A sources and 12 from B sources.

Among first uses from A, suppose the recipient retains A with probability 0.9. Among first uses from B, the probability of producing A is 0.2. The other outcomes yield B. The receiving flows are:

~~~text
A: 0.9 × 18 + 0.2 × 12 = 18.6
B: 0.1 × 18 + 0.8 × 12 = 11.4.
~~~

These are expected counts, not fractions of a particular person. Thirty uptakes do not mean thirty faithful copies. If accepted encounters favour one source differently, use their composition rather than the source population's composition.

Tool access may change uptake. Teaching the operation that distinguishes A from B may change K, the probabilities of reconstructing either variant. Check the two effects separately.

#### DTM.2:5.2 - Reinforcement is a different law

In a constructed three-neighbour case, each neighbour independently provides a relevant endorsement with probability 0.4. If one endorsement is sufficient, the chance of reaching that threshold is 1−0.6³=0.784. If two are required, it is 3×0.4²×0.6+0.4³=0.352.

Both numbers concern the specified endorsement condition, not actual adoption. A recipient may still lack resources or choose not to proceed. Without independence the three individual probabilities alone no longer justify the binomial calculation. Use the probabilities of the joint histories (§4.3). Three repetitions from one source need not be independent endorsements.

The useful result is a choice between mechanisms to investigate, rather than adjusting one transmission coefficient until both stories appear to fit.

#### DTM.2:5.3 - A demonstration reaches learners without supplying coordination

A dance workshop distributes a turn demonstration. A view count records what the platform calls a view. It can measure exposure among these learners if its coverage and counting rule support that interpretation. A learner's attempt, successful execution with a cue, uncued execution and later teaching provide different events.

If learners miss the coordination, more views may leave performance unchanged. Use HCD and the movement method to arrange practice and feedback. Assess the change in the selected task, keeping the help available explicit. Distinguish difficulty performing the turn from unwillingness to try.

#### DTM.2:5.4 - A recipient hazard becomes a population flow

Suppose N=100, f=0.2 and β=0.5 per week. There are 80 eligible recipients, each with current hazard 0.1 per week. The instantaneous new-uptake flow is therefore 8 events per week, or 0.08 of the population per week.

If the total expected flow stays close to 8 first uptakes per week over 0.1 week, expect about 0.8 in that interval. With constant uptake hazard and no other exit during that interval, it is 80[1−exp(−0.01)], approximately 0.796. Counting the remaining fraction again would incorrectly reduce the instantaneous flow to 6.4 events per week. If uptake materially changes f during the interval, evolve the changing state rather than holding its initial hazard fixed.

### DTM.2:6 - Bias-Annotation

A convenient event can displace the intended result: copied prompts and watched demonstrations are easier to count than retained competence. Preserve the receiving event even when its measurement is harder.

Do not treat every reconstruction as decay. Compare what the new variant enables before assigning a copying-error interpretation.

### DTM.2:7 - Conformance Checklist

- The predicted event, eligible population and interval are stated.
- Exposure, opportunity and uptake remain separable where an intervention can change them differently.
- Multiplicative factors have appropriate conditional meanings; contact independence is not silently assumed.
- The resulting variant is linked to accepted source flows, including reconstruction or combination when relevant.
- Observed records are connected to the events they actually establish.
- The output states the conditions under which the law can be reused and what change requires reconstruction.

### DTM.2:8 - Common Anti-Patterns and How to Avoid Them

**One click equals adoption.** Select the receiving event before choosing a convenient record.

**Every repetition is an independent trial.** Recover the source and history of the encounters.

**Uptake means copying.** Add the resulting-variant rule after uptake; do not hide it inside a contact count.

**A fitted rate explains the mechanism.** Trace the events behind the rate. Could different chances of reaching each step give the same total (§4.2)? Keep accounts that predict different effects of the proposed change.

### DTM.2:9 - Consequences

The model can distinguish increasing access from enabling performance or changing what is learned. It also shows when an intervention cannot affect the bottleneck it claims to address. More event distinctions require evidence; keep only those that alter the receiving comparison.

### DTM.2:10 - Rationale

A law of transmission connects a source opportunity to a recipient change. Exposing that construction makes it possible to revise the appropriate factor when conditions change. Composing uptake with reconstruction preserves the possibility of cultural development instead of reducing it to faithful replication.

### DTM.2:11 - SoTA-Echoing

[Centola, *The spread of behavior in an online social network experiment* (2010)](https://pubmed.ncbi.nlm.nih.gov/20813952/) is a historical experimental counterexample to universally treating social adoption as independent simple contagion. It motivates the reinforcement branch, not a universal threshold or the illustrative numbers above.

[Zilio et al., *Co-circulation and co-infection: parasite interactions across scales* (2026)](https://doi.org/10.1016/j.tree.2025.12.002) distinguish contacts, transmission and establishment and examine their coupling. The method transfers that separation of events; it does not transfer biological event probabilities into cultural practice.

C.36 supplies creation, transmission, reconstruction and selection as distinct cultural relations. MMP.7/.16 supply the observation-model work. The contribution here is to construct the subject-specific event path and compose uptake with the resulting variant, using those providers.

### DTM.2:12 - Relations

- **DTM.1** identifies the continuing variant and affected participants.
- **DTM.3** connects the adopted practice with changes in participants and further spread.
- **DTM.4** analyzes the resulting dynamic regimes.
- **DTM.6** handles interaction that changes exposure, uptake or persistence.
- **C.36**, **MMP.7/.16** and the applicable learning methods retain their distinct cultural, measurement and capability contributions.

### DTM.2:End
