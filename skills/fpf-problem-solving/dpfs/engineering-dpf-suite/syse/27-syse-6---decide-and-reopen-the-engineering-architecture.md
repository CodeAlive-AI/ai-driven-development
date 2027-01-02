## SYSE.6 - Decide and Reopen the Engineering Architecture

> **Status:** Stable

### SYSE.6:0 - Use This When

Use this pattern when an engineering project has several architecture candidates, yet local design choices are
accumulating without one recoverable decision about the project-shaping structures of the engineered System.
Use it also when an earlier architecture decision appears in a record, but changed conditions—for
example, use, integration, configuration, evidence, or operation—may have made its accepted losses and open
refinements stale.

Seek **one architecture choice for the work now being planned**. State what it fixes and when to reconsider. If none can be justified, identify the conflict or missing grounds and what can proceed independently. Use `C.32.PAD` for the `ArchitectureDecisionRelation@Project` that links the project work, the decision maker and the selected option. For an engineering decision, connect the use to each candidate's functional organization, bearers, interfaces, realization, integration, effects on other Systems and supporting evidence. Identify what later work can rely on and which results it still needs.

**First move.** Identify who needs the architecture decision and which structural commitment depends on it. For a new choice, follow the same task through two proposals. Trace a difference in what others could promise or choose back to the connection, allocation or limit that produces it. For a review, check which changed premise could invalidate the existing choice. If the existing arrangement still meets the governing constraints and preference, explain why it can stand. When authority is required, establish the separate authority relation.

This pattern begins after candidate development and leads to a decision with conditions for reconsideration or identifies what prevents it.
For software proposals named by architectural style, §4.4 explains the mechanisms and trade-offs to recover
before comparison. For decisions about which parts can be chosen independently, see §4.1, step 8. For actions whose combined effects can break a rule, see [§4.4.4](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse6444---which-decisions-must-take-effect-together). [§5.2](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse652---booking-equipment-without-distributing-the-reservation-invariant) follows a choice and a changed premise.
Use `C.32` and `SYSE.5` to develop the candidates, `SYSE.7` to maintain architecture descriptions, `C.32.PAD`
directly when no Systems Engineering specialization changes the choice, and `SYSE.4` to qualify the decision or
identify any basis it lacks. Release approval and evidence that the intended architecture now obtains
remain separate decisions and claims.

#### SYSE.6:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| engineering architecture | The selected structures of an engineered System that shape consequential engineering choices, such as its functional allocation, interfaces, control, or redundancy. For a realized System, `C.30` identifies the `ArchitectureRelation` between that System and each actual selected `U.Structure`. Architecture descriptions state claims about these structures; proposals describe possible future arrangements and the conditions for their realization. |
| architecture candidate | An episteme that proposes selected-structure content, consequences, and conditions for one architecture option. It does not make an architecture relation obtain. |
| engineering project architecture decision relation | The `ArchitectureDecisionRelation@Project` supplied by `C.32.PAD` for an actual engineered System or intended referent and a recoverable composite project `U.Work`. It links the decision subject, candidate basis, selected option, constraints, accepted losses, and reconsideration conditions. The relation does not create the intended System or perform implementation Work. |
| chosen architecture | The structural option selected by the architecture decision, whether retained or intended to be realized. The decision record describes that choice and its constraints. Claims about future realization state what is intended; later observations establish the actual structure. |
| architecture characteristic criterion | One decision-specific criterion row supplied by `C.32.ACS`, with the characteristic, bearer, scale or qualitative frame, use, conditions, protected loss, and guardrail or comparison use needed by the decision. A quality word or metric name is not a criterion row. |
| architecture evaluation result | The result of an eval program under `C.32.ACE`, with its subject, configuration, conditions, parity frame, observations, and limits. It informs a decision; it does not select an option. |
| engineering architecture residual | An unresolved mismatch, loss, unsupported dependency, or omitted consequence tied to selected-structure content, a bearer or affected System, use and operating conditions, and a receiving engineering decision. The tie to that decision distinguishes a residual from an unrelated open task. |
| accepted loss | A disadvantage or unresolved residual that the decision subject knowingly accepts for the declared option, scope, horizon, and protected characteristics. Acceptance does not erase the consequence or establish permission from another decision subject. |
| open refinement | Decision content that leaves named lower-scope or neighboring structure choices undecided while fixing the project-shaping constraints they must satisfy. Interface, evidence, and affected-System claims retain their own Methods and grounds. |
| reopen condition | A stated event or observation—for example, a source or configuration change, characteristic crossing, failed dependency, or changed use—that requires the named decision subject to reconsider the decision. The condition opens reconsideration; the later decision remains a separate occurrence. |

Words such as *architecture*, *style*, *pattern*, *platform*, *modular*, *open*, *integrated*, *distributed*,
*AI-native*, and *evolutionary* are recognition cues until the current claim identifies the selected structures,
criteria, Method, decision relation, or observed change meant.

### SYSE.6:1 - Problem Frame

Engineering architecture decisions coordinate many later choices without deciding every detail. They can fix a
functional allocation, module boundary, interface grammar, placement, control boundary, redundancy principle,
product-family variation policy, evidence boundary, or other selected structure that several realization and
specialist decisions must respect.

The decision sits between possible futures and physical realization. Its grounds may include, for example,
current descriptions, comparisons, estimates, experiments, or specialist returns. Later Work may produce a different actual structure
or expose consequences that were not visible. The architecture decision must close enough choice for current
engineering Work while preserving alternatives and explicit conditions for revision.

### SYSE.6:2 - Problem

Without a bounded architecture decision, local choices become a de facto architecture. Contributors—for
example, component suppliers, software teams, construction specialists, operators, safety specialists, or
providers of supporting Systems—each optimize their own structure. Their decisions can be individually
reasonable and jointly incompatible. Burdens such as interface, placement, configuration, assurance, or
affected-System consequences appear only during integration or operation.

An oversized architecture decision causes the opposite failure. It fixes low-level details without the local
knowledge needed to choose them, substitutes centralized approval for specialist contribution, and makes every
revision look like a whole-project exception. A broad quality catalogue or one score does not solve the problem:
characteristics have different bearers, Scales, conditions, evidence, and protected losses.

A decision record can hide both failures. A completed file can rest on too narrow a basis for comparing the candidates, omit accepted losses, leave
the selected structure unclear or give no observable condition for reconsideration. Engineers can then
preserve documentation instead of maintaining a current engineering choice.

### SYSE.6:3 - Forces

The decision must manage these recurring tensions:

- Current engineering contributors need stable constraints, while architecture knowledge and operating
  conditions continue to change.
- Whole-System coherence requires cross-boundary constraints, while detailed choices need local specialist
  knowledge and room to vary.
- A small characteristic set makes trade-offs visible, while omitted affected Systems or scales can move the
  burden outside the chosen boundary.
- Early estimates are cheaper than realization, while integration and operating evidence are often more
  decision-relevant.
- Architecture moves such as modularity, reuse, distribution, or standardization can reduce one burden while
  increasing others—for example, coordination, evidence, latency, supply, cost, or failure-coupling burdens.
- Current contributors need one selected option as a common decision basis, while rejected or deferred
  alternatives can remain valuable when the environment, technology, or evidence changes.
- AI-assisted synthesis and analysis can widen and criticize alternatives, while authority, accepted loss, and
  the engineering decision require an identified decision subject and adequate grounds.
- A decision that is easy to supersede supports continuing change, while a decision with no stable identity or
  effectivity cannot coordinate implementation and configuration.

### SYSE.6:4 - Solution

Which design choices can the participants still make independently? Try letting each choose within the proposed limits. Can the participants each keep to those limits while the receiving System loses the result? Find what the receiving operation needs from their combined choices. Use that dependency to decide what to settle together and what to leave open. Include structures that determine an effect the project has agreed to protect, even when one participant controls them.

Use `C.32.PAD` to select the structures that will guide the project. Compare what each arrangement would let the participants do, the losses it entails and the evidence needed for this decision. State the limits that later work can rely on, the choices it leaves open and what would justify reopening the decision.

#### SYSE.6:4.1 - Perform the Move

1. **Bind the architecture question.** Name the actual engineered System or intended referent, composite
   project Work, decision subject, deciding Agent, use, configuration or variant, operating envelope, horizon,
   and the later decisions this architecture choice must coordinate. If the intended System does not yet exist,
   keep its referent in claim content as required by `C.32.PAD`. When the decision requires authority, cite the
   independently obtaining direct authority relation with its bearer, scope, basis, applicability, and interval.
   If that relation lacks a governing rule or does not obtain, candidate analysis may continue. Report the
   missing rule or authority relation; do not treat an assignment or record's presence as authorization.
2. **Select the project-shaping structures.** Identify the selected structures whose alternatives can change
   several downstream choices or a protected characteristic. Check the allocation of functions to what performs them,
   the physical arrangement and flows, control and information dependencies, and any dependence on evidence, Methods, Work or organization.
   Name each structure and the relation under discussion; *important*, *cross-cutting*, and *hard to change* are
   prompts, not membership tests.
3. **Prepare candidates for the decision.** Start with a compatible `SYSE.5` account or a qualified direct
   source for functional organizations, candidate bearers, allocations, interfaces, and conflicts. Add
   provider-arrangement constraints from `SYSE.8`, description evidence from `SYSE.7`, specialist results from
   `SYSE.9` and engineering claim assessments from `SYSE.10` where they bear on the choice. For a different subject, configuration or interval, establish what permits carrying the result across. Which conditions of the original qualification hold for the proposed use? What would establish the result beyond those conditions? If a result is missing or incompatible, use a qualified direct source or identify the remaining uncertainty. Which work can safely proceed while it remains open? Retain a candidate on that basis only if the decision maker accepts the stated dependency, its limits and its consequences. Obtain any evidence the decision rule stipulates before making the commitment it governs.
4. **Define the criteria before evaluating.** Try each proposal in the work it would change. Compare any loss with the terms in force. Set aside a proposal that would breach them. For a trade-off the terms leave open, show the responsible parties the gain and the loss together, including who bears each. Establish who can choose and which trade-offs they accept. Use `C.32.ACS` to identify the System bearing each characteristic, how it is measured or judged, the operating conditions and any limit for acceptance or reconsideration. Keep the characteristics separate where the choice depends on their differences. Combine them only under a justified rule that preserves those differences.
5. **Compare coherent candidates when a choice is due.** In a review of a previous decision, first establish whether its grounds cover the changed conditions. An existing comparison that still settles the choice can be retained. If the change reopens the choice, compare the whole proposals. Which consequences could change this choice or what others can rely on?
   How do the physical principle, interfaces and placement affect functioning and failure containment? Which
   dependencies in realization and integration, terms of supply, limits on who may supply each contribution and what they can deliver together, needs for configuration
   continuity, effects on operations, maintenance and other Systems, demands for evidence or costs of change matter here? Use `A.19.CPM`, `C.11`, or another direct
   comparison or choice pattern for the claim being made.
6. **Challenge the apparent preference.** Ask which omitted structure or affected System could reverse the
   preference. Examine the relevant existing analyses and observations under their configuration, conditions,
   and claim limits. Before commissioning further Work, use `C.11.DUA` to compare it with proceeding on the
   present basis, narrowing the commitment, or stopping. Identify a finding that would change the choice. If the architecture would remain preferable across the possible results, check whether any of them would change what later work can rely on. Weigh these possible benefits against the cost and delay. [§5](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse65---archetypal-grounding) shows why a proposed test can matter to one decision but not another.
   Check which evidence the decision rule accepts and which contributions the project has already undertaken to obtain. The challenge may use specialist criticism,
   computation, simulation, prototype or
   bench tests, integration trials, or operating observation. For challenge Work whose result the decision uses,
   keep its performer, Method, configuration, conditions, and claim limits recoverable from that result; reuse
   the existing account where it is sufficient. Use an AI-produced ranking or architecture description as one
   input. The identified deciding Agent remains responsible for the choice. A claim of physical adequacy needs
   evidence about the physical System; selecting an option with stated residual uncertainty does not assert
   that stronger claim.

   **What can the engineers recommend?** Discard candidates that fail a mandatory condition. Keep a missing qualification distinct from a demonstrated failure. Vary the uncertain premises together in ways the evidence still permits. Hold the criteria fixed. Could a close alternative meet the mandatory conditions and overtake the preferred candidate? If so, or if the comparison cannot establish a material advantage, present all the close alternatives together with the limits of the comparison and the cost of further inquiry. Identify the assumption or preference that would settle the choice. Where a score contradicts the judgement, check what each criterion actually measures and which loss the score hides. Agree any correction with the decision maker and compare again. Where one option is clearly preferable, recommend it with its disadvantages. Only the authorised decision commits the teams.

7. **Make the decision relation explicit.** Reuse an applicable `ArchitectureDecisionRelation@Project`. Keep a new choice provisional until the checks below support it. Identify the
   candidate basis, selected option, affected structures, criteria and trade-offs, accepted losses, rationale,
   consequences, effectivity and currentness claims, horizon, and rejected or retained alternatives. A bounded exception is a decision only
   when its scope, cost, protected loss, and reopen condition are explicit.
8. **Decide what to fix and what to leave open.** Which interfaces, allocations, combinations or performance limits can later work rely on? Try varying the implementation within the proposed limits. Can each team rely on the agreed behaviour whatever the others choose?

   **If a permitted combination fails, trace the loss.** What does the receiving operation need that it can no longer get? Where a working combination is known, compare the two for the same use. Keep one choice and vary the others. What changes at the point of use? A part that works in one combination may still be a good choice if the project can preserve the relation that made it work. If the loss occurs regardless of the other choices, reconsider that part or the arrangement itself. If the evidence leaves the outcome open, identify what would settle it (`SYSE.7`, `SYSE.10`).

   **Can the teams still choose separately?** Try giving each team limits it can check locally. Would meeting those limits together preserve the agreed result? If that would exclude valuable combinations, compare selecting compatible parts together with changing how they interact (`SYSE.5:4.1.1`). For a joint choice, which property does the other team need to know, and who can check the match while both teams can still act on it? If changing the interface would let the teams work independently, compare the cost of that change with the continuing work of matching the parts. For selection among available components see `SYSE.53:4.5` and `SYSE.53:4.6`.

   **Can local limits retain all the arrangements we need?** First check [whether grouping the decisions could change what works](../../../sections/09-part-c---kernel-extension-specifications/77-c-31-ia---group-changes-for-independent-adoption.md#c31ia41---what-will-participants-rely-on-during-the-change). For a fixed set of workable combinations, start with the complete working designs that must stay available under the same conditions. Include who supplies each part where that affects performance. Offer each team its part of every such design. If teams may choose independently, every resulting combination must work. Each team needs all the choices it received to keep those designs available. Tighter local limits would lose one of those designs. Wider ones still allow any failing combination. So a failure here rules out independent limits that keep all those designs for that same division of choices. With two independent suppliers, [derive what each part must provide across the other supplier’s choices](../../../library/reference/07-library-reference-6---several-relations-not-one-hierarchy.md#libraryreference612---which-replacements-can-we-offer-independently). If any combination fails, [find which choices to make together](../../../sections/09-part-c---kernel-extension-specifications/77-c-31-ia---group-changes-for-independent-adoption.md#c31ia44---how-can-we-divide-the-decisions-without-losing-a-promised-arrangement). Check that the teams can recognise and enforce the limits in time. Could they [agree on a design option first](../../../sections/09-part-c---kernel-extension-specifications/77-c-31-ia---group-changes-for-independent-adoption.md#c31ia45---can-we-make-the-switches-we-have-promised)? Who could choose it and get it to every team before they commit? Repeat the test with the designs that must remain available under each announced option ([§5](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse65---archetypal-grounding)).

   Check that at least one feasible arrangement remains. Establish that the agreed result holds for every combination the teams will be free to make, including transitions where continued service matters. A bound on a shared resource or an interface property can cover many combinations at once. Leave implementation details open wherever varying them preserves the result and the agreement. Establish assignments, commitments and permissions with the parties entitled to make them.

   **What must hold during a change?** Trace the settings still in force at each participant, including commands in transit. If changing one setting first could break the agreement, what must already be true elsewhere before that change takes effect? What could the participant acting next establish in time? Could the earlier change be in force even if no confirmation has arrived? Can the next action proceed under the agreement in every case still open? What could still undo the confirmed change? Make sure the condition will continue to hold as long as the next step depends on it. Include the wait for confirmation and any work that must continue meanwhile. Consider items already made, in use or awaiting repair. Which combinations could a service team still have to assemble after both suppliers have switched? [Work back from each such obligation, including the last where there is one](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23414---compare-the-transition-as-well-as-the-possible-future) to any stock, tooling or translation that must remain available. If no order preserves the result, consider a joint switch or an intermediate setting and check the switch itself ([SYSE.55 §4.3](41-syse-55---plan-a-change-to-a-system-in-service.md#syse5543---can-we-get-there-from-here)).

   **Can the system respond again?** Work back from the required effect to a condition under which the system could handle any next call the terms allow. Establish it initially. Try a policy that reserves what the current call needs and starts replenishment as capacity becomes free. Test it under every permitted load and interval. If it falls short, work back from the first shortfall to an earlier opportunity to shift demand, reserve more or recharge. Establish that one policy meets the current call and restores a sufficient condition in time. Until the operator can tell two courses apart, the same instructions must work for both. Do not let the next call decide an earlier action. Start with what remains after use. Include the outstanding obligations when calls can overlap. The argument carries forward because the next response can start on the same grounds. A single reserve level may suffice. If it does not, follow the states the operating policy can actually reach and the calls allowed from each. One permitted failure defeats the guarantee for that policy. For the balance of use, loss and replenishment see [SYSE.18 §4.1.2](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18412---compare-arrangements-that-could-actually-supply-the-use). [§5](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse65---archetypal-grounding) uses the same test within one plant.
9. **Name the engineering uses.** Identify the receiving Work and the constraint or question it needs. Where
   later Work can change the grounds for this choice, connect its relevant result or return condition to the
   affected architecture question and decision subject. Use an existing compatible decision or configuration
   account for these connections when it supplies them. Supply
   compatible selected-structure constraints and reconsideration conditions to `SYSE.3`, `SYSE.13`, and
   `SYSE.18` where the receiving work relies on them, including to establish which configuration or constraints apply. During decision Work, use `SYSE.9` to request a
   specialist contribution when one is needed. Use `SYSE.7`, `SYSE.10`, or `SYSE.4` for a current description
   gap, evidence question, or assurance question. Each receiver rechecks subject, configuration, horizon,
   authority, and compatibility.
10. **Design the continuation.** For each material assumption or accepted loss, name the event or observation
    that would invalidate a premise or put the accepted loss in question. Where can someone notice it and by when
    must it reach the decision subject? Name who will reconsider what and which choices will still be available. A
    threshold crossing supplies an observation, not an automatic replacement decision. See [§5](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse65---archetypal-grounding) for a change to the operating agreement.
11. **Check what actually obtains when that is the question.** An architecture decision can be complete before realization. For a subsequent implementation or conformity decision, compare the actual configuration and structures with the selected option, using applicable evidence. Record a divergence separately from the decision. Reconsider a choice when a material changed claim alters the selected option, accepted loss, fixed or open constraints, or receiving Work. When a controlled change is proposed, identify the approved baseline that applies, the affected interfaces and who may authorise a departure. Trace the effects on both sides of each interface and back to the constraints other owners rely on. Obtain the required agreement of the affected parties. A waiver may permit a specific departure without revising the baseline. For an approved revision, establish which units and versions it covers and verify the change and its required behaviour where the revision was to take effect ([SYSE.13 §4.1](38-syse-13---establish-configuration-identity-variants-and-effe.md#syse1341---perform-the-move)).
12. **Stop at coordination sufficiency.** For each affected practitioner, use only the material and rules available to them in time. Return when these establish which current structures
    and constraints guide their work, which choices remain open, any losses accepted, any result they need to
    return and what can reopen the choice. If no compatible arrangement is available or shown feasible, return that result and bound any provisional work.

Use the numbered questions to learn or reason through the decision. Work on candidate
development, specialist analysis, realization preparation, evaluation, configuration and architecture revision
can overlap. A result dependency identifies the result that the receiving work needs.
Other parts of the producing work can continue after the needed result becomes available.


#### SYSE.6:4.2 - Record the Result

Record the decision with `C.32.PAD`. For Systems Engineering use, include the following content in the
decision relation and its cited subjects:

| Result position | Required content |
| --- | --- |
| bounded decision | Composite project Work, actual engineered System or intended referent, decision subject, use, configuration, operating envelope, horizon, question, and intended receiving decisions. |
| candidate basis | Compatible `SYSE.5` alternatives or qualified direct sources; provider-arrangement, affected-System, specialist, realization, configuration, and evidence conditions material to the choice. |
| selected structures | Obtaining structures or possible-future claim content, affected relations, selected option, fixed project-shaping constraints and open refinements. Which choices can each participant make alone? Where choices depend on one another, identify how and when the participants can coordinate them or what limits let them proceed independently. |
| criteria and evidence | Decision-specific `C.32.ACS` rows, any `C.32.ACE` results, comparison or choice result, sources, observations, uncertainty, and limits. |
| trade-offs | Expected gains, accepted losses, unresolved residuals, rejected or retained alternatives, protected characteristics, and affected-System consequences. |
| engineering returns | Named constraints, questions, and result conditions supplied to receiving decisions. Trace them from design and assurance through realization and configuration to operation and maintenance. Include what supporting Systems and specialist decisions require. When a returned result can change this choice, name the affected architecture question. |
| continuation | Observations and source changes that call for reconsideration, the decision subject and authority for that reconsideration, the supersession condition, and comparison of later actual structures with decision content. |

An ADR-like file or architecture description can publish parts of this result through `C.32.ADR` and
`C.30.AD`. Identify its correspondence to the decision relation. Ground the actual architecture and later Work's
use of the decision independently.

#### SYSE.6:4.3 - What Changes in Practice

The project makes a bounded, inspectable commitment on structures whose alternatives affect a protected characteristic or several downstream choices. That commitment can guide one or several
contributors. Downstream teams receive constraints and questions their Work must answer. Detailed design
remains free where the decision leaves it open. Later integration or operating evidence can give the decision
subject grounds to reconsider the affected decisions while preserving choices whose grounds still hold.

#### SYSE.6:4.4 - Compare software architecture arrangements by their mechanisms

Use this explanation when software candidates are being compared by labels such as *layered*, *pipeline*,
*plugin*, *service-oriented* or *microservices*. A style restricts how parts may depend on, communicate with
and change one another. Those restrictions can produce useful properties under particular workloads and
change patterns. The name alone supplies neither the restrictions nor their effects in your candidate.

The following repertoire helps an engineer understand and question a software proposal before detailed
implementation. It assumes ordinary knowledge of program modules, calls, storage and deployment. It does
not replace the specialist design of algorithms, security, distributed transactions or hard real-time
execution. Use §4.1 to decide among sufficiently developed candidates; return an unexplained mechanism to
candidate development rather than awarding points for a familiar style.

##### SYSE.6:4.4.1 - Identify which structure each name constrains

Keep four boundaries visible in the same candidate. A **module boundary** controls which implementation
knowledge other code may use. A **runtime boundary** separates executing processes or machines, with
communication and failure consequences. A **data boundary** determines who may change particular state
and which invariants must hold together. A **release boundary** determines what can change without a
coordinated update of its consumers. Team responsibility is a further organizational relation: draw it
alongside these boundaries rather than deriving it from a box count.

Test each boundary separately. Trace one change from the code edited through calls and stored values to the processes that would have to run or be replaced together. Which internal changes stay inside a module? Which processes
must exchange compatible data? If a protocol or stored representation changes, which combinations
of old and new versions can run? Use those answers to test release independence. In discussions of an *architectural quantum*, ask
which execution, state and compatibility dependencies make the proposed unit independently deployable
under the stated conditions.

Compare the arrangements at the boundaries that matter for this decision. They can apply to different
aspects of the same candidate. Establish the actual dependencies and their effects for the whole
combination ([§5.2](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse652---booking-equipment-without-distributing-the-reservation-invariant)).

| Arrangement | Organizing mechanism and useful consequence | What can defeat that consequence |
| --- | --- | --- |
| Layers, often within a modular monolith | Responsibilities are separated and allowed dependencies constrained. The responsibility groups are functional layers. Identify separately the modules that realize them and any levels in their dependency or interface structure. A change hidden behind a stable layer interface need not affect its consumers; internal calls and a shared transaction can keep a small application straightforward to operate. | A feature cutting across all layers requires coordinated changes. If callers may skip a layer, can they also bypass a check or depend on a detail it was to hide? Forcing every call through it can add work without isolating a changing decision. Logical layers need not be separate network tiers; adding tiers changes latency and failure handling. |
| Pipes and filters | A task becomes transformations with explicit input/output contracts, connected by streams or queues. A filter can be reused or replaced when its contract remains compatible; stages and independent items can execute concurrently. | Global state, constraints on execution order, blocking joins and an expensive serial stage limit concurrency. Serialization, transport and intermediate storage can dominate small transformations. Recovery must distinguish replayable processing from irreversible effects. |
| Core with plugins, often called microkernel architecture | Stable common responsibilities stay in the core; variable behaviour enters through extension contracts. A new implementation can enter through a compatible contract without changes to other extensions. | The extension contract may not express the new variation. Core changes then affect many plugins. Loading a plugin into the same process does not isolate a crash, malicious access or resource exhaustion; isolation needs an actual mechanism. |
| Service-oriented arrangement | Capabilities are accessed through described interfaces, potentially across ownership domains. Consumers can use a capability without taking over its implementation. | A shared database, central orchestration or common schema may create substantial coupling. SOA does not require one database, a particular bus or one deployment model. Compare the actual coordination arrangement. |
| Autonomous services, including microservices | Responsibility and writable state are encapsulated behind compatible interfaces, with separately operable releases. A capability can change or scale without changing unrelated implementations. | Cross-service invariants, synchronous call chains and incompatible contracts restore coupling. Separate storage adds synchronization, recovery and observation work. A small endpoint is not automatically an autonomous business capability. |
| Event-driven communication | Producers publish occurrences that interested consumers interpret under agreed contracts. New reactions and independent consumer rates can be supported without adding each consumer to the producer's call chain. | Delivery delay, duplication, ordering, schema change and incomplete processing become explicit design problems. Removing a synchronous call does not remove the business dependency or make a timely joint result inevitable. |

A **modular monolith** combines one deployment with enforced module interfaces. It can
retain local transactions and inexpensive calls. Its cost is a shared release and often
shared scaling or failure scope. Check how the application enforces its interfaces.
Can a client rely on internal details that the module owner needs to change independently? Compare the interfaces the owner offers with what clients actually use, including events and configuration. Can the build or a check on the installed application reveal a dependency the agreement rules out? What do the effective settings leave open? One forbidden use refutes isolation. One rejected attempt does not establish it.

**Ports and adapters (hexagonal architecture).** At each application port, specify the exchange in terms of the work. Which operations can either side initiate? What does each response mean? Adapters translate between those operations and particular technologies. Keep technology choices outside the application logic. This boundary prescribes no number of layers or machines.

Can you exercise the application without changing its logic? Drive it through a test adapter in place of the usual caller. Where the application calls out, let a substitute respond to what it actually requests. A fixed reply can exercise one branch. To rely on a substitute across calls, compare its responses and state changes with those of the real system. Try the substitutions separately and together where possible. Check consequential requests and effects even if the final replies agree. If the exchange differs from what the port allows, find the first difference. Does the application violate the agreement? Is an adapter translating incorrectly or making a decision that belongs inside? [Check the real adapters and timing](34-syse-11---integrate-a-system-for-one-bounded-use.md#syse11411---choose-the-joint-change-and-integration-progression) for the [intended use](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together) (§5.2).

A **sidecar** is a separately executing companion deployed with an application instance. Identify which
calls depend on it and how its resource cost and lifecycle follow that placement. A sidecar can coexist with ports and
adapters; it is not their replacement or a rule about ownership of domain data. Count the resources needed for each replica and test which operations can still finish if the companion stops or restarts alone.

##### SYSE.6:4.4.2 - Derive performance claims from the actual path

Separate **latency**, the elapsed time for one requested result, from **throughput**, completed results per
unit time. Follow each dependency from the availability of its inputs. Add service and transfer times in sequence. Where all inputs are needed, wait for the latest. Place work sharing one performer on the same calendar. For a sustained stream of like results, divide the time each resource supplies per period by the time it must spend per result, including repeats. Each resource with positive demand sets an upper bound on the rate. To show the lowest bound is attainable, give a schedule that also accommodates handovers, queues and shared work.

**Can we attain the bound with a pipeline?** Suppose independent items are always ready and follow the same sequence of stages. Each stage has its own positive number of identical workers. Each item takes a fixed positive time on one worker there. Assume immediate handover, no shared constraint and no other work. Divide each stage time by its worker count. The largest quotient gives the shortest sustainable spacing of regular starts: any shorter interval would demand more worker time than at least one stage supplies. Start items that far apart and rotate through the workers at each stage. Arrivals at a stage keep the same spacing because each earlier stage adds the same fixed time to every item. Each worker is free by its next turn because the worker count times the spacing covers its service time. Thus the same interval holds for completions after the first item, whose latency still includes **every** stage time ([§5.1](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse651---does-a-faster-pipeline-give-the-caller-an-earlier-result)).

Work back from a required interval T between regular starts. At a stage taking time t per item, provide at least t/T workers, rounding up to an integer. Fewer would violate that stage's bound. The rotation just described works with precisely those numbers at all stages. Summing them gives the least workforce for this arrangement with dedicated workers. More workers alone cannot shorten the sequence of operations on the first item.

**What changes in actual operation?** Include communication, synchronisation, waiting and partial failures in the paths that can occur. Count shared work across simultaneous calls. Sustained excess of accepted demand over the capacity of a necessary resource adds to unfinished work by at least the accumulated excess, unless work is removed. Work back from the limiting stage. Follow the items already in transit and those that could still be sent before a slowdown takes effect. At each possible arrival, compare the space needed with what is free, allowing for places the stage will have released by then. Check which event goes first at a tie. If a permitted sequence would overflow the queue, try an earlier limit. Establish what happens to work already accepted and whether withholding input itself breaks the service commitment. Even below the rate bound, bursts or variable service times can defeat a tail-latency target. Check the times of arrival, queue discipline and delays that matter to the agreed result. Use qualified evidence and obtain representative measurements where a commitment requires them and the available evidence falls short. Compare the cost of an additional boundary with the gain from separating work.

##### SYSE.6:4.4.3 - Follow state, compatibility and change across the boundaries

Start with a representative behaviour and a consequential change. Trace which modules, running services,
data and consumers must participate. Use [SYSE.54 §4.3](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5443---explain-decisions-and-changing-state) to identify potentially conflicting effects and the condition to preserve. In [§4.4.4](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse6444---which-decisions-must-take-effect-together), check whether independent decisions can preserve it and what coordination is needed if they cannot.
If modules share a transaction, verify that its isolation actually excludes the conflicting effects. When
services own separate state, check how their independent limits or coordination exclude the same conflict. If they cannot, propose different terms, including what happens on failure and any compensation. Apply them to an existing promise only with the necessary agreement. Eventual consistency is suitable only where the receiving use tolerates that interval.

For a service crossing an ownership boundary, how will the consumer discover the offer? Do the parties agree to interact, are they entitled to and can they reach one another? A refusal can be a reply. What information must actually arrive or what shared state must change? Who could establish that it did? Trace a failure back from that effect. If the later operation fails, must an earlier decision change? Follow the return message, the fresh decision and the work that might already have taken effect. How often must the parties recover together? How often must one change while the other stays in use? Compare keeping separate modules within one service, with joint testing and release, with paying for coordination across services that change and recover separately.

For a chain of messages, interrupt it after each consequential effect but before the sender or consumer learns that it succeeded. How will the consumer recognise a retry of the same work rather than a new order? On recovery, what would repeating the request do? What if we skipped it? If neither is safe on the available evidence, keep the effect and its acknowledgement recoverable together, make repetitions harmless or reconcile with the party that can establish the outcome before acting again. Verify the order actually guaranteed for dependent changes, the evidence that links a delivery to its effect and the time available for recovery.

Next change an interface or stored representation. For each release order the teams can use independently,
check the combinations of providers, consumers and stored data it can produce, including any required rollback. Establish which versions must actually coexist, what data must remain available and how the provider can detect and recover from a
failed update. `SYSE.34` develops compatible data changes; `SYSE.35` and `SYSE.41` supply controlled exposure
and deployment. Include the work needed to deliver and operate those changes in the architecture comparison.
For plugins, check which host and extension interfaces have to work together. At each allowed execution location, check which host is available, which runtime the extension needs, where it is installed and what determines which host will load it. Can that instance reach the resources it needs within the permitted time and rights? Use `SYSE.53` to select a combination. If the host and plugin owners can each change versions independently, check the combinations those choices allow before promising compatibility.

Use the trace to compare three kinds of change: changing an internal algorithm while preserving the contract,
extending a capability through an existing contract, and changing the contract. The first two may be
local; the third exposes affected consumers. Check persistent data and operational procedures as well as code.
If every modest feature crosses the same boundaries, reconsider the partition instead of continually adding
coordination machinery. `SYSE.23` compares the resulting investments in the target and its builder arrangement.

The comparison identifies which change can be independent, what mechanism permits it, what work remains coupled
and what would reverse the choice for this use. See [§5.2](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse652---booking-equipment-without-distributing-the-reservation-invariant) for a change in who releases the software.

##### SYSE.6:4.4.4 - Which decisions must take effect together?

**Locate the conflict before choosing where to decide.** State what must remain true at each commitment and each physical effect. At each reachable state where the decisions can be made, consider actions that the current rules allow separately on the information then available. Apply their possible combined effects, including the effects of other parties acting before completion. If the result can violate the condition, separate permission on that information cannot protect it. Include groups larger than pairs where the condition constrains their total effect.

For each conflict, find a decision still able to stop at least one of the conflicting effects in time. Can you limit what the participants may commit independently so that every combination works? If you must preserve choices those limits would remove, compare deciding the conflicting changes as one operation with coordinating them before they take effect. Check what enforces the decision through to use. A change outside its authority can still defeat the commitment. Ask who can prevent that change, detect it while a response is possible or negotiate terms that allow for it.

**When is it too late to withdraw permission?** When could we still prevent the physical effect? Which changes of permission can take effect before completion? What if a change and completion coincide? At each proposed decision time, take the histories the controller cannot yet tell apart. For each available command, including doing nothing, trace what the mechanism would do in each history. Include the time the command takes to act. The same command could let one transfer finish and still interrupt a slower one. Is there a permitted choice that lets every required transfer finish and prevents every forbidden one? If a command leaves a further decision open, include what the controller could learn and do in time on each course. If no permitted course of action works throughout, that controller cannot meet both requirements from this point. An earlier positive check cannot settle a later change.

**Can separate interlocks prevent every forbidden release?** Suppose each interlock can issue one stop or stay silent at a point it can recognise. Assume a release that would go ahead is prevented exactly when at least one interlock stops it in time. The stops cannot interfere with one another, change the readings used for this decision or cause other harm together. For each interlock, keep the readings on which a stop command is permitted and cannot prevent a required release. Check every course of events consistent with those readings, including the possible delays.

For every forbidden release, take each combination of readings and delays that can occur together. Would at least one interlock with a retained reading stop it in time? If so throughout, have each interlock signal on all its retained readings. Otherwise, every possible timely stop in an uncovered case would break a rule or prevent a required release in some case the sender cannot tell apart. The interlocks may have different reasons to stay silent. [Find which readings must meet](../../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence). Could a joint decision reach the mechanism in time? If the stops interact, assign each interlock a response for each reading it can distinguish in time. Test those assignments together against every required and forbidden release, including their joint effects. If earlier commands change later readings, follow the resulting histories (C.32.LCA §4.4.2 and C.43 §4.3).

Compare keeping the permission effective through completion, if the terms allow it, with coupling the operation to an interlock that can still prevent the effect. Check response times, what happens on loss of contact, and whether recovery can repeat an effect that already occurred. If both guarantees must stand, rule out the design when no permitted response can meet them together. If evidence is missing, identify which guarantee remains unproved.

Start from a state that meets the condition. If all permitted steps, including overlapping actions and recovery, preserve it, a sequence of those steps preserves it too. Can the system also make the promised progress? Check for refusal, delay or lost work when enforcing the condition. Keep other decisions separate where they cannot invalidate either result. Compare those boundaries again when the load, release arrangements or consequences of failure change ([§5.2](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse652---booking-equipment-without-distributing-the-reservation-invariant)).

### SYSE.6:5 - Archetypal Grounding

**Architecture Decision for the Heat-Pump Plant Controller.** This example follows an architecture choice when an optional benefit becomes part of an agreement. The candidates are proposals 2 and 3 from `SYSE.5`. In A, local unit controllers provide protection and normal regulation while a supervisor sends bounded set-points. B adds thermal storage and tariff scheduling. It retains local protection and regulation.

The decision is which architecture should guide engineering of configuration `HP-2` for the next three
heating seasons. The architecture board is the decision subject. Its authority for this choice comes from a separate
project authorization. The assignment and decision record do not confer that authority.

Assume the engineers now have the thermal and hydraulic analysis and a compatible sensing and control arrangement. These are added premises for this comparison. If the conflict in `SYSE.7` remains open, first check whether the available sensor path supports both the update rate and accuracy assumed for storage control. Restoring one while leaving the other uncertain still leaves that storage calculation open.

Both proposals use the same building heat-demand and weather envelope, agreed comfort limit, communication-loss
condition, installation window and budget. Compatible unit results and design analyses support both at the
scope of the architecture commitment; whole-plant qualification is required before operation. Seasonal
energy and storage-cycling claims remain unresolved as shown below. Layout and supply estimates leave both
options within the window and budget, with the required maintenance access.

After protection and comfort, the building owner gives priority to less installation disturbance and a
smaller added maintenance burden. The owner values peak-period flexibility and accepts a design without a two-hour compressor stop under the present terms.
The board compares the complete arrangements under those conditions:

| Decision-relevant consequence and basis | A — local regulation with bounded supervision | B — storage with tariff scheduling |
| --- | --- | --- |
| Protection and comfort under the shared envelope | Uses the qualified local protection and the existing heat-delivery path. The design analysis supports the required comfort response. | Retains the same local protection. The design analysis includes the storage charging and discharge modes needed for comfort. Neither option gains preference by dropping the protection condition. |
| Installation and maintenance burden in the stipulated plans | Retains the heat path and adds supervisory connections and configuration. It needs fewer site changes and no storage-loop servicing. | Adds a tank, pump, valves, sensors and charging controls. The layout allows access, but installation and later servicing cover these additional parts and modes. |
| Response during a two-hour utility peak | Can adjust set-points within the comfort envelope, but the stipulated heat balance does not support a two-hour compressor stop at the declared cold-weather load. | A design-stage heat balance covers this stop from a charged store, allowing for usable energy, discharge rate and losses. Whether the tank can be charged in time for each call remains open. Pumps and controls can still draw power. |
| Seasonal energy, cycling and economic consequences | Peak-period compressor use remains. Comparative seasonal consumption and total cost are not established. | Tariff scheduling could move purchases out of the peak period; storage losses and charging cycles also matter. The available comparison does not establish a seasonal energy or total-cost advantage. |
| Continuing change | Storage can be added later through reserved interfaces, but that would require another physical alteration and qualification. | Storage flexibility is developed now, at the cost of the added equipment, control modes and their continuing configuration and evidence burden. |

**Present choice ([§4.1](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse641---perform-the-move), steps 4–7).** The board selects A. The installation and maintenance plans favour A on both of the owner's priorities. Even a successful two-hour discharge test on B would leave those differences in place. The board can therefore choose without commissioning that test for this decision. It accepts the lack of a supported two-hour stop, continued exposure to peak-period purchases and a possible later retrofit. The comparison leaves lifetime cost open.

**What if the recommendation depends on the installation plan?** Keep the same thermal analyses. Suppose instead that both maintenance plans now place the same burden on the owner. The installer may be able to fit the store during a scheduled shutdown. If so, disturbance is equal and the owner prefers B for its extra flexibility. If not, the owner still prefers A for less disruption. Both plans fit the permitted installation window. The engineers should take both options and the cost and date of confirming access to the board. They can proceed with the unchanged local protection work pending a decision. Return to the original plans and the selection of A below.

The resulting `ArchitectureDecisionRelation@Project` fixes these structures:

- local protection remains within each unit boundary and does not depend on supervisor or utility communication;
- supervisory set-points stay inside declared unit operating envelopes;
- plant-state and command interfaces carry units, timestamps, quality, validity, fallback, configuration and effectivity conditions;
- a later storage branch enters through the declared thermal, control, configuration and assurance interfaces.

**What to coordinate ([§4.1](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse641---perform-the-move), step 8).** Suppose A has to maintain supervision during normal communication. The unit reverts to local regulation when a command expires. Each fresh command starts a new period of validity on receipt. Suppose the supervisor team can offer either a 15-second or a 30-second maximum gap between arrivals at the unit. Either gap can occur. The unit team can set the expiry time to 20 or 40 seconds. Take these settings as acceptable in other respects.

A 30-second gap with 20-second expiry leaves the unit in local mode for ten seconds. Both teams have met their limits. The other three combinations pass this timing check. Requiring a fresh command at least every 15 seconds would let the unit team choose either expiry time. To keep the slower design as well, the teams could agree to use it only with the longer lifetime.

Now suppose the plant owner wants to keep both the fast design with short expiry and the slower design with long expiry available for installation. Step 8 gives each team both of its settings. Independent selection then permits the slower design with short expiry as well. No other pair of independent limits can solve the problem: each team needs both settings to preserve the two installations. The owner can select the design first and the teams can work within the corresponding limits. They still need to coordinate a later change between designs.

The same relation matters when changing settings. If the teams start with a 15-second gap and 20-second expiry, slowing the refresh first can produce the very combination they ruled out. Keep the short gap until the unit confirms receipt of a command valid for 40 seconds. Make sure all further accepted commands keep the longer lifetime. Even an old command still in transit must not reset it to 20 seconds. Bound the first new gap from actual receipt, including any delay awaiting the acknowledgement. If needed, keep sending under the old schedule. Check the agreed behaviour after communication loss separately.

Algorithm choice, hardware supplier, detailed state estimator and user-interface design remain open
provided they preserve those constraints. The controller and integration teams use the constraints while
shaping controller, bench, installation and integration Work with `SYSE.3`. Configuration and interface-version
Work uses `SYSE.13`; utility-signal authority and service conditions use `SYSE.18`. Model and trial results are
assessed through `SYSE.10`, and assurance through `SYSE.4`. Each receiving practitioner applies the relevant
Method to produce the needed result; the architecture decision supplies constraints and questions.

**Changed premise ([§4.1](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse641---perform-the-move), steps 8 and 10).** Suppose the operator now undertakes to stop the compressors for two hours on each call allowed by a new utility contract. The agreement to maintain comfort still holds. A's heat balance leaves the board without grounds to commit to both at the declared cold load. Reopen the decision. B's heat balance justifies developing B further. What would establish that B could serve every permitted call?

Check how much usable heat the store can hold and deliver when the first call arrives. After that call, start with the heat left in the store. Add what the plant can put back while heating the building before the earliest permitted next call. Allow for storage losses and the capacity of the store. Can it deliver enough heat at the rate needed throughout the next call?

For a sequence of calls, identify a reserve sufficient for any permitted call. If the initial charge covers that reserve and the operating policy restores at least that much before every next call, the energy argument carries forward. Establish this over the allowed loads and intervals. A short interval leaves little time to recharge. A longer one can bring larger losses. If this test is inconclusive, follow the actual combinations the agreement allows. A permitted sequence that leaves too little heat exposes a problem a single discharge test on a full tank can miss. Check separately how the operator can receive and act on calls during a communication failure.

Take any shortfall back to the storage design, operating policy or parties entitled to change the agreement. If the installation or heat-balance premise fails, reopen B as well. Preserve the local protection constraint and the unit results that still apply. Send the affected questions to the teams responsible for storage, controls and integration. Until B qualifies, proceed only with work justified without its performance promise. A lower tank price cannot restore A's missing heat. Before the first binding call, establish a qualified way to serve it and the subsequent calls or obtain a change in the terms. If neither is possible, report the commitment at risk.

As a separate change, return to the original contract. If only the tank price falls, the board checks whether that changes the burden comparison or the owner's priority
before deciding whether to replace A. The available evidence does not establish seasonal savings. Communication-loss
failures, comfort or cycling guardrail crossings, changed utility-signal semantics and material installed
divergence also retain their named return to the affected architecture question.

After integration, compare the actual installed Systems and relations with the decision content. A departure in
wiring, fallback or control allocation is an implementation divergence if it violates a fixed constraint, even when the architecture record was
left unchanged. Variation within an open choice is not such a divergence. The decision, its later supersession and evidence of the obtaining plant configuration
remain separate.

#### SYSE.6:5.1 - Does a faster pipeline give the caller an earlier result?

Apply [§4.4.2](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse6442---derive-performance-claims-from-the-actual-path). For an illustrative three-stage pipeline, suppose each item requires 2, 8 and 2 milliseconds of
service, each stage has one dedicated worker, and independent items stream without batching, transport cost
or contention. The first item needs 12 ms. Once filled, the pipeline can complete at most one item per 8 ms,
or 125 items/s. Executing all three transformations on one worker would allow at most 1/0.012, about
83 items/s. Pipelining can therefore improve throughput without reducing that item's service latency.

Two independent workers at the middle stage raise its ideal capacity to 250 items/s; the other stages
each allow 500 items/s. Send in an item every 4 ms. The middle workers take turns, so each gets a new item every 8 ms. The end stages finish each item in 2 ms, before the next arrives. The first result still takes 12 ms. If every item
must update the same locked state, or a later stage waits for a complete batch, 250 can remain an upper
bound without being attainable. A target of one start every 4 ms thus calls for at least one worker at each end and two in the middle (§4.4.2). Three dedicated workers cannot attain it by any division among the stages.

The same reasoning applies to services. Five dependent remote calls add waiting and partial-failure cases;
five independent computations may run concurrently, but the result waits for whichever contributions
it requires. Count the actual calls and shared resources. A style rating such as “high performance” cannot
answer whether a caller receives the needed result within its deadline. For a high-rate image conversion
job, separating and scaling a slow filter may be useful; for a short local lookup, the added transport may
cost more than the transformation.

#### SYSE.6:5.2 - Booking equipment without distributing the reservation invariant

Apply [§4.4.4](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse6444---which-decisions-must-take-effect-together). How far can we separate work that can change independently? A field-service organization needs equipment booking, a searchable catalogue and inspection reports. Assume one development team, a common weekly release, moderate booking load and a promise to reserve a given kit for at most one crew in any time slot. Inspection photographs arrive in bursts. Search results may lag by a minute. Two crews may therefore both see the same kit as free. What has to stay together when they try to book it?

The two requests can race. Both checks could find the kit free before either request reserves it. Make the availability check and reservation indivisible with respect to competing requests. Until the first assignment is released, reject another assignment for that kit in any overlapping interval. For this booking decision, the catalogue and inspection display can change separately if neither can make an assignment.

For the withdrawal case in `SYSE.54:5`, ask a further question. Could maintenance bar issue after the store’s last check and before handover? If so, identify how the store and maintenance coordinate the decision to issue the kit. As in [§4.4.3](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse6443---follow-state-compatibility-and-change-across-the-boundaries), a single reservation operation settles the conflict between crews. To rely on it for withdrawal as well, establish when maintenance decisions take effect and whether that operation can account for them up to handover.

Suppose issue is due now if the kit is clear, but an immediately effective withdrawal bars handover. The store sees the same earlier clearance whether maintenance withdrew it a moment ago or not. Suppose the timing and physical response to each available command are identical in these two cases. If no other part can respond to the withdrawal in time, the promises conflict (§4.4.4). Merely checking the database again moves the gap. Could a controlled release prevent handover for every effective withdrawal? If withdrawal can take effect arbitrarily close to handover, any fixed positive time needed to stop can be too long. Test the installed mechanism against the delays and the instant the crew actually gains possession. An agreement preventing withdrawal during handover would change the terms and would be unavailable where the immediate bar must stand. After a lost confirmation, establish who holds the kit before offering it again. Neither refusing every issue nor cancelling an entry after handover supplies both guarantees.

**Would two independent stops do?** Change the clearance rule. Either of two current inspection approvals now suffices. Issue is due if either holds and barred if neither does. Each interlock sees only its own approval status. At the decision point either stop on its own would prevent handover under any of the four combinations. When neither holds, each sees exactly what it would see if only the other approval held. Neither may block on that reading. A joint interlock could block just when both approvals are absent. When just one approval remains, how late could it be withdrawn? Could the joint interlock use both current indications and stop in time whenever withdrawal bars release, including at handover if withdrawal then takes priority?

Candidate A uses one application deployment with separate catalogue, reservation and inspection modules. A transaction serializes reservations for overlapping intervals on the same kit and a queued worker processes images. Module interfaces isolate reservation internals from inspection-screen changes. One way to check the proposal would be to try to reach those internals from the display code using the module boundaries described for Spring Modulith (§11.1). Candidate B uses independently deployed services with separate stores. A single reservation service performs the same indivisible booking operation. Both can use ports and adapters for external maintenance reports. In either design the inspection code can have layers internally and a pipeline to import photographs. A sidecar for telemetry would add a running process per application instance without itself establishing a new data boundary. Can bookings proceed if it stops? The choice in [§4.4.1](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse6441---identify-which-structure-each-name-constrains) concerns different relations.

Drive the booking port from a test program. Before the inspection service is installed, use a substitute through the inspection port. Suppose the application must request the status of the kit being issued. A fixed reply “not authorised to disclose” can lead to the expected refusal even if the application asks about the wrong kit. The reply establishes neither clearance nor withdrawal. Give the requested kit and a second kit different statuses. Have the substitute look up the kit named in the query. Which one did the application ask about? What changed when maintenance withdrew clearance? Try the competing bookings and a late withdrawal without editing the reservation logic. A test may expose reliance on a particular database or screen. Even success establishes neither the live delays nor that the store can stop physical issue.

A saves distributed-operation work under the team's common release arrangement. The queued worker can scale for photograph processing while booking state stays together. B would allow separate inspection releases at the cost of version compatibility, message recovery, replicated search data and tracing. Can this team observe, run and restore each service separately when the others are still needed? The team has little use for that freedom today. A third proposal lets two services accept bookings against separately updated copies of availability. Both could confirm the same slot before either sees the other's change. That risk rules out this proposal even if it replies faster.

For the booking decision the team chooses A. This settles how to exclude a second reservation. It does not yet authorise physical issue under the withdrawal rule. That requires the protection through handover discussed above. The team enforces the module interfaces, retains one authoritative reservation operation and accepts up to a minute of lag in the search results. The modules share a release and a failure in the application process can affect all of them. Check response times under the expected load. If external suppliers often change their inspection algorithms, consider a plugin mechanism. A pipeline can help process the photographs. Choose how to organize reservations from the decisions that affect the same assignment.

Now suppose a separate provider releases inspection changes several times a day and processes large untrusted files. The organization wants booking to continue when inspection processing fails. Ask which operations must be isolated and which release decisions must be independent. Moving only image processing to an isolated worker can suffice if the provider changes only that code and the worker can be deployed separately. If the provider also changes how inspections are accepted, compare a separate inspection service with B's wider split. If a delayed or rejected inspection affects clearance, determine which bookings can remain provisional and how the store will check the current clearance before issue. Keep one authoritative reservation operation. Check isolation, compatible updates and resource limits in the implementation. Suppose the inspection service records a withdrawal but the reply is lost. Can the caller retry without applying the change twice? Can an earlier delayed clearance reverse it? Try keeping the identity and order of the inspection decisions with the kit's effective status, and using that record to resolve retries and stale messages. This still leaves the separate question of stopping handover in time.

For another example of independent changes under §4.4.3, consider an offline inspection tool that accepts third-party file readers
but has no independent service operators. Another reader can add a document format without edits to the other readers if the extension contract suffices. A stable core with compatible plugins and an isolation mechanism
for untrusted readers may address its variation. Depending on a remote service would require connectivity
the offline tool lacks. A local service remains an option. If the preferred reader can run only in a remote host, the installed local tool cannot use it on an offline visit. Check the runtime and local access to the file before accepting the plugin.

### SYSE.6:6 - Biases to Watch

Three recurring biases matter here. **Record-presence bias** treats a complete diagram or file as a current
decision; recover the selected option, constraints, accepted losses, effectivity, and reopen conditions.
**Single-score bias** lets a modularity measure, connection count, maturity level, or aggregate score hide different
bearers and losses; compare decision-specific criteria. **Software-transfer bias** imports a software architecture
example as a general engineering rule; recheck the physical realization, operating conditions, and evidence of
the engineered System.

Agents may contribute when their capability and assignment fit the needed work. The deciding Agent remains
responsible for the choice under the applicable authority and evidence conditions. Application DPFs supply
the subject-specific Methods and safeguards needed for the engineering question.

### SYSE.6:7 - Conformance Checklist

| ID | A conforming use... |
| --- | --- |
| `CC-SYSE6-1` | names the composite project Work, actual engineered System or intended referent, decision subject, use, configuration, horizon, and receiving decisions. |
| `CC-SYSE6-2` | identifies project-shaping selected structures and relation claims rather than using *important* or *hard to change* as an architecture definition. |
| `CC-SYSE6-3` | admits candidates only with explicit functional, bearer, interface, realization, integration, affected-System, and evidence consequences or bounded residuals. |
| `CC-SYSE6-4` | defines decision-specific architecture-characteristic criteria before relying on eval results or scores. |
| `CC-SYSE6-5` | justifies retaining a decision whose comparison still applies or compares the coherent alternatives where the choice is open, including gains, accepted losses, uncertainties and burdens transferred elsewhere. |
| `CC-SYSE6-6` | for an established choice, returns one `C.32.PAD` decision relation. Otherwise identifies what prevents it and any supported provisional decisions. In either case grounds architecture, description, Work and evidence separately. |
| `CC-SYSE6-7` | identifies what later work can choose independently and how the proposed limits or joint choices preserve the agreed result across the combinations they allow, with any limits on that conclusion. Specialist authority stays with the responsible parties. |
| `CC-SYSE6-8` | names each result needed by receiving Work—for example, a realization, configuration, specialist, description, assurance, supporting-System, operating, or maintenance result. |
| `CC-SYSE6-9` | states observable reopen conditions, the decision subject for reconsideration, and the question reopened. |
| `CC-SYSE6-10` | when claiming implementation or conformity, establishes what configuration and structures actually obtain. An architecture choice for future work can be complete before that confirmation. |

### SYSE.6:8 - Common Failures and Repairs


| Failure | Symptom | Repair |
| --- | --- | --- |
| Local choices as architecture | Interfaces, modules, suppliers, and software partitions accumulate without a joint decision. | Select the project-shaping structures and make one bounded `C.32.PAD` decision relation with explicit receiving Work. |
| Architecture as everything important | The decision includes every design detail and unresolved issue. | Could the contributors each respect the proposed limits yet together miss the agreed result (§4.1)? Find which choices need coordinating. Keep only structures that constrain several choices or determine a protected characteristic. Name what can still be refined. |
| Hard-to-change definition | Costly change alone makes an item architectural. | Name the selected structure, current alternatives, consequences, and decision use; difficulty is one possible characteristic. |
| Quality catalogue | Generic qualities are scored without bearers, conditions, Scales, or protected losses. | Create a small `C.32.ACS` criteria set for the current decision and preserve non-equivalent readings. |
| Metric as selector | A dashboard or eval result chooses the architecture automatically. | Interpret the reading under its subject and parity frame, then use the direct comparison and decision patterns. |
| Modularity as universal good | More modules, fewer connections, an open standard, or one supporting System is assumed better. | Compare decision-relevant consequences—for example, function bearing, coupling, cohesion, substitution, integration, evidence, cost, supply, or change—under the stated use. |
| Candidate without realization | A plausible structure lacks a needed realization dependency—for example, a transformer System, capability, interface realization, integration relation, or evidence return. | Record a bounded residual or return the unsupported branch to `SYSE.3`; do not hide it in an architecture label. |
| Organization mirroring shortcut | Current teams or communication links are copied into technical architecture by analogy. | Use `C.32.CONWAY` only for a stated influence or correspondence question; keep organization and engineered-System structures distinct. |
| Record as decision | An ADR or diagram exists, but selected option, relation, losses, and effectivity are unclear. | Look for the act that settled the choice and the scope accepted by those entitled to decide. Match it to the alternatives, losses and period in the record. Resolve discrepancies before publishing the decision. |
| Decision as actual structure | Possible-future selected content is reported as installed architecture. | Inspect the actual Systems and obtaining relations after Work; keep divergence and evidence separate. |
| Frozen architecture | Later integration or operation contradicts the basis, but the old record remains authoritative. | Reconsider the affected decisions under their named reopen conditions; supersede those whose content must change. |
| Whole-project exception | Any local refinement or residual requires centralized architecture approval. | Preserve the fixed/open boundary and escalate only changes that cross a declared structure, guardrail, or affected decision. |

### SYSE.6:9 - Consequences

Engineering contributors gain a current structural commitment that is strong enough to coordinate their Work
and narrow enough to preserve local design knowledge. Accepted losses and unresolved residuals become visible.
Realization, configuration, assurance, operation, and maintenance receive explicit questions and return
conditions. The architecture can evolve through superseded decisions rather than through undocumented drift.

The cost is deliberate comparison and continuing maintenance of decision identity, descriptions, evidence, and
effectivity. Some candidates remain open longer, and a preferred local solution can be rejected because it
moves an unacceptable burden elsewhere. Limit that cost by selecting the project-shaping structures needed
for coordination and further inquiry whose expected contribution warrants its burden, while meeting applicable
evidence requirements.

### SYSE.6:10 - Rationale

`C.32.PAD` supplies the transdisciplinary architecture decision relation. This specialization changes
the Systems Engineering move: candidates must expose use, functional organization, actual or intended bearers,
physical and informational interfaces, realization and integration feasibility, affected Systems, and
specialist evidence. The decision turns the selected option into constraints and result conditions for
realization, configuration, integration, assurance, operation, maintenance, and later checks of the actual
structure.

### SYSE.6:11 - SoTA and Source Use

**Practice question.** In a project using FPF, how should engineers choose among developed architecture
options and keep that choice useful when realization, integration or operation changes its grounds?

**Selected answer.** Combine proportionate decision analysis with an explicit fixed/open boundary and
connections from the decision to receiving engineering work and back. Use the direct comparison and choice
Methods for selection; use `C.32.PAD` for the commitment, accepted losses, refinement freedom and
reconsideration. The Systems Engineering contribution is to fill those connections with the actual
realization, interface, configuration and evidence dependencies that could change this choice.

A serious alternative is [NASA's Systems Engineering Handbook, §6.8, especially
§§6.8.1–6.8.1.2.5](https://www.nasa.gov/reference/6-8-decision-analysis/).
It distinguishes mandatory and enhancing criteria, scales the analysis to the decision, examines whether
reducing uncertainty is worth its cost and delay, allows closely ranked alternatives to reach the decision
maker, and separates a recommendation from the authorized choice. **Adopt** these disciplines in §4.1
steps 4–7. They support the qualitative A/B choice in §5; neither a compulsory aggregate score nor exhaustive
inquiry is needed. When the evidence does not justify choosing one over a close alternative, step 6 keeps both before the decision maker. Changing what the criteria mean requires another comparison, not just different weights.

[NASA §6.5, especially §§6.5.1.2.2–6.5.1.2.3 and the configuration-verification
activity](https://www.nasa.gov/reference/6-5-configuration-management/) connects approved
baselines, change authority, impact evaluation and verification of implementation. A project applying these
together can maintain an architecture decision through change. Its arrangement may supply
the connections used here.

The remaining practical question is what this choice constrains and what a later result can overturn.
Follow the change in what the owner requires in [§5](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse65---archetypal-grounding). Reconsider a choice that depended on the old terms without
discarding independent grounds for a retained constraint. The project may still have to act before it can qualify a replacement.
This is the connection made explicit in
§4.1 steps 8–11 and the engineering-return position in §4.2: the receiving work, its relevant result or changed
condition, and the affected architecture question stay joined.

**Adapt** decision-analysis and configuration information to these bounded engineering uses. The
`C.32.PAD` distinguishes fixed constraints from open choices and connects later findings to the choice they can reopen. Here, try combining the choices each contributor could still make. Trace a loss in use to the constraint or joint choice that could prevent it. Identify who would have to reconsider that decision, what evidence they would need and which alternatives would still be available then (§4.1, steps 8–11). §5 shows why a change in the operating agreement can reopen only part of the design. A choice report and product baseline can leave each recipient to reconstruct these connections. Making them explicit gives the participants a common answer about which change calls for which decision. If the existing report and configuration arrangement give
that answer, cite and use them. Keep the change authority that applies to the project.


The deliberate cost is identifying and maintaining the few receiving questions and return conditions that
matter. Accept that effort when an engineering result can invalidate a material decision premise or expose
a conflict between fixed constraints and open refinement. For a self-contained choice whose consequences
need no such coordination, use the direct decision Method. The comparison supports this bounded connection
and its worked changed-condition return; it supplies no measured reduction in engineering time or failure
rate and no general ranking above NASA's wider process.

[Ford, Richards, Sadalage and Dehghani, *Software Architecture: The Hard Parts*, chapter 7,
“Finding the Right Balance” and “Ticket Assignment Granularity,” pp. 24–28](https://www.thoughtworks.com/content/dam/thoughtworks/documents/books/bk_software_architecture_hard_parts_ch7_en.pdf)
provides a developed comparison of opposed consequences. **Adopt** its explanatory move: connect the choice
to the actual interactions and priorities, and retain a disadvantage of the selected option. In §4.4.3 follow a failed downstream operation back to the earlier choice it can undo. Separating modules for change need not incur the cost of handling that return across services. A shared deployment still incurs joint release and test work. The heat-pump
case applies that move to installation burden and peak flexibility. **Reject** transferring a particular
software granularity choice into a universal engineering rule; the physical dependencies and qualifications
in §§4–5 govern this use.

Reopen this selection if the connections fail to identify the affected decision, their maintenance costs
more than the receiving use warrants, or another applicable method supplies the same decision and return
with less effort and no lost constraint. Changed source or engineering conditions reopen the affected
comparison. Recheck an affected AI allocation or evidence claim when the tool generation, task distribution,
engineering profile or quality outcome changes.

#### SYSE.6:11.1 - Software-style comparison and its source limits

The software explanation in §4.4 adopts mechanism-and-condition comparison, not a universal score table.
Current [Microsoft N-tier guidance](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier)
separates logical layers from physical tiers. Its [Pipes and Filters explanation](https://learn.microsoft.com/en-us/azure/architecture/patterns/pipes-and-filters)
allows independently scaled stages, while its [event-driven architecture guidance](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven)
exposes ordering, recovery, consistency and observation costs. Use these as concrete explanations; their
Azure deployments are alternatives, not requirements of SYSE. The pipeline arithmetic and cases here are
constructed from their stated premises, not performance measurements from those sources. We adapt the retry and ordering questions in §4.4.3 by testing failure between a completed effect and notice of it. Redelivery alone does not tell the recipient whether the effect still needs doing.

For service autonomy, compare current [Microsoft microservices guidance](https://learn.microsoft.com/en-us/azure/architecture/microservices/)
with the serious single-deployment alternative illustrated by [Spring Modulith's module model](https://docs.spring.io/spring-modulith/reference/fundamentals.html).
The latter makes provided interfaces and internal implementation distinguishable without requiring a service
per module. **Adapt** these mechanisms to the candidate's actual consistency and release needs; neither
technology establishes the appropriate partition by itself.

For §4.4.1 retain the inside/outside test in [Cockburn's Hexagonal Architecture (2005)](https://alistair.cockburn.us/hexagonal-architecture)
(figs. 2–3). Substitute for the caller and for a participant the application calls. [Google Testing Blog](https://testing.googleblog.com/2024/02/increase-test-fidelity-by-avoiding-mocks.html) gives the trade-off: reproducing an error can be cheap, keeping a working substitute faithful takes tests of its own. In §5.2 we also check what the substitute actually received. For §4.4.3 adapt [OASIS SOA Reference Model 1.0 (2006), §§2.1 and 3.2](https://docs.oasis-open.org/soa-rm/v1.0/soa-rm.html)
by distinguishing access to a capability from its effect across ownership boundaries. Use [Richards, Software Architecture Patterns, chapter 3 (2015)](https://www.oreilly.com/library/view/software-architecture-patterns/9781491971437/ch03.html)
for core/plugin organization and [Fowler's Microservice Trade-Offs (2015)](https://martinfowler.com/articles/microservice-trade-offs.html)
for modularity benefits and distribution costs. They explain specific trade-offs. They do not establish that one style
is today's general winner. The current [VS Code extension-host account](https://code.visualstudio.com/api/advanced-topics/extension-host)
shows why plugin execution location and runtime constraints need explicit treatment. [Sidecar guidance](https://learn.microsoft.com/en-us/azure/architecture/patterns/sidecar)
answers the separate companion-process placement question. A companion can be changed separately yet still depend on the resources and life of its host instance. Check the actual placement in §§4.4.1 and 4.4.3.

The selected synthesis keeps a simple candidate, tests consequential changes, and separates state, execution,
module and release boundaries. Its advantage over a style catalogue is an inspectable reason for the choice;
its cost is tracing actual behaviour and change. Reopen it when a newly relevant workload, invariant, extension,
provider or operating capability changes that comparison. Detailed software design remains a specialist task.

### SYSE.6:12 - Relations

- `SYSE.5` describes how to develop candidate allocations and their conflicts. Before using a result for architecture
  selection, establish from the available grounds that it fits this decision’s subject, configuration, horizon, evidence and conditions.
  The deciding Agent uses the candidate set to make the architecture choice.
- A compatible `SYSE.8` account can supply provider-arrangement constraints that change this architecture
  decision. Recheck its subject, configuration, use, horizon, evidence window, and availability. If it does not
  fit, use a qualified direct source or record the missing result. Keep the described offering or arrangement,
  provider Systems, performed Work, consequences, responsibility, and authority as distinct objects.
- A compatible `SYSE.7` account or `SYSE.10` assessment can supply evidence for keeping or changing the choice
  for the configuration and horizon in question. A compatible `SYSE.9` account supplies a specialist result for its
  receiving question and conditions. During decision Work, a conditional `SYSE.9` request names the question,
  subject, conditions, authority, and desired result. Evidence and specialist results inform the choice; the
  decision subject retains the authority to make it. If an input does not fit, use a qualified direct source or
  record the missing result.
- `C.32.PAD` supplies the decision relation and the distinction among selected option, affected structures,
  Method and Work consequences, publication projection, and reopen conditions. `C.32.ACS` defines criteria rows;
  `C.32.ACE` defines eval programs and results; direct comparison and choice patterns govern their own claims.
- `SYSE.6` can supply selected-structure constraints and reconsideration conditions to `SYSE.3`, `SYSE.13`,
  and `SYSE.18` when they constrain the receiving design choice. The Agent performing each receiving Work
  applies its Method to generate and compare that Work's own alternatives and checks subject, configuration,
  horizon, and compatibility. If the decision result does not fit, use a qualified direct source or record the
  missing result.
- Practitioners use `SYSE.4` in assurance Work to qualify the engineering decision or identify any basis it lacks.
  That assurance result is separate from architecture selection and from later acceptance,
  permission, release, and observed use success.
- `C.32.ADR`, `C.30.AD`, `E.17`, and `E.24.PUB` govern decision projection, architecture description,
  source-backed publication, and audience availability. A current decision can exist without one particular
  file, and a file can persist after the decision is superseded.
- Application DPFs retain the subject-specific architecture Methods and safeguards needed for the
  engineered System's profile.

### SYSE.6:End
