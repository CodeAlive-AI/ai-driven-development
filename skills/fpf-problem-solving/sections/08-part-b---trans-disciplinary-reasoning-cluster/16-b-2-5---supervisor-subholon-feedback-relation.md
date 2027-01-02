## B.2.5 - Supervisor-Subholon Feedback Relation

> **Type:** Part B holonic construction pattern
> **Status:** Stable
> **Normativity:** Normative unless a section is marked informative

### B.2.5:0 - Use This When

Use this pattern to describe two-sided feedback between one supervising acting system and one or more supervised holons, or to specify that coupling in a proposed control arrangement. If the supervision is conditioned by a local system-role kind or assignment, recover that classification and assignment separately.

What do you need to establish about a specified exchange, supervision of each member, control of an organized whole or a policy to be designed? Select the participants, scope and interval that matter for that question. For a proposed arrangement, work back from the times when a response could still help (§4.4).

**Where did the report first make a difference?** Begin with the proposed work. A forecast of its consequences can already change the plan ([C.43 §4.1.1](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality)). For that return inside the planner alone use C.43. For supervision, follow an observation into the choice and the response back. Whose state was reported? Did the response reach that same holon? Which rule connected them on that occasion? For a claim about every member, apply §4 to each.

**What goes wrong if missed.** A control diagram, policy note, dashboard, publication channel, or supervisor word starts carrying part-whole, agency, safety, assurance, timing, gate, or architecture claims that belong elsewhere.

**What this buys.** To establish feedback or locate a break, trace an observation into the supervisor’s choice and the resulting influence back to the observed holon. For a proposed policy, check which situations the supervisor must distinguish in time to act (§4.4). Each observation, influence and coupling needs its own grounds.

**Not this pattern when.**

- If the question is a control-structure view, use `C.30.LCA`.
- If the question is architecture or selected structure, use `C.30`, `A.22`, and `C.30.ASV`.
- If the question is reusable dynamics, timing, rate, or temporal validity, use `A.3.3` and `C.27`.
- If the question is causal use, use `C.28`.
- If the question is evidence, provenance, assurance, or a gate decision, use `A.10`, `G.6`, `B.3`, or `A.21` respectively. Use `A.20` for its internal-constraint test in a transformation-flow structure; other constraint claims need their pattern.
- If module or interface wording hides the claim, use `A.6.M` to recover it; use the pattern for an already precise allocation or commitment claim.
- If the question is whole reidentification, use `B.2`.

### B.2.5:1 - Problem Frame

A supervisor-subholon feedback claim states observation or reporting, returned influence and their coupling for named participants in one use. It is a conjunction under A.6.RCD, expressed in a C.2.1 assertion. Each base relation retains its participants, applicability and identity rule. A system-role kind or assignment may qualify the acting system when independently established.

Use B.2.5 for this compound description. A broader architecture, MHT, Work or evidence account may use it while retaining the rules for those additional claims.

### B.2.5:2 - Problem

Keep three structures distinct:

1. **Part-whole structure.** Which holons are parts of which wholes.
2. **Supervisor-subholon feedback relation.** Which admitted system supervises, what it observes, and what influence or constraint returns; add its system-role kind and assignment only when separately current.
3. **Description or representation structure.** Which diagram, dashboard, report, model, publication, or control-view description represents the relation.

When these are confused, a functional layer is treated as a physical part, a publication is treated as an acting system, a feedback arrow is taken as evidence that an observation altered an actual decision in this episode, or a supervisor label is treated as a gate or assurance result.

### B.2.5:3 - Forces

| Force | Tension |
| --- | --- |
| Recognizable feedback language vs kind precision | Engineers use feedback, control, supervision, and regulation language naturally; FPF needs the relation and neighboring claim kinds named. |
| Relation vs view | A supervisor-subholon relation may appear inside a control-structure view, but the view and relation are different objects. |
| Acting system vs episteme | A theory, model, standard, dashboard, or report used as a claim-bearing episteme remains distinct from the System that revises or uses it. |
| Closure vs stronger claims | A two-sided feedback relation can supply input to stability or assurance work, but does not certify those claims. |
| Medium visibility vs perfect communication | The relation needs observation or report and influence or constraint sides, including publication or medium limits when current. |

### B.2.5:4 - Solution

For a claim about actual supervision, identify who or what was observed and who or what received the coupled influence. A controller may use a joint condition to act on a whole. A local observation may instead govern an action on one part. For a claim that holds separately for several holons, state it for the required members and interval. One account applying throughout that scope can support all the pairs. State the result in a C.2.1 episteme using A.6.RCD's compound-claim branch. A further use may call for a separately reidentifiable occurrence under :4.1.

**Can supervision already be at work during planning?** Trace what the supervisor learned from a participant’s proposal. It can disclose an intention, a request or an existing commitment. Identify what was reported and what was only predicted. Follow the forecast into the choice of what to approve, change or hold open. Which influence reached that same participant? A revised limit can govern the participant’s commitments before execution starts.

The forecast can lead the planner to revise the proposal without anything yet reaching the participant. Conversely, a new instruction can reach the participant on a fixed schedule independently of the report. To establish supervision during planning, connect both directions by the rule below. To establish performance later, recover what the participant actually did. Use [C.41.OF §4.1](../09-part-c---kernel-extension-specifications/141-c-41-of---fit-a-checklist-to-its-occasion-of-use.md#c41of41---locate-an-occasion-that-can-change-the-work) to place the reports where they can affect the work.

For a nonempty set H and each h in H, recover three propositions under their domain definitions:

1. **Observation:** which state of h is observed or reported to the controller, through which obtaining observation, report, publication or source relation.
2. **Return:** which influence from the controller reaches h, under the applicable command, constraint, objective, mode or Work predicate. Check that the return predicate can hold of that kind of holon. For an episteme, identify what the intervention governed and check the episteme’s identity under C.2.1. A constraint on its users, a change to its carrier and a revision yielding a different episteme each need their own account (§5.2).
3. **Coupling:** which rule applies to this observation and return, and which facts establish that this return depends on that observation under the rule.

The compound claim is true exactly when all three propositions hold for every member of H under common applicability: the named use, participants, scope and temporal qualification. This is logical conjunction of those propositions, not a combination of probability scores or assurance results.

Recover each definition and its applicable edition when the claim relies on it. A local use needs no separately published conjunction rule.

An optional note can retain the needed details:

```text
SupervisorSubholonFeedbackClaim@Context:  // claim-bearing episteme, not U.Relation
  supervisingActingSystemRef: U.EntityRef resolving to one admitted U.System
  supervisedHolonRefs: FinSet(U.HolonRef)  // nonempty
  useAndTemporalQualification:
  pairClaims:  // one for every supervised holon
    supervisedHolonRef:
    observationClaimAndBaseRelationRefs:
    returnedInfluenceClaimAndBaseRelationRefs:
    applicableCouplingRuleAndEdition:
    couplingFacts:
  supervisorSystemRoleKindRef?:
  supervisorSystemRoleAssignmentRef?:
  evidenceRefs?:
  strongerClaimPatternRefs?:
```

Observation and influence references keep their kinds; a report episteme, a signal occurrence and a source-use relation are not interchangeable occupants of one relation position.

Evidence supports the assertion under A.10; its adequacy and the obtaining of the base facts remain separate questions. A local system-role kind and assignment are added only when they independently obtain and affect this use.

#### B.2.5:4.1 - Establish and qualify the conjunction

Trace the observation into the choice made under the applicable rule and the resulting influence to its recipient. An observation can enter the choice even when another reading in the same range would yield the same action. A matching schedule and a copy of the observation show no such use by themselves. A record that identifies the actual input, executed rule and delivered result can settle the question directly. For one-way reporting, retain the established observation.

**Did a refusal change the next attempt?** Recover what the supervisor learned about the previous attempt, which restriction it returned or lifted and where that intervention took effect. To explain the next proposal, compare it with what the generator would have offered under the previous rule in the same conditions. Use a retained rule and inputs or a justified reconstruction. A fresh run can show what happens now while leaving the cause of the earlier choice open. If its inputs also changed, follow that change back to its source (B.1.5.EW:4.3). A command received after that choice may still matter to the next one. An unchanged proposal may conceal a change in which alternatives the generator can offer. Use C.43:4.1.1 for the control explanation and C.28 to attribute an effect.

A confirmed failure of a condition required by the claim, such as a return to a named supervised holon, rules out that claim for the stated interval. When the answer depends on an unspecified coupling rule, identify the missing rule. If a required fact is undecided, first ask whether the exchanges could all have taken place together under the rule. Match the observations and returns to their possible recipients, allowing only the sharing and timing the arrangement permits. If at least one history fits the evidence and every such history has a break somewhere, uninterrupted feedback is ruled out. To locate the break, or if the verdict still depends on the missing fact, identify what information would settle that further question. Check the rule’s requirement for a nonempty supervised set before an affirmative assertion. For a claim covering every required occasion, a single established break settles the negative answer even if the evidence for another occasion is missing. To infer a break from a missing record, establish that the exchange would have left a trace still available to you.

Keep the base occurrences and their extent and continuity rules. A communication break can make an interval-qualified feedback assertion fail without ending a supervisor assignment. Reconnection requires current observation, return and coupling facts.

Apply a changed policy to the affected interval; adding a holon extends the asserted set only after its pair is supported. A common rule and evidence covering every required member may supply those grounds together. To establish feedback on a particular part, show how the observation represents a relevant state of that part and how the coupled return reached it. For a question about receipt alone, confirmed delivery to every member can establish that one member received the message even when its state was never observed. When information concerns an earlier state, identify the continuing recipient under its own identity rule. If the action reached only a successor, preserve what you know about the transfer. It cannot establish a return to the original participant.

Reopen the dedicated relation-kind alternative only when a receiving use needs to identify a feedback occurrence independently across changes. That alternative must supply its obtaining, extent and continuity rules, including interruptions, under A.6.RCD and A.6.REL. A useful compound description can stop here.

#### B.2.5:4.2 - Part-Whole Boundary

Supervision and parthood are different relations. The supervising System can act from outside the supervised holon. Use `A.1` for holon recognition, `A.14` for parthood and `B.1` or `C.13` for construction.

#### B.2.5:4.3 - Acting-System Boundary

The supervising participant is an admitted acting system. When local classification matters, A.2 supplies the supervisor system-role kind and A.2.1 supplies the obtaining assignment. Distinguish that system from an episteme it uses, such as a policy or report. A Method can structure the work. Use `A.12` for the acting side, `A.3.4` for transformation and `A.15.1` for Work.

#### B.2.5:4.4 - What the Control View Shows and How to Design Both Directions of Feedback

When feedback is drawn as planner, controller, observer, plant and supervisor structure, B.2.5 states the compound claim and `C.30.LCA` governs the control-structure view. The view can cite both the assertion and the independently obtaining base relations. Its arrows alone establish neither their obtaining nor the coupling.

**Design both directions together.** Start with the time by which the response must take effect. Work back through delivery and action to a decision that can still secure the result. If the effect must precede the limit, allow for that strict deadline even when there is no last possible decision (C.43.CT §4.5). Which commitments could close that opportunity while the work is still being planned? [Work back through the delays](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c43451---coordinate-recurring-work-and-separately-timed-actions) from that point, then follow what each participant could know and do in time.

Group the situations by what the supervisor can tell when a response is due. Include a missing or late report wherever possible and use the other evidence then available. What would have to change in each situation to secure the result? Work back from that change to what the supervisor can adjust or ask someone else to do. Trace the effect of each proposed response. Can those who must act bring about that change in time with the means and authority they have? For a promised proportion or chance of success, test one policy against that promise across the cases it covers, including any guarantees to individuals ([B.1.2 §4.3](03-b-1-2---coordinate-decisions-about-system-aggregation-and-de.md#b1243---make-interface-choices-about-crossing-relations)). For a guarantee in every case, retain only responses that secure the result throughout the group. A bound on their effects can settle this without enumerating situations. For a guarantee in every case, one situation with no successful response even when identified rules out the arrangement. For a proportion or probability, bound success by the share or probability of the remaining situations after excluding all such failures from possible successes. If that bound falls short, change the means, timing or authority, or revise the promise.

If every case requires success and each admits a response but the group has none in common, take a response that works in one case. Compare it with a case in the group where that response fails. Follow the same response in both cases. Where the effects first differ, compare what reaches each participant and what they can do with it. If the effects match, check what counts as success in each case. Look for a sign of that difference in the work and for someone who could report it. If it cannot be observed in time, try another sign, another response or a change to the arrangement. Allow for reporting time and check which failures each possible report would exclude. Try the resulting distinctions on every group the revised report can leave open. A decision about the whole may need only a total. Directing a particular member may require knowing which contribution is missing. Use [C.32.LCA §4.4](../09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) when evidence or decisions are divided, and C.40:4.2.4 when several findings could trigger the same revision to a selection rule.

Check that one policy can supply suitable responses across the groups, including any preparation or authority they must share. For repeated choices include the effect of the response on subsequent reports ([C.43 §4.3](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions)). Specify the participants, observation, return and coupling for the required uses. This conditional result can complete a design commission. An assertion about an actual interval still uses :4.1.

#### B.2.5:4.5 - Neighboring Claim Boundary

B.2.5 does not certify stability, safety, assurance, evidence sufficiency, causal validity, gate passage, rate adequacy, or mathematical adequacy.

Use:

- `A.3.3` for reusable dynamics or state-evolution claims;
- `C.27` for temporal and rate adequacy;
- `C.28` for causal-use claims;
- `A.10` and `G.6` for evidence and provenance;
- `B.3` for assurance;
- `A.20` for its internal-constraint test in a transformation-flow structure and `A.21` for gate decisions;
- `C.29` for a remaining mathematical representation, correspondence, transfer or reliance question.

### B.2.5:5 - Archetypal Grounding (Worked Cases)

#### B.2.5:5.1 - Robotic Swarm

A fleet controller C supervises drone d1. In this illustrative protocol R1, each control tick requires a same-tick range report received by C and a returned command received by d1. The command is generated from that report: reduce speed when the reported obstacle distance is below 2 m; otherwise maintain speed. These protocol predicates govern reporting, command delivery and their coupling for this case; they do not establish sensor accuracy or safety.

| Case facts under R1 | Compound result |
| --- | --- |
| At tick 10, C receives d1's 1.2 m report, generates `reduce speed` from it under R1, and d1 receives that command. | All three conjuncts hold for {d1} at tick 10. |
| At tick 11, C receives telemetry, but the only delivered command is an unrelated scheduled broadcast. | The scheduled broadcast, as a command generated independently of d1’s report, cannot count as the coupled return that R1 requires. |
| At tick 12, the report arrives but the complete tick trace shows no returned command. | The return conjunct fails. Reporting remains an independently supported fact. |
| At tick 13, the link breaks and the complete trace shows no same-tick report or return. | The claim covering every tick 10–13 fails under R1. A supervisor assignment may still continue under its rule. |
| At tick 14, the link reconnects and a new report, R1-based command and delivery are established. | The tick-14 claim is supported from those new facts; the earlier interval does not become uninterrupted. |

If the tick-13 trace is unavailable and the remaining evidence permits both a complete exchange under R1 and a failure at that tick, feedback at tick 13 remains unresolved. The complete trace at tick 12 still refutes uninterrupted feedback throughout ticks 10–13. The wider and narrower questions can therefore have different answers from the same records.

If R1 changes to R2, use R2's coupling test for the new interval. Adding d2 requires d2's report, return and coupling facts before asserting feedback for {d1,d2}.

A C.30.LCA description consumes the report and command relation references plus the compound assertion. It need not invent a single feedback occurrence to draw the supported connection. Claims about convergence, delay tolerance, disturbance damping, evidence, assurance or safety use their subject patterns.

#### B.2.5:5.2 - Scientific Theory Revision

Research groups publish findings. A community can examine an anomaly and retain its theory. Comparing editions can establish what changed. To credit a revision, identify who made or adopted it.

For feedback on a theory, which finding prompted which intervention? Check that the observation and the return concern the same independently identified holon. A changed ClaimGraph can give a different episteme (B.2.3). A finding about the first and a change confined to the second would not suffice. A report to a research group may instead change the group's next experiment. In that case test the claim about the group. Retain the established review or source use even if the return remains unknown.

For publication channels, journals, datasets, reports, and review records, keep each object's identity distinct from its publication or source-use relation; recover content, form, representation, or carrier only when the case depends on that distinction.

#### B.2.5:5.3 - Product Platform Policy

A product platform can constrain component teams through interface rules and release gates. For example, a release coordinator may change the shared release window in response to the total backlog. The total can support that common decision even when the same total arises from backlogs at different teams. To choose which team can release its own change, the coordinator may instead need its outstanding checks.

Suppose the coordinator receives a report about a platform's test generation service. A required boundary test is missing from the service's output. Under the platform policy a missing test calls for reopening its class of inputs. The coordinator acts on the finding and the service receives that instruction. This establishes the exchange for the service. To credit a repair, check which filter the service applied and what reached the next test run. Had the coordinator only delayed the release without any return to the service, the finding could still have mattered to the platform.

Work alignment uses `A.15`; a separate work-authority claim needs its pattern; use the lookup in `A.15.4:3.5` when the required permission or authority claim is unclear.

Gate passage uses `A.21`; `A.6.M` restores interface wording before the commitment claim returns to its pattern; architecture view uses `C.30.LCA` when the control structure is described.

### B.2.5:5.4 - Bias-Annotation

| Bias | Correction |
| --- | --- |
| Supervisor relation mistaken for parthood or containing-whole identity | The supervisor relation is not a parthood claim; `A.1` governs holon recognition, `A.14` the mereological claim, and `B.1` or `C.13` the applicable construction account. |
| Feedback-as-proof bias | A closed feedback relation may supply input to separate stability, safety, assurance, or timing work, but does not certify those claims. |
| Description-as-relation bias | A diagram, dashboard, report, or control-view description does not establish the in-life feedback relation by itself. |
| Episteme-agency bias | Only an independently recognized Holon fills a supervised reference. A theory, standard, model, dashboard, or publication may instead be used on the source side under its kind and relation; the supervising acting system must be named, and any system-role assignment is separate. |

### B.2.5:6 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-B2.5-1` | Identify the supervised holon or holons and the supervising acting system at the scope the receiving use requires. A design states the conditions on which the proposed policy would provide feedback. Add a local supervisor system-role kind and assignment when applicable. |
| `CC-B2.5-2` | For an actual feedback claim, identify the observation and returned influence, the rule used and the grounds for their coupling over the stated participants and interval. For a proposed policy, explain how the available observation permits the required choice and how the return could reach its recipient in time. |
| `CC-B2.5-3` | The assertion is the conjunction of observation, return and coupling for every member of a nonempty supervised set. It introduces no fused U.Relation occurrence. Use the applicable mathematics for a loop; C.29 addresses a remaining representation, correspondence, transfer or reliance question. |
| `CC-B2.5-4` | Observation and influence references retain their kinds; a report episteme, signal occurrence, and source-use relation are not interchangeable. |
| `CC-B2.5-5` | Parthood, control-structure view, base publication and source-use relations, and the compound feedback assertion are kept separate. Each base occurrence keeps its identity and extent rules. |
| `CC-B2.5-6` | Stability, safety, timing, causal, evidence, assurance, gate, and mathematical-lens claims use the patterns that define or test them. |
| `CC-B2.5-7` | Episteme examples name the acting systems that perform review, revision, publication, or use. |

### B.2.5:7 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Unspecified supervision | The team is said to have received feedback. | Name the supervisor, the observed holon, the medium and the coupled return. Check their scope under §4. |
| Functional layer as component | A diagram places planning above tracking and the groupings are taken to be two physical parts of the installation. | Identify the responsibilities actually assigned or those proposed by the designer. Establish which devices perform them; one device can perform both. A grouping made for the analysis has its own stated purpose. Use `C.30.LCA` for the structural view. |
| Perfect communication | State access is assumed instant, complete, or lossless. | Check the limits of the medium or publication. Could the same information arrive too late to choose a response? For design, group situations by what the supervisor could still tell in time (§4.4). Use `C.27`, `A.3.3` or the evidence-use patterns for timing and information claims. |
| Episteme acts | A claim-bearing episteme is assigned sensing, judging, planning, or adaptation that a system performs. | Name the acting System and distinguish it from the episteme it uses. If the account asserts a dated Work, recover the acting System through A.13 and let A.15.1 independently admit that Work. Add F.6 only when the account consumes precise assignment-bound attribution through the obtaining A.13 assignment; F.6 identifies neither assignment nor performer; missing or failed attribution alone leaves independently admitted Work intact. If the same finding invalidates an A.13 or A.15.1 premise used for admission, recheck that premise and the conclusions that depend on it. A short sentence may omit an unused assignment identifier. Name the Method or review practice structuring the Work when relevant, and any publication or source-use relation. This Work rule does not make assignment or system-role classification a condition of the feedback claim itself. |
| Relation certifies safety | The feedback relation is treated as evidence, assurance, gate, or safety result. | Keep the relation and use the pattern for the stronger claim. |

A signed as-built diagram may be evidence of a particular connection. An operator following a displayed diagram, or a controller interpreting an executable configuration, may use that representation in actual control. For the actual exchange use :4.1 with the applicable edition of the rule. To attribute a change to supervision, check how the returned influence could have produced it and what else might account for it (C.28). For example, to report a speed reduction, compare the measured speeds across the command interval. To attribute the reduction to the supervisor when a local limiter could have produced it, inspect the drive’s source selection and the response to the command it accepted.

### B.2.5:8 - Consequences

The observation and command channels may remain available throughout a period in which the coupling fails. Testing them together can locate the break. The cost is recovering what was actually used, by whom and when. Stronger conclusions such as stability require further work.

### B.2.5:9 - Rationale

The compound assertion supplies the description use. A reusable feedback predicate or a dedicated relation kind is a further choice under A.6.RCD when a receiver needs it and the additional semantics are available. A mathematical loop remains a separately selected lens or structure.

### B.2.5:10 - SoTA-Echoing — establish the feedback claimed for this interval

**Practice question.** When does a control diagram suffice, and what more establishes feedback during a specified interval?

[Åström and Murray's Feedback Systems, Chapter 1 summary](https://fbswiki.org/wiki/index.php/Introduction) supplies the selected control-theoretic line: feedback involves reciprocal influence, and sensing, computation and actuation form the basic control loop. The source treats stability and useful closed-loop behavior as further design questions.

**Adapt** reciprocal influence into the three propositions in §4, retaining each domain's coupling rule. This supports a descriptive assertion, not an import of continuous-time dynamics into organizational or episteme examples.

The [STPA Handbook, MIT-STAMP-001, March 2018, Chapter 2, pp. 22–25 and 45–48](https://psas.scripts.mit.edu/home/get_file.php?name=STPA_Handbook.pdf) supplies the control-structure comparator and failure analysis. It distinguishes a functional structure of possible information flow from physical structure, and examines missing, delayed or incorrectly used feedback.

**Adopt** those distinctions for §4.4. A functional description can settle a design question. To establish actual feedback, trace what was observed, which rule used it and whether the resulting influence reached the same participant (§4.1, `CC-B2.5-2–3`). A scheduled response can look right even if it ignored the observation. One established break refutes uninterrupted feedback even when the evidence leaves another occasion open (§5.1).

Use a dynamics model or STPA analysis for the further questions that call for one. The exchange alone cannot certify safety.

Reopen when the coupling rule, interval or member set changes, or a receiving use needs to reidentify one feedback occurrence across interruptions. These sources do not supply that new occurrence's identity rule or establish the FPF Holon classification of an organizational example.

### B.2.5:11 - Relations

- **Builds on:** `A.6.RCD` for the compound claim and `C.2.1` for its assertion; `A.1`, `A.2.1`, `A.12`, `A.3.4`, `A.15.1`, `B.1`, `A.14`, and `C.13`.
- **Coordinates with:** `B.2` when feedback facts leave a whole-reidentification question; evidence separately supports or challenges the claims about those facts.
- **Coordinates with:** `C.30.LCA` for control-structure view, `A.3.3` for dynamics, `C.27` for temporal and rate adequacy, `C.28` for causal use, `A.10` and `G.6` for evidence, `B.3` for assurance, `A.20` for its internal-constraint test in a transformation-flow structure, `A.21` for gate decisions, `A.6.M` for module-interface wording, and `C.29` for mathematical-lens use.
- **Uses:** `B.2.P` when emergence or MHT wording hides the claim kind, including feedback or supervision invoked as an emergence claim. Ordinary feedback wording follows F.19/E.10 restoration and its subject pattern.

### B.2.5:End
