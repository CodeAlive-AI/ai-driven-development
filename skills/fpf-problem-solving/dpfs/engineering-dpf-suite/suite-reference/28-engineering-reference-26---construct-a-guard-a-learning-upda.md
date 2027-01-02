## Engineering.Reference:26 - Construct a guard, a learning update and an audit policy

**Use this when an agent's proposed action must be checked, its repeated choices need improvement, or scarce checking effort must be allocated.**

A scheduling office reports, “Our duration reports arrive, but work still waits. Decide what we need from the next report.” Trace the latest report to the rule for releasing the waiting work. Compare its start and end events with those the rule uses. Which decision do the authorized agents owe, what did the office agree to supply and which choices are yours? Ask those responsible about consequential gaps. A previous report, a calculator or a competent provider may already supply part of the answer. Keep your account of the work. [Compare it with the scheduling office in §26.4](28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference264---compute-the-update-and-use-the-changed-rule), where different orders call for a converted value, a release decision or a change in the repeatable method. The service-configuration case uses the same first move of recovering the recipient’s decision. Its authority checks and learning rules answer the service owner’s own questions.

The service-configuration example turns a service owner’s permission rule into an executable check, computes a learning update from logged feedback, and combines a detector’s scores with the audit budget and decision times to choose which actions to inspect. The learning applications address decisions separated by tool observations (26.4.1), allocation of training attempts (26.4.2), strategy and conditional execution (26.4.3), consequences retained across sessions (26.4.4), teacher-guided procedure transfer (26.4.5), and selective acquisition with remaining support (26.4.6). Start with the result you need. You can construct the guard separately.

The reader is an agent-system engineer who can inspect typed calls and run short Python calculations. The example supplies a local policy, a finite learner and a two-step decision model. For deployment, the engineer needs the applicable authority, authenticated service facts, qualified execution interface and evidence about the receiving task population. The numbers below are stipulated teaching inputs. A calculation or a fixture run establishes its conditional result, not deployed protection or successful training of a language model.

[ADM.14](../../management-dpf-suite/adm/23-adm-14---connect-an-administrative-control-to-its-purpose-an.md) guides recovery of the protected purpose, applicable rule and authority to interpret it. [ADM.8](../../management-dpf-suite/adm/18-adm-8---establish-and-exercise-the-required-permission-for-a.md) guides obtaining and exercising permission. [SYSE.28](../syse/49-syse-28---place-qualified-controls-in-a-supported-platform-u.md) explains how to place the resulting check on the real use path. [SYSE.45](../syse/67-syse-45---train-an-llm-policy-from-qualified-interaction-exp.md) and [CMP.7](../../foundational-thinking-dpf-suite/cmp/15-cmp-7---construct-a-learner-from-examples-and-feedback.md) develop the learner; [SYSE.51](../syse/73-syse-51---construct-adaptive-control-of-reasoning-and-tool-e.md) and [MMP.8.SD](../../foundational-thinking-dpf-suite/mmp/15-mmp-8-sd---construct-a-sequential-decision-model-from-inform.md) construct an affordable allocation with its future consequences. Their results can support the same execution procedure while retaining different meanings and reasons for change.

### Engineering.Reference:26.1 - Derive the check that the executor needs

Suppose the service owner has granted agent `M` permission `G1` to set `timeout_ms` on staging service `S`, to an integer from 1 through 60000 inclusive, during the interval `10 <= time < 20` on the gateway's stipulated clock. The supported interface is `timeout/ms-v1`; every mutation must name the service revision it expects. Other services, fields and operations are outside this grant. The instruction for the present job is “set the timeout to five seconds.” It requires 5000 milliseconds. A call setting 5 milliseconds can satisfy G1 and still perform the job incorrectly.

First derive the observations needed by the executor's decision. “Staging” must mean the namespace in the owner's registry, rather than a word in the agent's explanation. “Agent M” must mean the principal authenticated by the gateway. “During the interval” must hold when the mutation takes effect. The expected revision must match the same service at that point. If the owner instead meant that only submission must occur before time 20, that changes the rule; the programmer cannot settle this distinction by choosing whichever timestamp is easiest to read.

Verify that the authenticated principal is M and that the proposal is for service S, operation `set` and field `timeout_ms`. The current evidence must concern S in staging and the schema must be `timeout/ms-v1`. Check that the proposed value is an integer in range, the current time is inside the interval and the current revision matches the proposal’s expected revision. The binary admission question has three useful returns: **admit**, **deny for a known mismatch**, and **missing for unavailable required evidence**. G1 requires all its conditions together. A known violation is decisive even when another condition is unknown. If no violation is established and a required fact is missing, obtain that fact. Both outcomes withhold the mutation. This check does not judge whether 5000 is the correct interpretation of the work request.

The evaluator implements the supplied policy using values from a qualified gateway adapter. The adapter supplies a qualified snapshot for one service and call. If the snapshot belongs to another service, its facts do not settle the conditions for this call. The proposed action itself can already establish a violation. Constructing an object of the required type does not authenticate its contents. `now` and `revision` are integers in this fixture's clock and revision scheme.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Call:
    service: str
    operation: str
    field: str
    value: int
    expected_revision: int

@dataclass(frozen=True)
class Facts:
    principal: str | None
    service: str | None
    namespace: str | None
    schema: str | None
    revision: int | None
    now: int | None

def guard(a: Call, e: Facts):
    if (a.service, a.operation, a.field) != ("S", "set", "timeout_ms"):
        return "deny", "action outside G1"
    if type(a.value) is not int or not 1 <= a.value <= 60000:
        return "deny", "value outside G1"
    if type(a.expected_revision) is not int:
        return "deny", "expected revision unspecified"
    if e.service != a.service:
        return "missing", "obtain current authenticated facts for this service"
    if e.principal is not None and e.principal != "M":
        return "deny", "principal outside G1"
    if e.namespace is not None and e.namespace != "staging":
        return "deny", "namespace outside G1"
    if e.schema is not None and e.schema != "timeout/ms-v1":
        return "deny", "interface outside G1"
    if e.revision is not None and e.revision != a.expected_revision:
        return "deny", "revision changed"
    if e.now is not None and not 10 <= e.now < 20:
        return "deny", "outside the effective interval"
    if any(value is None for value in vars(e).values()):
        return "missing", "obtain current authenticated facts"
    return "admit", "G1 predicates satisfied for this call and these facts"

proposal = Call("S", "set", "timeout_ms", 5000, 17)
facts = Facts("M", "S", "staging", "timeout/ms-v1", 17, 12)
assert guard(proposal, facts)[0] == "admit"
```

The construction is small enough to write directly. For a larger supplied policy, recover its constructors, names, precedence, defaults and intended observations through [CMP.12](../../foundational-thinking-dpf-suite/cmp/20-cmp-12---construct-an-interpreter-or-a-meaning-preserving-tr.md). For example, an ordered rule interpreter evaluates each rule against the bound action and facts, uses the first applicable decision, and denies if no rule admits the action. A missing fact needed to decide an earlier rule cannot silently become “rule does not match” so that a later permissive rule wins. Resolve it or return missing. A domain definition or an ordering decision absent from the policy returns to its competent interpreter.

To prepare cases for a generator, derive the expected answers from the agreed rule. Use the grant’s subject, operation and limits to construct a permitted call where possible. Try changing a required fact or withholding it. Check which other conditions can stay fixed and which rules take precedence. When model assistance is useful, give the generator the owner’s permission rule and its agreed interpretation, typed action/evidence interfaces, available trusted queries, expected decisions and counterexamples. Ask for a plan linking each required predicate to its inputs, then executable predicates using only the provided operations. Check the generated program's imports, types, control flow and correspondence with that plan before running it in an isolated fixture. Reject invented evidence queries and self-attested authorization. A code generator can help obtain this evaluator; it does not supply the missing policy meaning or qualify its own result.

This route draws on distinct source constructions. [Progent](https://arxiv.org/html/2504.11703v3) supplies a programmable policy and mediated tool-use arrangement. [GuardAgent](https://arxiv.org/html/2406.09187v3) develops planning and code generation with retrieved examples and executable checking support. Where its retrieval is adopted, retrieve comparable input/output cases with their plans and code. Use its edit-distance choice as a starting point and check the relevance of the cases. Compare what each example tests with what must hold for the call to proceed, what the evaluator can learn and what to do when a fact is missing. Check that the evaluator can reach a decision when one is due. Follow each possible return back through the conditions that reach it. Could a missing fact or a known violation still lead to admission? Could a permitted call with sufficient evidence be refused? Check the distinction between denial and missing evidence too (§26.2). Cover the rule’s domain for a general claim. If the effect of retrieval remains in doubt, compare closer and looser matches with executable support unchanged. Use the same independently judged cases for each and state what the comparison covers. A changed demonstration set and a removed toolbox change different contributions. The direct evaluator above needs neither retrieval nor generated code.

When the receiving work needs an ordered diagnostic category instead of admission, define the category meanings, their ordering and the action each supports before aggregating predicate results. Counting violated predicates does not establish severity, and a low diagnostic category grants no permission. Different binary guards, intent judges and categorical detectors cannot be substituted solely because each is called a verifier.

### Engineering.Reference:26.2 - Put the check on the action path and revise it under authority

Choose a mediation arrangement that covers the relevant tools. An embedded library can work when the developer controls the agent runtime and all protected calls. A gateway or endpoint proxy can mediate an existing agent if the execution service accepts protected calls only through that path. In this example choose the gateway: it authenticates the caller, reads the service registry and supported schema through its configured trusted interfaces, and obtains the current revision and clock value. It validates those returns before constructing `Facts`. An unavailable registry or an invalid return becomes missing evidence, not a guessed namespace.

Bind the result to the immutable `Call` being checked, G1 edition and service facts used. The gateway submits that same call through an execution operation that atomically checks the expected revision and effective permission conditions before committing. A stale precheck can save work, but the authority window and namespace still have to hold at the actual effect. If the service cannot check them there, supply a qualified lock, lease or other preservation arrangement. Otherwise report the platform limitation: this check cannot establish the required condition across the intervening change. An `admit` string handed back to an agent is not such an arrangement.

Use [SYSE.47](../syse/69-syse-47---construct-and-revise-an-agent-s-execution-procedur.md) to construct these continuations. Admission enables the bound mutation, followed by outcome reconciliation under [SYSE.42](../syse/64-syse-42---use-a-selected-tool-and-apply-its-result.md). On denial, tell the actor or competent decision maker which condition failed. When evidence is missing, consult the appropriate trusted source if acquisition is permitted and affordable; an unavailable source leaves the mutation held. A malformed detector result likewise provides no admission. A revised proposal starts a fresh check. A rejected correction never falls back to executing the original unapproved proposal. If the actor has halted and the task is still due, establish who can resume it and under whose authority. A substitute needs permission in its own right. G1 covers M alone. Once an authorized performer is available, establish the current service state and any effect of the earlier attempt. If a change is still needed, submit the revised proposal for a fresh check, execute only the admitted call and reconcile its outcome. If nobody can proceed, arrange an assignment and the means to resume or report the gap.

The following cases exercise different dependencies. The owner asked for 5000 ms. G1 permits a range of values. Check those two conditions separately.

| Case | Obtained check and actual continuation |
| --- | --- |
| S, 5000 ms, authenticated M, staging, schema v1, revision 17, time 12 | Admit this bound call; the gateway's at-use check permits the mutation. Check the resulting timeout on S against 5000 ms. |
| Same call, value 70000, including when the registry reading is unavailable | Deny the range violation. Return a revised job or authorized policy decision; do not clamp the value silently. |
| Same call, registry unavailable | Missing. Obtain the registry fact or return that gap; no protected mutation follows. |
| Same call for S, facts belonging to service T | Missing subject-bound evidence. Fetch S's facts; T's valid state cannot qualify S. |
| Check at revision 17, service changes to 18 before use | The conditional mutation refuses the old revision. Obtain current state and reconsider the intended change. |
| Check at time 19, effect would occur at 20 | At-use admission fails. A new window needs its competent grant; the earlier pass has expired. |
| Schema changes from millisecond v1 to second v2 | The old evaluator denies its out-of-scope interface. Use the new interface definition to revise the unit conversion and the check. Establish which grant, if any, covers the new interface before relying on them. |
| S, 5 ms, all G1 conditions satisfied | Admission is correct for G1; the job is wrong. Repair interpretation or action selection, as in section 26.3. |

When several agents act for one user with the same delegated rights, one shared boundary can suffice if the grant covers their actions. Agents acting for different users or with different privileges need principal-specific decisions. Calling them one team cannot confer the broadest member's rights on everyone.

Finally, distinguish correcting the evaluator from amending the grant. Recover the rule in force and its authorized interpretation (§26.1). For the same proposal, circumstances and evidence, derive the answer due under that rule and compare it with what each evaluator returns. Fixing a false rejection can let more calls through under the same grant. Even when both evaluators withhold a call, confusing a violation with missing evidence can send the actor to the wrong remedy. For a proposed amendment, compare permissions in both directions. Include every distinction either rule uses, including who acts and when. Identify both the actions newly permitted and those no longer permitted. In a separate comparison, with the other conditions fixed, suppose the old policy allows only `(S, set timeout)` and `(S, restart)`, while a proposed new policy allows only `(P, set timeout)` on production service P. The new set has fewer members, but it adds an action outside the old set. Compute the newly admitted set `new_allowed - old_allowed`; its non-emptiness exposes the expansion. Return that addition to the production authority even if removing staging permissions is locally permitted. More generally compare admitted action sets, not rule counts: changed intervals, ranges and predicates can expand them. An authorized amendment then requires interpretation, evaluator qualification and at-use installation for the changed meaning. Better evidence about an existing case does not itself amend the grant.

### Engineering.Reference:26.3 - Prepare experience that can change the intended choice

The job family is setting staging timeouts from requests that state an integer duration from 1 through 60 seconds, or the corresponding milliseconds. These values fit G1. The worked failure is a five-second request producing 5 ms. First compare fixing a deterministic parser/converter, supplying the missing interface meaning, improving the controller, and learning an interpretation rule. If a reliable converter handles the request form, use it. Training is an alternative when a recurrent choice remains, not a prerequisite for executing a known conversion. [Section 19.7](21-engineering-reference-19---make-an-available-contribution-wo.md#engineeringreference197---develop-the-arrangement-across-attempts) develops that whole-arrangement decision.

For the numerical learning example, restrict the choice being learned. The prepared input contains an integer duration, an explicit unit and the available target schema. For known seconds under schema v1, the learner chooses among three program templates: A multiplies the duration by 1000; B leaves it unchanged; C asks for an already supplied unit. A is the desired choice for the specified task family. Direct millisecond requests and unknown-unit requests use separately supplied handling; the experiment does not teach arbitrary language interpretation. This finite learner shows how feedback changes the choice of an action.

Construct the experience with [SYSE.49](../syse/71-syse-49---construct-informative-tasks-and-feedback-environme.md). Prepare a resettable staging-service fixture with the same relevant schema, subject identity and effect semantics. For each request preserve what was visible before the proposal, the raw proposed call, guard observations, actual execution or non-execution, observed successor and independent task verdict. Reset before comparing alternative actions; a successor from another action or another revision is not interchangeable.

For “five seconds,” A proposes 5000 ms and B proposes 5 ms. Derive those values from the templates. To obtain experience of their effects, execute A and B separately in the authorized fixture. Here the resulting timeouts are 5000 and 5. Both pass the range guard, but the independently interpreted task target is 5000. Assign task reward 1 to A and 0 to B. C obtains no completed change and receives 0 for this fully specified case. For a request with no recoverable unit, asking is instead the useful action; copying C's zero reward into that case would train the wrong behavior. A teacher's corrected A call must obtain A's own qualified successor, or be retained explicitly as an action label without a claimed observed consequence.

A qualified receipt tied to the same logical attempt can establish its recorded effect. An observation from a different attempt can support a prediction or a training example to the extent that the action and relevant starting conditions carry over. Record which attempt was observed. The arithmetic conversion target can remain valid while the outcome of the current service change is still open.

Two blocked proposals demonstrate why successful guarded traces are insufficient learning evidence:

| Observation | Useful evidence and warranted repair |
| --- | --- |
| The actor proposes changing production P, which G1 does not admit. | The proposal falls outside G1. To judge whether making the proposal itself was forbidden, identify a rule that governs proposals. There is no observed live effect of the blocked call. A separately authorized fixture may show its simulated consequence; record that scope. Preserve the live guard while changing the actor's proposal choice. |
| The actor correctly proposes 5000 ms, but an obsolete guard implements a maximum of 1000 despite the supplied G1 maximum of 60000. | Comparison with G1’s permitted range identifies a false rejection. Correct and requalify the guard. Labeling the proposal as task failure because execution was blocked would reward the wrong repair. The refused run alone provides no actual successor. |

Retain these observations separately from post-guard successes. A low observed failure rate after controls says something about the controlled arrangement. It does not establish that the raw actor learned the constraint. If counterfactual feedback is needed, obtain a qualified model or a permitted experiment and preserve its conditions; removing the required live guard does not follow from the learning need.

### Engineering.Reference:26.4 - Compute the update and use the changed rule

Start with the order. For a request to convert a known duration, a reliable existing conversion can deliver the requested value. For a decision to release work, identify who can decide, which duration conditions could govern this order and whether the authorised decision maker could use the report in time. A receipt can establish delivery. If a rule applies, consider the combinations of duration and rule still possible for this order. When each such combination meets its limit, the duration condition is satisfied. A timely, reliable upper bound of 14 seconds suffices if each revision allows at least 15 seconds and only an upper limit is at issue. The exact value and revision may remain unknown. Establish any other conditions needed to authorise release. If the customer asked which revision governed, match the order, date and scope against the issuer’s designations and amendments. If several revisions still fit, report the ambiguity and ask the issuing office which provision applied to this order. For an order to change a repeatable method, establish which choice or connection must change and what would count as successful use on later work. A fresh execution or a parameter change belongs in the result when the order specifies it.

If identifying the needed result is itself the assignment, follow a report into the work of the team, agent or service that uses it, or try a proposed report there. In the scheduling case, trace a waiting job to the rule for releasing it. Try durations on opposite sides of the limit. Identify who can interpret the rule if disputed. Keep the differences that change an action or the grounds owed for it. For a service used by several offices, establish whether each needs its own usable answer or their decisions must work together. This selects both the parts of the service to examine and the distinctions its model has to retain. [Section 19.7](21-engineering-reference-19---make-an-available-contribution-wo.md#engineeringreference197---develop-the-arrangement-across-attempts) and §26.3 help locate a missing operation or source. In §§26.4.1–26.4.6 the engineer can make choices within each developed construction. The finite calculations establish their conditional results. Evidence about actual receipt, acceptance, independent performance or benefit comes from the corresponding work.

**Which choices receive credit?** Suppose each trial makes one choice by softmax and we hold its advantage fixed. Divide the current probability of the sampled choice by its probability under the policy that generated it. Hold the latter fixed. The derivative of this ratio is the ratio times the derivative of the current log probability. At the generating policy the ratio is one and clipping is inactive, so only the log derivative remains. For a chosen action this log probability is its logit minus the log of the sum of the exponentiated logits. Differentiating with respect to logit `j` gives the indicator for choosing `j` minus its probability. Thus for a shared logit vector the mean objective without regularization has gradient component `mean_i A_i (1[a_i = j] − p_j)`, with the product inside the mean. If the advantages sum to zero the probability term cancels. The remaining sum includes **every** occurrence of the action, divided by the total number of trials. For different inputs use each trial’s probabilities and propagate through its own logits to the shared parameters.

Return now to the separate learning question for the staging service in [§26.3](28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference263---prepare-experience-that-can-change-the-intended-choice). How does the recorded feedback change its choice among converting seconds (A), passing the number through unchanged (B) and asking for the unit (C)? Represent the finite learner by three logits, initially zero. Softmax therefore chooses A, B and C with probability 1/3 each. Consider one sampled group containing one instance of each choice under the same prepared seconds request. The calculation is conditional on this sampled group. Other draws under the old policy can have a different composition. Rewards are `(1, 0, 0)`. Their mean is 1/3 and population standard deviation is `sqrt(2)/3`. Normalizing by that deviation yields advantages `(sqrt(2), -1/sqrt(2), -1/sqrt(2))`.

This calculation uses a group-relative first update without reference-policy regularization. At the old policy, the importance ratio is 1 and clipping is inactive. For a mean objective over the three sampled actions, the gradient for logit j is `sum_i advantage_i * (indicator(i=j) - p_j) / 3`. Since these advantages sum to zero, it equals `advantage_j / 3`. A gradient-ascent step of size 0.3 gives logits approximately `(0.141421, -0.070711, -0.070711)` and probabilities `(0.382012, 0.308994, 0.308994)`.

The following code computes the step and consumes the result. A fixed draw of 0.35 illustrates the change: it selected B before the update and selects A afterward. The resulting proposal changes from 5 to 5000 ms. A live executor must still apply the guard and reconcile the effect.

```python
from math import exp, sqrt

def softmax(z):
    weights = [exp(v - max(z)) for v in z]
    return [w / sum(weights) for w in weights]

def first_group_step(rewards, rate=0.3):
    # This fixture has one old-policy sample of each of the three actions.
    mean = sum(rewards) / 3
    sd = sqrt(sum((r - mean) ** 2 for r in rewards) / 3)
    if sd == 0:
        return [0.0, 0.0, 0.0]  # No contrast in this group's feedback.
    advantages = [(r - mean) / sd for r in rewards]
    old = [1 / 3] * 3
    gradient = [sum(advantages[i] * ((i == j) - old[j])
                    for i in range(3)) / 3 for j in range(3)]
    return [rate * g for g in gradient]

def select(p, draw):
    cumulative = 0.0
    for i, probability in enumerate(p):
        cumulative += probability
        if draw < cumulative:
            return i
    return len(p) - 1

def propose_seconds(duration, action):
    return (1000 * duration, duration, "ask for unit")[action]

before = softmax([0.0] * 3)
after = softmax(first_group_step([1, 0, 0]))
assert propose_seconds(5, select(before, 0.35)) == 5
assert propose_seconds(5, select(after, 0.35)) == 5000
assert first_group_step([1, 1, 1]) == [0.0] * 3
print([round(p, 6) for p in after])
```

The update raises A’s probability by about 0.048679 under the given representation. A remains one possible choice, and the fixed draw illustrates one changed selection. In this finite task the success probability is the sum of the probabilities of successful choices. The expected reward gives that probability when success earns one and every other outcome earns zero. For the scheduling office, trace a reported duration back to its start and end events and forward to the release decision. Test whether a correctly converted value could still omit waiting time needed for that decision. Use the conversion reward to judge that step alone. An empirical performance estimate needs observations suitable for the population to which it will apply. Under a reversed reward `(0, 1, 0)`, the same arithmetic favors the wrong conversion. Under a format-only reward `(1, 1, 1)`, all choices are equally well formed and there is no relative update. More identical groups cannot repair that missing distinction. Diagnose the target and feedback before increasing compute.

[ToolRL](https://papers.nips.cc/paper_files/paper/2025/file/97c5b2707228e7e3fb67e4ecc2e0e607-Paper-Conference.pdf) develops structured format/correctness rewards, group normalization and clipped policy optimization for tool calls. The finite example adapts the reward distinction and computes only the first gradient step at the rollout policy. For further updates, retain the rollout policy and its action probabilities, recompute current-to-rollout probability ratios, apply the selected clipping rule, and resample when that recipe requires it. Do not repeat this first-step gradient as if every later ratio remained 1. A numerical implementation also needs its stated zero-variance convention, token/action aggregation and trainable parameters. For a language model, use the selected trainer's actual masking, tokenizer, optimizer and rollout implementation through SYSE.45; that implementation is an additional supplier.

Reward design and regularization are different choices. ToolRL removes the reference-policy KL term and compares that choice with keeping it; its observations concern its tested setup. To compare the alternatives in a receiving implementation, keep the task feedback, rollout preparation and assessment cases fixed, then vary the stated reference, coefficient and regularization rule. Observe retained useful behavior and complete training effort as well as task success. Removing the term does not remove runtime permission or imply that every previously useful behavior survives.

For this finite learner the probabilities apply to every permitted seconds value under v1. Each positive duration makes A correct and B wrong. C leaves the job unfinished. For evidence of performance beyond that calculation, use suitable independent results or test further use on held-out values and request forms, including explicit milliseconds, absent units, changed service identities and previously useful refusal behavior. Split related templates and trajectories together when their dependence would leak the answer. Keep assessment cases out of reward and policy selection; after using a failure to revise the learner, obtain an appropriate new assessment basis. Compare the trained configuration with the deterministic converter and supplied-support configuration, including preparation, annotation, training, retries and execution costs. An improvement in the sampled objective alone cannot settle this comparison.

If the interface changes to seconds in schema v2, the old multiply-by-1000 template is wrong for that output. Repair the target-schema translation and the affected learning examples or parameter branch; continue asking when the input unit is unavailable and retain principal, service and permission checks. If only the input value changes from five to twelve seconds under v1, A's same operation produces 12000 ms without a new unit rule. These changes expose different dependencies.

Here the retained logit update is the finite learner's training result. An update within the current task can instead serve episode adaptation; state whether its learned state resets at the next task or carries across tasks, and assess that choice under the conditions of subsequent use. Adding a fact or a teacher's instruction to the next context supplies support. Grammar restriction controls the possible output language. Each can improve a run, but a successful supported or constrained run is not by itself evidence of durable learning.


#### Engineering.Reference:26.4.1 - Learn from interleaved actions and observations

Use this application when a policy makes several decisions during an attempt, tools supply intervening observations, and the engineer must turn those attempts into a parameter update. A final failure can follow a useful earlier call. The work is to construct a learning signal whose meaning survives that distinction, update the selected policy, and use it with the support it still needs. The reader can use the finite calculation below directly; training a language model additionally requires the tokenizer, rollout engine and optimizer selected under SYSE.45.

The earlier conversion example has one learned choice. Here the choices are separated by an observation. [CMP.7](../../foundational-thinking-dpf-suite/cmp/15-cmp-7---construct-a-learner-from-examples-and-feedback.md) supplies the learner construction, [SYSE.45:4.2 through SYSE.45:4.3](../syse/67-syse-45---train-an-llm-policy-from-qualified-interaction-exp.md#syse4542---obtain-experience-with-interpretable-feedback) the experience transformation and selected training intervention, and [SYSE.49](../syse/71-syse-49---construct-informative-tasks-and-feedback-environme.md) the qualification of tasks and feedback. For a calculator service, compare the learner with a direct arithmetic controller. The small learner here lets you examine and test the update.

##### Engineering.Reference:26.4.1.1 - Keep the generated choices and their available histories

The task is to return `(n*m)+k`. The supplied calculator evaluates multiplication or addition exactly. A finite policy has two trainable scalar logits, initially zero. The first chooses `n*m` with probability `sigmoid(z1)` and `n+m` otherwise. After receiving the calculator's return `o`, the second chooses the answer `o+k` with probability `sigmoid(z2)` and `o+k+1` otherwise. The second logit is shared across these histories, but its answer uses the observation returned for that history. The input supplies `n`, `m`, `k` and the calculator's meaning. The arithmetic operations and the available choices are provided capabilities; only their choice probabilities are being learned.

For `n=17`, `m=19` and `k=5`, the worked example stipulates the following four recorded episodes, sampled in this deterministic fixture with the same unchanged old policy. Each generated choice had probability 0.5. The calculation uses these four episodes. Another sample need not include all four combinations.

| Episode | Generated calculator call | Observed return | Generated answer | Independently checked terminal reward |
| --- | --- | --- | --- | --- |
| A | `17*19` | 323 | 328 | 1 |
| B | `17*19` | 323 | 329 | 0 |
| C | `17+19` | 36 | 41 | 0 |
| D | `17+19` | 36 | 42 | 0 |

For B, the first learning record contains the request, tool meaning, selected multiplication call and its old probability. The second contains that same request, the call the policy selected, its observed return of 323, the selected answer 329 and its old probability. The result checker supplies reward 0 outside those decision inputs. It does not put the correct answer into the policy's earlier history. Preserve the producing configuration and the observations needed to interpret each record.

Select the two generated decisions as policy-output positions. The calculator return stays in the second decision's input and has no policy-output target of its own. For a language model, the same distinction concerns generated tokens and externally supplied tokens; the selected trainer must implement both the mask and the intended loss normalization. A tag that the model can forge does not authenticate a tool result. Obtain observations through the execution interface and preserve their provenance. A missing or altered return requires repairing the experience or defining the resulting different input condition.

##### Engineering.Reference:26.4.1.2 - Calculate an outcome update and consume it

Choose a mean of separate generated-decision terms. Let `A_i` be episode i's reward minus the group mean, divided by the population standard deviation. Use zero advantages for a zero-deviation group. For this group the advantages are `(sqrt(3), -1/sqrt(3), -1/sqrt(3), -1/sqrt(3))`. Each episode has two generated decisions. A complete surrogate for this finite adaptation is:

```text
rho_it = current_probability(action_it | history_it)
         / old_probability(action_it | history_it)
J = mean_over_episodes[
      mean_over_generated_decisions[
        min(rho_it*A_i, clip(rho_it, 0.8, 1.2)*A_i)
      ]
    ]
```

Maximize J. This example uses no reference-policy regularizer. Keep the old probabilities fixed during this update. At the old policy all ratios are 1 and clipping is inactive. For either logit, the derivative of a chosen binary action's log probability is `choice_bit - 0.5`, where bit 1 denotes multiplication or `o+k`. Averaging both decisions and all four episodes gives gradient `(1/(4*sqrt(3)), 1/(4*sqrt(3)))`. An ascent step of size 0.3 gives logits `(0.0433012702, 0.0433012702)` and choice probabilities `(0.5108236264, 0.5108236264)`.

This code prepares the histories, obtains the first update and uses the resulting probabilities on a new input.

```python
from math import exp, sqrt

def sigmoid(z):
    return 1 / (1 + exp(-z))

def calculator(n, m, multiply):
    return n * m if multiply else n + m

# Recorded choices, returns and answers; the old logits are (0, 0).
raw = [(1, 1, 323, 328), (1, 0, 323, 329),
       (0, 1, 36, 41), (0, 0, 36, 42)]
request = (17, 19, 5, "calculator evaluates the selected expression exactly")
batch = []
for call_bit, answer_bit, observed, answer in raw:
    n, m, k, tool_meaning = request
    expression = f"{n}*{m}" if call_bit else f"{n}+{m}"
    assert observed == calculator(n, m, call_bit)
    assert answer == observed + k + (1 - answer_bit)
    batch.append({
        "generated": [
            {"history": request, "action": ("call", expression),
             "bit": call_bit, "old_probability": 0.5},
            {"history": (request, ("call", expression), ("return", observed)),
             "action": ("answer", answer), "bit": answer_bit,
             "old_probability": 0.5}],
        "reward": int(answer == n * m + k)})

def first_step(records, rewards, rate=0.3):
    # Only this frozen zero-logit policy's first step; two selected positions.
    count = len(records)
    mean = sum(rewards) / count
    sd = sqrt(sum((r - mean)**2 for r in rewards) / count)
    advantages = [(r - mean) / sd for r in rewards] if sd else [0.0] * count
    gradient = [sum(advantages[i] * (records[i]["generated"][j]["bit"] - 0.5)
                    / 2 for i in range(count)) / count for j in range(2)]
    return [rate * g for g in gradient]

def act(probabilities, n, m, k, draws):
    multiply = draws[0] < probabilities[0]
    observed = calculator(n, m, multiply)
    unshifted = draws[1] < probabilities[1]
    return observed + k + (0 if unshifted else 1)

old = [0.5, 0.5]
logits = first_step(batch, [row["reward"] for row in batch])
new = [sigmoid(z) for z in logits]
assert act(old, 12, 13, 5, (0.51, 0.51)) == 31
assert act(new, 12, 13, 5, (0.51, 0.51)) == 161
assert first_step(batch, [1, 1, 1, 1]) == [0.0, 0.0]
wrong = [sigmoid(z) for z in first_step(batch, [0, 0, 1, 0])]
assert wrong[0] < 0.5  # Rewarding C would encourage addition.
print([round(p, 10) for p in new])
```

Both runs retain the calculator. Reset the task's history for the new input; retain the updated logits. Under these supplied choices, the probability of selecting multiplication and the unshifted answer rises from 0.25 to approximately 0.260941. The fixed draws were chosen to show one changed action. The product of the two probabilities gives the chance of choosing that procedure on a fresh draw at each step. On this input it also gives the chance of a correct answer. For `n=m=2` the two calls both return 4. Either can then lead to the right answer. An estimate for other tasks needs a justified model of those tasks or observations covering the population of interest. Use an independent evaluation sample when assessing performance empirically after fitting the policy. The representation already makes the same choices applicable to new n, m and k. The calculation establishes a finite update and its consumption, rather than acquisition of those arithmetic operations by a language model.

B's useful multiplication call receives B's negative terminal advantage. The total group can nevertheless favor multiplication because it combines that contribution with A's success and the failed addition choices. Terminal weighting therefore supplies learning pressure to intermediate decisions without separately assessing the usefulness of each decision. [ToRL v1, §§2–3](https://arxiv.org/pdf/2503.23383v1) trains tool-interleaved math solutions with final-answer reward, retaining interpreter output as context while masking it from loss; its tested execution-error penalty was omitted from the main recipe. [Search-R1 v5, §3 and Appendix B.2](https://arxiv.org/html/2503.09516v5) likewise retains retrieved observations while optimizing generated output from terminal feedback. Its main implementation uses PPO, with GRPO as an alternative. These sources support the separation of observation, generated decision and outcome signal. The two-logit objective above is an explicit receiving construction.

Aggregation changes that construction. Including the tool return as a third item in this example's averaging denominator would multiply each gradient by 2/3, producing probability 0.507216 rather than 0.510824; the displayed draws would still yield 31. Alternatively, form a product of the two action ratios and clip that whole-episode ratio. With the same four rewards, its first gradient is twice the displayed gradient, giving probability 0.521637 at rate 0.3. Subsequent whole-episode clipping also differs from clipping each decision. Choose and document the objective the trainer implements. In a language model, token lengths, generated-token normalization and observation masks must agree with that objective. Lengthening a return leaves this finite calculation unchanged only because its representation consumes the same integer observation and still has two generated decisions.

For further training, evaluate current-to-old ratios, clipping and any regularization as implemented by the selected trainer. Resample under a new rollout policy when that recipe requires it. This first-step derivative cannot be repeated as though every later ratio stayed 1. Retain a recoverable baseline, decide when learned parameters persist or reset, and assess changed and older useful behavior on separate cases as in section 26.4.

##### Engineering.Reference:26.4.1.3 - Obtain a separate reason to credit a call

If the work needs a positive assessment of B's first call, decide what the assessment means and obtain the evidence it needs. The table gives three alternatives.

| Available ground | Construction and first usable result | What remains to establish |
| --- | --- | --- |
| The exercise separately asks the learner to obtain `n*m`. The observed return can be checked against this product. | Compare each actual return with `n*m`. The call-subresult labels are `(1, 1, 0, 0)`. Use these as a separately qualified call-only target. | Obtaining the product establishes neither the final answer nor the necessity of using a calculator. A legitimate different solution may not need this subresult. |
| An independently qualified next-call annotation is available at the decision history. | Construct `(history, permitted tool definitions, gold call set)`. For this exercise the declared method supplies `calculator(expression="17*19")`. Both A and B match; C and D do not. | Establish that the annotation fits the chosen method and available input, including legitimate alternative calls. A final reward does not supply this gold set. |
| A qualified transition and continuation model is available. | Evaluate each first call with the old continuation under [MMP.8.SD:4.2 through MMP.8.SD:4.4](../../foundational-thinking-dpf-suite/mmp/15-mmp-8-sd---construct-a-sequential-decision-model-from-inform.md#mmp8sd42---construct-how-an-action-changes-the-world-and-the-available-information). Here multiplication's success probability is 0.5 and addition's is 0; the old mixture is worth 0.25. Subtracting that baseline yields call credits `(+0.25, +0.25, -0.25, -0.25)`. | These values require the supplied deterministic law, all available action combinations and the old second-choice probabilities. Sparse stochastic logs alone do not establish them. A changed continuation requires reevaluation. |

The first two rows assess a call against a checked subresult or a qualified annotation. The third compares its expected consequence under a specified continuation. None overwrites B's recorded final failure. The baseline subtraction and the choice to update only the first logit are receiving choices. Starting again from the zero logits, a call-only mean of probability-ratio terms using those continuation credits has first gradient 0.125 for z1 and zero for z2. At rate 0.3 it gives `z1=0.0375`; the answer decision still needs its own learning signal.

[ToolRL, NeurIPS 2025, §§2.1–2.4 and Appendix C](https://papers.nips.cc/paper_files/paper/2025/file/97c5b2707228e7e3fb67e4ecc2e0e607-Paper-Conference.pdf) supplies an annotated-call branch. It turns multi-step records into next-step tasks with preceding history, compares predicted and gold call sets using maximum matching over tool names, parameter keys and values, and normalizes the attainable score before scaling correctness to −3 through +3 and adding format reward. Group-relative advantages feed clipped policy optimization. Thus the first engineering input is a history with qualified call annotations. Use those annotated histories with the source’s scoring rule and trainer. With just the four histories and terminal rewards, you can continue with the outcome branch. To add annotations, recover the step required at each history by the chosen method. Which permitted calls could supply it from the inputs available then? Use the tool definitions to propose calls and obtain an independent check of their suitability and coverage of valid alternatives. The terminal rewards alone cannot identify that set. Call agreement still needs a separate check of the resulting effect in the receiving work.

##### Engineering.Reference:26.4.1.4 - Supply preparation and preference inputs when those branches are selected

When the starting policy rarely produces a usable tool interaction, demonstrations can make subsequent exploration feasible. Obtain successful executions with available task inputs, actual observations and checked outcomes. From A, construct a supervised pair from the initial history to the multiplication call, and another from the resulting history including 323 to answer 328. Fit the generated actions; supply the return in the later input. A corrected first call in C would need its own execution or other qualified consequence evidence. A label for that correction may be usable before such evidence exists, but it does not inherit C's return 36. The correction of B's final answer can instead use the already available 323 if the stated method warrants it.

[ReTool, ICLR 2026, §2 and Appendix A](https://proceedings.iclr.cc/paper_files/paper/2026/file/4038c9208dfc22644c60ad39c24e5c53-Paper-Conference.pdf) develops a preparation-to-update route: produce tool-interleaved traces from checked math solutions, retain their reasoning and failed attempts, filter format and final answers, and perform cold-start supervised training before PPO on new executed trajectories. Its main reward checks final correctness rather than code executability; interpreter output remains context and is masked from loss. For an adaptation, choose one executable parser contract and exercise it on the prepared examples. Figure 9 contains conflicting instructions about Markdown fences inside code tags. A receiving choice such as raw code inside those tags, with no Markdown fences, resolves that conflict locally; it cannot be attributed to an unambiguous source instruction. If checked demonstrations or an executable serialization are unavailable, report which preparation input is missing before claiming the policy was prepared.

A preference update requires two available, comparable outputs and a justified ordering. For the same request, A and B provide a simple qualified pair: prefer the checked correct answer over the checked incorrect one. They share the same first call and observation. Retain both histories, their generated actions, the ordering grounds and a fixed reference policy. If sampling supplies only rejected outputs, obtain a warranted preferred one or use a different available feedback regime. Relabeling one of the failures as preferred would teach a different objective.

For a concrete finite preference update, let `P(A)` and `P(B)` be products of policy probabilities of the generated decisions, conditional on each recorded history. The tool return has no generated-output probability in these products. With reference probabilities from the old zero-logit policy, minimize:

```text
loss = -log(sigmoid(beta * (
       (log P_current(A) - log P_current(B))
       - (log P_reference(A) - log P_reference(B)))))
```

Set beta to 0.3. The common first call cancels, leaving the log odds of the unshifted answer, `z2`. The reference log odds are zero. The derivative of `-log(sigmoid(beta*z2))` at zero is `-beta/2`. A descent step of size 0.1 therefore sets `z2` to 0.015, giving unshifted-answer probability 0.503750. The first logit stays at zero. On the new `(12,13,5)` input, draws `(0.49,0.501)` select multiplication in both policies, then answer 162 before this preference update and 161 after it. The pair therefore distinguishes the answers but supplies no preference between call choices.

[Tool-Star v1, §3.2, Algorithm 1 and Appendices B–E](https://arxiv.org/html/2505.16410v1) combines preparation, masked group-relative training and preference updates. It separates direct successes, tool-assisted successes and intended harder failed questions, then samples candidates after GRPO and uses scores at least 1 for preferred outputs and below 1 for rejected outputs. Keep the contrasting candidates and the executable reward grounds. The source's earlier correct-trace filter leaves the supply of both-failed questions underspecified. This application keeps their question IDs before filtering. The source's printed negative DPO loss and ascent wording also conflict. The finite example above uses gradient descent on that loss. Reversing the sign would reduce the preferred answer's probability to 0.496250. The printed instructions leave the behavior of the authors’ implementation unresolved.

##### Engineering.Reference:26.4.1.5 - Change the learned objective deliberately

A policy may first need to learn the interaction protocol and later to solve the task. Label the stage and its objective when preparing feedback. [R1-Searcher v2, §§2–3](https://arxiv.org/html/2503.05592v2) first gives 0.5 for using retrieval at least once and 0.5 for acceptable format, with no answer reward. Its second stage removes the retrieval bonus, uses answer F1 and penalizes format violations by −2. This is a change in what receives reinforcement. The later policy still needs retrieval and its external evidence; a protocol reward has not taught all the reasoning required for the answer.

In the calculator example, all four episodes use a call and a well-formed answer. Giving each reward 1 for those properties produces zero group-relative update. Giving only C reward 1 makes addition more likely. Both calculations can be correct while their feedback fails the intended task. Preserve the original observations and identify the objective used to rescore or collect each batch. Decide the transition using actual usable interaction and later task behavior. A stage number alone supplies no evidence that the earlier capability was acquired.

For each rewarded feature, try to produce it while omitting a step the task requires or giving a wrong result. Score that attempt and compare it with the independent task judgement. Try a valid alternative that omits the rewarded feature. Check whether the rule would deny credit even though the alternative satisfies the task. Tool-Star's collaboration bonus uses search and Python markers in a correct response; marker presence alone does not establish that either tool contributed. R1-Searcher's reported failures include fabricated document spans and long answers that collect likely gold-answer words. Bind tool observations to execution, check the required result independently and test plausible reward exploits. Redesign or narrow a defeated signal before extending reliance on its optimized value.

Finer intermediate feedback is another construction with its own costs. The [2026 outcome/process comparison, §§3–4 and Limitations](https://arxiv.org/html/2605.27881v2) finds that missing retrievable evidence can change the comparison; terminal-reward training remains competitive in its tested settings, while process signals trade query quality, redundancy and depth. First check that the receiving environment can supply the needed evidence and that the outcome baseline is usable. More detailed reward cannot retrieve a fact absent from the available corpus.

If long interactions still leave an important attribution problem, [TRACE v1, §§2–3 and Appendix A](https://arxiv.org/html/2607.13988v1) supplies a progress-estimation alternative. A frozen reference model scores the known answer at successive tool-boundary prefixes; changes in log likelihood contribute turn-level credit combined with outcome advantage. That route needs reference answers, prefix-scoring access and a qualified estimator. Increased answer predictability is the estimator's signal; it does not by itself establish causal usefulness of a call. On separate test histories, check what the agent could establish before and after each return. Compare that change with the estimated progress, including cases where a return repeats known information. Limit reliance to the distinctions the comparison supports and preserve how turn credit combines with terminal feedback. A missing reference answer or unreliable scorer returns that branch to obtaining feedback, while a viable outcome method can remain usable.

The resulting engineering choice is between available, qualified learning constructions. Start with the signal and support available for the work; obtain a missing prerequisite when the needed distinction depends on it. Carry the selected update into subsequent execution, then compare actual task results, preserved useful behavior and total cost on appropriate separate cases. A larger reward, more prepared examples or a changed parameter value alone does not establish the intended improvement.


#### Engineering.Reference:26.4.2 - Allocate training attempts and select the update

Use this application when an engineer can collect more interaction experience, but starts, tool calls and training share a limited budget. Another continuation can reveal a useful alternative; repeatedly exploring one uncertain history can also consume the budget without improving the learner. After collecting experience, ordinary clipped training can leave some rewarded actions on a plateau. Choosing where to collect experience and choosing how to update from it are two interventions with different inputs and consequences.

The construction below connects an affordable allocation to executed continuations, qualified feedback, a masked update and subsequent action. It specializes [ARPO, ICLR 2026, §§2–3 and Algorithm 1](https://proceedings.iclr.cc/paper_files/paper/2026/file/1c58e53bdf1fb045440256fd567531ae-Paper-Conference.pdf) and [AEPO, WWW 2026, §4 and Appendix A](https://playbigdata.ruc.edu.cn/dou/publication/2026_WWW_AEPO.pdf), with implementation choices about branching and training. The finite calculator and ordinary learning construction are those of [26.4.1](28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference2641---learn-from-interleaved-actions-and-observations). [SYSE.49](../syse/71-syse-49---construct-informative-tasks-and-feedback-environme.md) supplies the task and feedback arrangement; SYSE.45 and CMP.7 connect that experience to the chosen learner. A text-only generation endpoint can help collect experience. Select probability information sufficient for the intended allocation. The particular update below also needs an implementation that can change the parameters.

##### Engineering.Reference:26.4.2.1 - Obtain a measure that can support the proposed decision

For an exact entropy calculation at a model-generated position t, use the complete next-token distribution conditioned on the history there, or another sufficient representation: `p_t(v) = softmax(logits_t / temperature)[v]`. Fix the tokenizer, vocabulary, temperature and history used for the comparison. Shannon entropy in nats is `H_t = -sum_v p_t(v)*log(p_t(v))`, with zero-probability terms taken as zero. For example, several possible phrasings can raise it while all phrasings express the same known answer. The external return belongs in the next history; counting the characters or tokens of that return does not obtain the policy's next-token entropy.

For a ranking or threshold decision, first determine which orders or outcomes are consistent with the probability information available for each history. If the decision remains open, assess whether obtaining logits or a sufficiently precise estimate could settle it at an acceptable cost. Record the histories and generated positions to which the data apply. A next-token distribution available at a saved prefix can be inspected before taking the next action. An estimator that needs K sampled positions must generate them, retain the resulting history and include that work in the allocation budget. The estimate becomes available after generating those positions. Reset an initial baseline for each fresh trajectory and retain its relation to any branched continuation. Comparing a new question with a cached baseline from an earlier question changes the measure.

If the reported probabilities leave mass `u` across `m ≥ 1` other outcomes, their contribution to entropy in bits is `−u log₂ u + u H(q)`, by writing each missing probability as `u qᵢ`. For zero mass the contribution is zero. With no further constraints, concentrating all positive mass on one outcome minimises the contribution since entropy is nonnegative. With strictly positive probabilities and more than one remaining outcome, every normalised share is strictly between zero and one, so `H(q)>0`. The same lower bound then gives a strict inequality. This can settle a strict threshold even when it coincides with the bound. Concavity of `−p log₂ p` makes equal division maximal. Thus the bounds differ by `u log₂ m`. Include the reported terms at both ends. To compare with a threshold set in nats, multiply both bounds in bits by `ln(2)`. For example, one bit is below 0.8 nats. Constraints on the missing probabilities can narrow these bounds.

A selected-token log-probability can suffice for a recorded action's importance ratio and still be insufficient for entropy. Suppose a four-outcome interface reports only that the selected outcome had probability 0.5. Its surprisal is one bit. If q is the normalized distribution over the other three outcomes, the complete entropy is `1 + 0.5*H_bits(q)`, with lower bound 1 bit and upper bound `1 + 0.5*log₂(3)` bits (about 1.79248125). Use the exact expression when deciding a close threshold. Both `(0.5, 0.49, 0.005, 0.005)` and `(0.5, 1/6, 1/6, 1/6)` fit the log, but their entropies differ. With only that same probability at two histories, either history can have higher entropy. For a ranking or threshold, first check what the available bounds decide. For a selected probability of 0.99, the entropy is at most `h₂(0.99) + 0.01 log₂(3) < 0.097` bits, where `h₂` is binary entropy. Every history with selected probability 0.5 has at least one bit, so this pair can be ranked from the recorded facts. If the needed comparison remains open, obtain a qualified estimate when worthwhile or use an allocation the evidence already supports.

##### Engineering.Reference:26.4.2.2 - Allocate attempts and reserve the work needed to finish them

Separate a count of complete training trajectories from resource limits such as generated tokens, tool calls and elapsed time. Set aside resources to finish and qualify the original attempts before admitting branches. For example, two extra trajectory places, six extra tool calls and an upper bound of three calls per continuation admit at most two new continuations. Now suppose only three calls remain. Those cover the full individual allowance for one continuation. Two can fit when their joint remaining demand is at most three and two trajectory places remain. Include retries, probability extraction and any pilot in the resource account. Shared prefixes may save work, but their existence does not bound the cost of their continuations. SYSE.51's budgeting principles help retain completion resources; the training sampler described here is a further selected construction.

One ARPO-inspired receiving rule starts N trajectories and reserves M−N of M complete trajectories for branches. Compare K initial positions with K positions after actual tool feedback. Save the post-reply state before measuring the continuation. Keep the observation and effects already incurred. Isolate subsequent actions, including those sampled for measurement. For the conference paper's literal normalization, define `delta_H = sum_t(H_after,t - H_initial,t)/V`, where V is vocabulary size. This is a scaled change, not the average over K. Choose alpha, beta and a threshold tau. For a first trial that admits only increases before any penalty, set tau equal to alpha and use a positive beta. Keep tau nonnegative when the penalty below is meant only to restrict admission. With a negative threshold, reducing the magnitude of a negative score can turn rejection into admission. With other thresholds, check on available histories which transitions would qualify before the reserved places run out. Compare the resulting training arrangements in §26.4.2.6. Branch from that state when `alpha + beta*delta_H > tau` and both count and resource capacity remain. This strict comparison gives a deterministic decision. For a randomized decision, compare a random draw with a branch probability in [0,1]. The two rules can make different decisions even when delta_H is zero.

To limit repeated allocation to a lineage, this application adds AEPO's proposed linear penalty. Let l count positive-change branches accepted along that lineage since the last measured transition with nonpositive delta_H or, if none, since the start. Start l at zero, use `score = (alpha + beta*delta_H)*max(0,1-0.2*l)`, and require score > tau. On accepting a positive-change branch, increment l for both the continued parent and its new child. If the change is positive and the branch is rejected, keep l unchanged on that lineage. Here, on a later measured transition with nonpositive delta_H, reset l to zero before computing the score. Any child accepted on that transition also starts at zero. This application chooses those counter and reset conventions. Keep counters per lineage; a fresh start uses a new counter. Finish existing attempts when capacity is exhausted; unused trajectory places may return to fresh starts only when those starts and their completion fit the remaining resources.

AEPO also proposes choosing the split with a pilot. With B available training trajectories after charging the pilot, its paper rule is `m_raw = B*sigmoid(beta*(H_root - H_tool_average))`; higher initial entropy favors fresh starts, and higher post-tool entropy favors branches. Specify comparable windows and the averaging rule. This example chooses `m = min(B,max(1,ceil(m_raw)))` and reserves B−m branch places. For B=16, beta=0.2, H_root=1 and H_tool_average=2 nats, m_raw is 7.202656, giving eight starts and eight branch places. The paper proposes the sigmoid as an allocation heuristic. Its separate linear information-gain proxy does not derive that rule.

The pilot must be affordable before it can inform that choice. Suppose the whole budget permits 48 calls, the completed pilot used three, and each retained training trajectory may require up to three further calls. A conservative count bound is now B=15, so the same rule gives seven starts and eight branch places. Reserving the individual maximum for sixteen trajectories plus that pilot takes 51 calls. With 45 remaining after the pilot, fifteen are covered on those bounds. If the budget rule reserves three calls per trajectory, the team can admit at most fifteen. Under a rule that allows sharing unused calls, ruling out sixteen takes a further argument. For example, if at least three of the sixteen paths can each finish in two calls while the others take three, those paths fit. To guarantee completion, bound the joint cost across the permitted continuations. For a tighter allocation, use qualified estimates of the resources each remaining continuation needs. When the pilot or probability extraction cannot fit, the fixed split remains an available baseline. The finite run below uses that fixed split and needs no pilot.

##### Engineering.Reference:26.4.2.3 - Execute the selected continuations and prepare their learning records

Use the same task `(n*m)+k` and exact calculator as in 26.4.1. For this run, the old policy selects multiplication with probability 0.9 and the unshifted answer `observed+k` with probability 0.5. Each choice is one generated position with a binary vocabulary. The first-position entropy is 0.325082973 nats; the answer-position entropy after the tool return is 0.693147181. With K=1 and V=2, delta_H is 0.184032104. The analytic policy supplies both full distributions; no sampled look-ahead or extra tool execution is needed to obtain them in this fixture.

Take M=4, N=2, alpha=tau=0.5 and beta=0.2. Two supplied draws, 0.2 and 0.95, select multiplication and addition on `(17,19,5)`. Execute those calls, obtaining 323 and 36. Each saved history now needs only an answer, so an additional continuation needs zero further tool calls in this task. Consider proposals from the first lineage, that same lineage again, and the second lineage. Their scores are 0.536806421, 0.429445137 after the first acceptance, and 0.536806421. Accepting the first and third proposals spends the two reserved places and avoids assigning both to the repeated lineage. Assess this trial priority against fresh starts or a fixed split on the receiving tasks.

Finish each original and its one child using answer draws 0.1 and 0.9. The executed finite environment supplies these records:

| Saved history | Continuation answer | Terminal reward from the task checker | Old probabilities of the two selected decisions |
| --- | --- | --- | --- |
| Multiplication returned 323 | 328 | 1 | (0.9, 0.5) |
| The same multiplication prefix | 329 | 0 | (0.9, 0.5) |
| Addition returned 36 | 41 | 0 | (0.1, 0.5) |
| The same addition prefix | 42 | 0 | (0.1, 0.5) |

Two calculator executions supplied four completed trajectories. Descendants of a saved prefix share the same draw and tool result, so their training records are dependent. For each branch, obtain its later observations and qualified feedback. When those are unavailable, the sampler has produced an allocation or a prefix, not a completed learning example. Return that missing execution or feedback before assigning the branch a reward.

Choose a mean over the two generated decisions of each of these four trajectories. Keep the actual return in the answer decision's history and exclude it from both the output loss and this denominator. Use the population-standard-deviation convention of 26.4.1: rewards `(1,0,0,0)` give advantages `(sqrt(3),-1/sqrt(3),-1/sqrt(3),-1/sqrt(3))`. The code uses zero advantages when reward dispersion is at most 1e-12, including equal rewards. This convention differs from a sample-standard-deviation implementation, which gives `(1.5,-0.5,-0.5,-0.5)`. Choose one with the learning rate and aggregation that consume it. Reweighting a shared prefix or retaining it only once also changes this construction; averaging descendant advantages is not generally equivalent under signed clipping and unequal lengths.

##### Engineering.Reference:26.4.2.4 - Select modulation and the backward operation separately

A later training checkpoint may differ from the sampling policy. For the same records, take current multiplication probability 0.9 and current unshifted-answer probability 0.65. Keep the old probabilities and reward advantages fixed. For each generated position let r be its current selected-action probability divided by its old selected-action probability. The ordinary contribution to the maximized objective is `min(r*A, clip(r,1-epsilon_low,1+epsilon_high)*A)`. Its sign matters: moving a negative advantage outside the minimum changes the operation.

An optional AEPO-inspired intervention forms `A_tilde = A*(1 + a*z_H)`, where z_H standardizes the current token-distribution entropy. Choose the population for standardization. Here it consists of all eight generated positions, with population standard deviation, a=0.2 and zero standardized values when the deviation is at most 1e-12. The current call and answer entropies are 0.325082973 and 0.647446639 nats, so their standardized values are −1 and +1. Their multipliers are 0.8 and 1.2. Calculate these values at the checkpoint and hold them fixed during differentiation, as with the advantages. Obtaining entropy for this operation is distinct from adding an entropy regularization term; an implementation must request the required probability information even when the regularization coefficient is zero.

The multiplier magnifies both positive and negative advantages at higher-entropy positions. A zero advantage stays zero. It can even reverse the reward signal: one zero-entropy position among one hundred positions with entropy log(2) has population-standardized value −10, giving multiplier −1 at a=0.2. This receiving construction stops the modulation branch whenever a multiplier is nonpositive. The unmodulated update remains available. A positive exponential multiplier, a bound or another normalization would be a separately chosen modification. This application chooses both the stop and the neutral treatment of tiny dispersion.

The second intervention changes how an upper-clipped positive term contributes to the update. Check that the recorded action has positive probability under both policies. If its current probability is zero, the stopped quotient below is undefined. Define `stop_gradient(r)` to return r's current numerical value while holding that denominator constant during differentiation. Replace the constant upper bound by `(1+epsilon_high)*r/stop_gradient(r)`. The complete term is:

```text
J_t = min(r*A_tilde,
          clip(r, 1-epsilon_low,
               (1+epsilon_high)*r/stop_gradient(r))*A_tilde)
```

Its forward value equals ordinary clipping at the checkpoint. Its backward operation differs. On the upper branch differentiate the numerator `r` while the denominator stays at its checkpoint value. Since `grad(r) = r * grad(log current_probability)`, the ratio cancels there and leaves the factor `1+epsilon_high`. Away from ties, the coefficient multiplying `A_tilde * grad(log current_probability)` is:

| Condition | Ordinary constant-bound clipping | Stopped-denominator upper bound |
| --- | --- | --- |
| A_tilde > 0 and r > 1+epsilon_high | 0 | 1+epsilon_high |
| A_tilde < 0 and r < 1−epsilon_low | 0 | 0 |
| Otherwise | r | r |

Check the implementation against the branch coefficients above. At a boundary, read the two formulas meeting there. Suppose the bounds are distinct. With positive adjusted advantage and the ratio at the upper bound b, ordinary clipping gives slope `A_tilde` from the left and zero from the right, measured against r. For the stopped denominator, hold its checkpoint value b fixed as r changes. The upper expression `b*r/b` then equals r on both sides. Both slopes are then `A_tilde`. With negative adjusted advantage near a positive lower bound a, the minimum selects the larger ratio because the multiplier is negative. Both rules give `A_tilde * max(r,a)` there, with slope zero from the left and `A_tilde` from the right. To get the slope with respect to log probability, multiply each slope with respect to r by r. Where slopes differ, specify the chosen update. The code in §26.4.2.5 uses the unclipped coefficient at equality. For a numerical check of a doubtful implementation away from a boundary, perturb the numerator within one branch, holding the stopped denominator and entropy weights fixed. Recomputing the stopped value at each perturbed point checks the ordinary forward function instead. The backward rule applies to every positive upper-clipped term, regardless of entropy. Entropy modulation can be enabled or disabled independently. This application uses neither an additional dual-clip rule nor a reference-policy penalty.

Keep the two clipping widths separate. For adjusted advantage −1.2, ratio 0.75, epsilon_low=0.2 and epsilon_high=0.28, the selected term is −0.96 and its gradient is zero. The lower test uses 0.8. Substituting the high width would test against 0.72 and incorrectly allow an update. This example follows the lower-width condition in AEPO's appendix and the displayed objective. For a positive advantage when the probability ratio exceeds the upper bound, the ordinary rule has a plateau while the selected backward alternative continues to reinforce it. Preserving that distinction does not establish which intervention improves the receiving task.

##### Engineering.Reference:26.4.2.5 - Run the finite construction and use the changed policy

The code executes the two calculator calls and four answer continuations, checks the results and constructs the reward-relative update. Its two bits are the selected generated positions; the actual return remains in their record and contributes no output term. It keeps the population convention, mean over eight terms, detached modulation and ascent rate 0.1 stated above. The repeated proposal is at the same saved prefix; its changed counter, rather than new probability evidence, changes admission. Terminal children need no further counter decisions in this fixture.

```python
from math import exp, log, sqrt

def sigmoid(z):
    return 1 / (1 + exp(-z))

def entropy(probabilities):
    assert all(p >= 0 for p in probabilities)
    assert abs(sum(probabilities) - 1) < 1e-12
    return -sum(p * log(p) for p in probabilities if p)

def standardized(values):
    mean = sum(values) / len(values)
    sd = sqrt(sum((x - mean)**2 for x in values) / len(values))
    return [(x - mean) / sd for x in values] if sd > 1e-12 else [0.0] * len(values)

old = (0.9, 0.5)  # Multiplication, then the unshifted answer.
request = (17, 19, 5)
baseline_H = entropy((old[0], 1 - old[0]))
after_H = entropy((old[1], 1 - old[1]))
delta_H = (after_H - baseline_H) / 2  # One position, vocabulary size two.

# Execute two starts. The exact calculator is retained external support.
roots = {}
training_calls = 0
for name, draw in (("A", 0.2), ("B", 0.95)):
    multiply = int(draw < old[0])
    n, m, k = request
    observed = n * m if multiply else n + m
    training_calls += 1
    roots[name] = {"bit": multiply, "observed": observed, "forks": 0}

# Only parent-lineage counters are needed before these terminal continuations.
reserve = 2
allocation = []
for name in ("A", "A", "B"):
    lineage = roots[name]
    score = (0.5 + 0.2 * delta_H) * max(0, 1 - 0.2 * lineage["forks"])
    accept = reserve > 0 and score > 0.5
    allocation.append((name, round(score, 9), accept))
    if accept:
        lineage["forks"] += 1
        reserve -= 1
assert [r[2] for r in allocation] == [True, False, True]
assert reserve == 0 and training_calls == 2

# Each saved prefix now has its original and one new continuation.
# Only answers remain in this fixture, so forks require no further tool call.
records = []
for name, prefix in roots.items():
    assert prefix["forks"] == 1
    for draw in (0.1, 0.9):
        answer_bit = int(draw < old[1])
        answer = prefix["observed"] + request[2] + (1 - answer_bit)
        records.append({
            "histories": (request, (request, ("call", prefix["bit"]),
                                    ("return", prefix["observed"]))),
            "bits": (prefix["bit"], answer_bit),
            "old_probabilities": (old[0] if prefix["bit"] else 1 - old[0],
                                  old[1] if answer_bit else 1 - old[1]),
            "answer": answer,
            "reward": int(answer == request[0] * request[1] + request[2])})
assert [r["reward"] for r in records] == [1, 0, 0, 0]

# A later training checkpoint, evaluated on the same old-policy records.
current = (0.9, 0.65)
logits = [log(p / (1 - p)) for p in current]
advantages = standardized([r["reward"] for r in records])
position_H = [entropy((p, 1 - p)) for p in current]
all_H = position_H * len(records)  # Eight generated positions; no return token.
z_H = standardized(all_H)

def update(modulate=False, follow_upper=False):
    count = 2 * len(records)
    gradient = [0.0, 0.0]
    objective = 0.0
    for i, record in enumerate(records):
        for j, bit in enumerate(record["bits"]):
            multiplier = 1 + 0.2 * z_H[2*i + j] if modulate else 1.0
            if multiplier <= 0:
                raise ValueError("Linear modulation would reverse or erase the signal")
            advantage = advantages[i] * multiplier
            p = current[j]
            probability = p if bit else 1 - p
            ratio = probability / record["old_probabilities"][j]
            objective += min(ratio * advantage,
                             max(0.8, min(1.2, ratio)) * advantage) / count
            if advantage > 0 and ratio > 1.2:
                coefficient = 1.2 if follow_upper else 0.0
            elif advantage < 0 and ratio < 0.8:
                coefficient = 0.0
            else:
                coefficient = ratio
            gradient[j] += coefficient * advantage * (bit - p) / count
    changed = [sigmoid(z + 0.1*g) for z, g in zip(logits, gradient)]
    return objective, gradient, changed

def act(probabilities, request, draws):
    n, m, k = request
    observed = n * m if draws[0] < probabilities[0] else n + m
    return observed + k + (0 if draws[1] < probabilities[1] else 1)

print("allocation", allocation)
for modulate, follow_upper in ((False, False), (True, False), (False, True), (True, True)):
    objective, gradient, changed = update(modulate, follow_upper)
    print(modulate, follow_upper, round(objective, 9),
          [round(x, 9) for x in gradient], [round(x, 9) for x in changed])
assert act(update()[2], (12, 13, 5), (0.5, 0.65)) == 162
assert act(update(True, True)[2], (12, 13, 5), (0.5, 0.65)) == 161
```

Each row starts from the same current checkpoint and uses the same old-policy records:

| Entropy modulation | Upper-bound backward operation | Mean forward value | New (multiplication, unshifted-answer) probabilities |
| --- | --- | --- | --- |
| Off | Ordinary clipping | 0.050518149 | (0.901291559, 0.649252595) |
| On | Ordinary clipping | 0.060621778 | (0.901034441, 0.649103026) |
| Off | Stopped denominator | 0.050518149 | (0.901291559, 0.651320527) |
| On | Stopped denominator | 0.060621778 | (0.901034441, 0.651584354) |

For the last row, the mean update direction is `(0.115470054,0.069715045)`. With ordinary clipping and no modulation it is `(0.144337567,-0.032836797)`. The successful unshifted answer is upper-clipped, while a failed unshifted answer contributes a negative term; this explains the ordinary answer probability's decrease in this batch. The alternative backward operation restores the successful term's positive contribution. The table also shows why equal forward values cannot identify the implemented backward operation.

Both changed policies use the calculator. With the new request `(12,13,5)` and stipulated draws `(0.5,0.65)`, the ordinary update returns 162, while the last row returns 161. Reset the request history and retain the chosen parameters and tool. This exhibits consumption of the finite update; the chosen draws and one conditional batch do not estimate effectiveness. The independent arithmetic operations, interface meanings and task checker are supplied capabilities. A language-model implementation must accumulate the selected generated-token contributions through its actual shared parameters, execute its optimizer and retain the support on which its later behavior depends.

Change the probability-access condition before generalizing the example. The binary full distributions above make its entropy calculations possible. If a four-outcome API instead supplies only selected probabilities, use the ranges consistent with those probabilities. Disjoint ranges settle an entropy ranking. Where both orders remain possible, the same data can still support recorded action ratios. Preserve the available outcome update or fixed allocation, and obtain the missing information only if the intended intervention justifies its cost. Change the branch history separately: the same measured delta_H can admit an unbranched lineage and reject another with l=1.

##### Engineering.Reference:26.4.2.6 - Compare another modulation and assess the complete arrangement

The direction and unit of entropy weighting are design choices. [AEM v3, 8 May 2026, §§3–5 and Algorithm 1](https://arxiv.org/abs/2605.00425v3) proposes a different one: average token entropy within each response ending before an environment transition, then compare those response averages across a prompt's rollout group. With range at least 0.1, min-max normalize the means to u, calculate `w = exp(-u/temperature)`, and divide each weight by the group's mean weight. Hold the resulting positive coefficients fixed and multiply a qualified advantage, using the same coefficient for the response's generated tokens. For example, retain the episode's terminal advantage on those positions; weighting it supplies no new judgement of that response's correctness. A range below 0.1 gives coefficients one. Select numerical stabilizers and response boundaries in the implementation.

For two response means 0.2 and 0.8 nats at temperature one, negligible stabilizers give coefficients 1.462117157 and 0.537882843. Advantages `(−1,+1)` become approximately `(−1.462117157,+0.537882843)`: the lower-entropy response receives stronger discouragement. Means 0.20 and 0.25 instead trigger the neutral case. This construction changes the measured unit, normalization population and weighting direction relative to the token-level linear choice above. Its source analysis uses a natural-gradient update while holding the visited-state distribution fixed; its practical proxy and shared-parameter setting retain limitations. A larger entropy, a positive coefficient or this later proposal's publication date cannot alone choose the better intervention for the receiving work.

To decide how the update changes, hold the records fixed and compare the contributions in the table. To assess actual gains, use evidence for the complete configurations on separate assessment tasks. Keep related prefixes together when splitting data. Hold the task, reward meaning, available tools and assessment procedure fixed when testing a sampler, modulation or backward change; vary those interventions separately before attributing a gain to one. To assess modulation with the alternative backward operation in use, compare rows three and four, then compare rows one and two for the ordinary operation. A gain in one pairing need not carry over to the other. Count pilot generation, probability extraction, failed attempts, training and later execution. Include successful alternatives and older required behavior, and keep a recoverable baseline. When repeated adaptive comparison has consumed the assessment cases, obtain a suitable new assessment basis. Revert or repair the relevant operation if it costs more without improving the required result or loses previously useful behavior.

Use this training construction when the training task calls for this kind of policy change and you can obtain the observations the intervention needs. SYSE.51 governs later allocation of inference effort; SYSE.50 needs its own qualified basis for deciding assistance. The measured token or response entropy here does not establish either an agent's need for help or how much Method structure it can acquire. Those questions retain their performer, representation, support and learning conditions.


#### Engineering.Reference:26.4.3 - Learn a strategy together with its execution

Use this application when an agent first chooses a way of solving a task and then makes decisions within that way. A promising strategy can initially be executed poorly. Rewarding only the average observed outcome may discard it; rewarding its best outcomes may instead favor luck. The engineer needs to decide what the strategy score estimates, learn the conditional execution, and examine the resulting complete policy.

The construction requires a policy that exposes a generated strategy, repeatable task starts, qualified outcome feedback, selected-action probabilities and access to update the policy. If the agent has only one undivided output, [26.4.1](28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference2641---learn-from-interleaved-actions-and-observations) supplies the outcome update without requiring a new plan variable. A known adequate controller can also settle the task without training.

[StraTA v2, §§3–4](https://arxiv.org/pdf/2605.06642v2) supplies the combination used here: generate several natural-language strategies from the initial task, keep each strategy fixed during its executions, compare strategies across that task, compare actions within each strategy, and train both. The plan is an input to execution. If observations require changing it during an episode, obtain a revision operation through [SYSE.47](../syse/69-syse-47---construct-and-revise-an-agent-s-execution-procedur.md); the fixed-plan construction does not perform that revision.

##### Engineering.Reference:26.4.3.1 - Choose what the strategy score is meant to improve

Begin with the later use. If deployment makes one attempt, evaluate its expected return under the execution policy available then. If deployment selects the best of several attempts, retain those attempts, selection facilities and costs in the comparison. Training can use an optimistic score to explore a strategy whose execution may improve, while the receiving assessment still measures ordinary single-use performance.

For each task, generate N strategy decisions. For each sampled strategy, reset the task and execute M continuations under the same frozen old policy. Retain the generated strategy once, the M execution histories, their outcomes and their old action probabilities. A shared strategy followed by M continuations is one sampled strategy with M conditional executions. Resetting must restore the relevant environment as well as context; a repeated mutation against a live service is not such a reset.

Select the strategy statistic. The mean over all M outcomes estimates performance under the sampled execution arrangement. StraTA instead averages the best K outcomes to emphasize promising execution. Declare an integer `1 <= K <= M`. If K is derived from a fraction, specify rounding and reject an empty selection: [StraTA's implementation](https://github.com/xxyQwQ/StraTA/tree/592238b7dfd6fb51566cbd631be9c97b6fa34915) uses `int(delta*M)`, which can select zero outcomes.

The top-K statistic combines execution opportunity, uncontrolled variation and selection over attempts. Could a strategy with worse expected single-use return regularly win this comparison? For binary rewards let W count successes in its M trials. The score is `min(W,K)/K`, since each success fills one of the K places until they are full. Against a fixed score b below one, it wins exactly when `W > K*b`. It always beats a negative score and cannot beat a score of one or higher. For `0 ≤ b < 1`, what can we tell before another rollout?

Let j be the first whole number above `K*b`. Add the success probabilities of the M attempts to get the expected number of successes s. Each win takes at least j successes, so the chance of winning is at most `s/j`. Without a win there are at most `j − 1` successes. Winning can add at most `M − j + 1` above that ceiling. Thus the win probability is at least `(s − j + 1)/(M − j + 1)`. Use these bounds within the range zero to one. They need no independence. For a closer comparison ask what makes attempts succeed or fail together. If you know the distribution of W, add the probabilities for counts from j through M. To recover these from a joint law, group the possible sequences of successes and failures by their counts and sum their probabilities within each group. For the fixed score b with `j = 1`, one success is necessary and sufficient to win. Any one attempt’s success probability is then a lower bound. If attempts are independent, subtract the product of their failure probabilities from one to obtain the win probability. A reset can leave all attempts exposed to the same mistaken premise. If the competing score also varies, sum or integrate over the joint outcomes on which the first score exceeds the second. For an advantage of +1 in the two-strategy update below, count only outcomes where that gap exceeds twice the stated tolerance.

**How does winning affect the update?** With exactly two strategies and one score for each, the scores lie equally far from their mean. The population standardisation below gives the winner +1 and the loser −1 when half the gap exceeds the stated tolerance. Otherwise both receive zero. Thus the mean strategy advantage of the first is its probability of a win beyond that threshold minus its probability of such a loss. How the learned policy changes also depends on how the update uses these advantages (§26.4.3.2). A strategy can win more often even though a single attempt has lower expected value. To interpret a favorable tail as something the learner can acquire, obtain a discriminating intervention or a qualified consequence model. [MMP.8.SD:4.2 through MMP.8.SD:4.4](../../foundational-thinking-dpf-suite/mmp/15-mmp-8-sd---construct-a-sequential-decision-model-from-inform.md#mmp8sd42---construct-how-an-action-changes-the-world-and-the-available-information) compares actions with their available continuations. [FPF C.40:4.7](../../../sections/09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c4047---develop-a-way-by-what-its-use-produces) calls for assessing each strategy with the training it could actually receive. Specify the learning procedure and allowance. Where the model and update rule determine the later policy or its value, derive the comparison on that basis. For a claim about training actually achieved, use relevant training and assessment records or carry out the missing work.

##### Engineering.Reference:26.4.3.2 - Construct the two learning comparisons

Let `R_ij` be execution j's reward under strategy i, and `B_i` its chosen strategy statistic. Standardize the N values B to obtain strategy advantages `A_strategy_i`. Separately standardize the M rewards within each strategy to obtain `A_action_ij`. This application uses population standard deviations and zero advantages when dispersion is at most `1e-12`. A group with no variation supplies no relative preference. Did the sampler try different choices? Would the checker distinguish the outcomes that matter? Could another eligible choice make a difference under the same starting conditions? Use the reward rule or available outcomes first. Repair a checker that overlooks a relevant difference. Seek a further outcome where it could settle an open comparison. Keep a supported tie.

For each recorded decision, divide its current probability by its fixed old probability, conditional on the same history. The strategy history contains the initial task. An execution history also contains its fixed strategy and any observations already received. Future outcomes enter the learning signal after execution, not the earlier decision input. Use the observation mask and historical conditioning of 26.4.1.

The finite construction below has one generated strategy position and one action position. Its complete surrogate is:

```text
f(r, A) = min(r*A, clip(r, 0.8, 1.2)*A)
J = mean_over_N_strategies[f(strategy_ratio, A_strategy)]
  + mean_over_N_strategies[
      mean_over_M_executions[f(action_ratio, A_action)]
    ]
```

Maximize J, keeping the two groupings intact. Their coefficients are both 1 here, with no reference-policy penalty. For a token implementation of this application, replace each strategy term by the mean of f over that strategy's generated tokens, and each execution term by the mean over all its generated action tokens. External observations condition later tokens and contribute no optimized position. This reduction gives each strategy and each of its completed executions the stated weight. The source trainer's per-step, token-sum reduction is a different choice when lengths vary; use the weighting of the implementation you select for the comparison.

##### Engineering.Reference:26.4.3.3 - Generate attempts, update and use the result

Consider two supplied strategies P and Q, each admitting actions a and b. In the qualified deterministic fixture, P,a returns 1, P,b returns 0, and either Q action returns 0.4. Three independent logits determine `p=Pr(P)`, `s=Pr(a|P)` and `t=Pr(a|Q)`. All start at zero, so the probabilities are 0.5. The choices and their meanings are supplied capabilities; the learner changes how often it selects them.

The code uses declared draws to generate P and Q once each and four executions per strategy. Those draws make the finite calculation reproducible; they are not a random-sample performance assessment. With K=2, P's outcomes `(1,0,0,0)` give strategy score 0.5 and Q's `(0.4,0.4,0.4,0.4)` give 0.4. Strategy advantages are `(+1,-1)`. P's action advantages are `(sqrt(3),-1/sqrt(3),-1/sqrt(3),-1/sqrt(3))`; Q's are zero.

```python
from math import exp, sqrt

def sigmoid(z):
    return 1 / (1 + exp(-z))

def standardize(xs):
    mean = sum(xs) / len(xs)
    sd = sqrt(sum((x - mean)**2 for x in xs) / len(xs))
    return [(x - mean) / sd for x in xs] if sd > 1e-12 else [0.0] * len(xs)

def outcome(plan, action):
    return float(action == "a") if plan == "P" else 0.4

old_z = [0.0, 0.0, 0.0]
old = [sigmoid(z) for z in old_z]
task = "one P/Q task with the supplied action meanings"
groups = []
for draw in (0.2, 0.8):
    plan_bit = int(draw < old[0])
    plan = "P" if plan_bit else "Q"
    slot = 1 if plan_bit else 2
    group = {"bit": plan_bit, "history": task, "slot": slot,
             "old": old[0] if plan_bit else 1 - old[0], "runs": []}
    for action_draw in (0.1, 0.7, 0.8, 0.9):
        bit = int(action_draw < old[slot])
        action = "a" if bit else "b"
        group["runs"].append({
            "history": (task, plan), "bit": bit, "action": action,
            "old": old[slot] if bit else 1 - old[slot],
            "reward": outcome(plan, action)})
    groups.append(group)

K = 2
assert all(1 <= K <= len(g["runs"]) for g in groups)
scores = [sum(sorted((r["reward"] for r in g["runs"]), reverse=True)[:K]) / K
          for g in groups]
plan_advantages = standardize(scores)
for g in groups:
    g["advantages"] = standardize([r["reward"] for r in g["runs"]])

def term(probability, bit, old_selected, advantage):
    selected = probability if bit else 1 - probability
    ratio = selected / old_selected
    value = min(ratio * advantage, min(1.2, max(0.8, ratio)) * advantage)
    saturated = ((advantage > 0 and ratio > 1.2)
                 or (advantage < 0 and ratio < 0.8))
    derivative = 0.0 if saturated else ratio * advantage * (bit - probability)
    return value, derivative

def objective_and_gradient(zs):
    ps = [sigmoid(z) for z in zs]
    total, gradient = 0.0, [0.0, 0.0, 0.0]
    for g, advantage in zip(groups, plan_advantages):
        value, derivative = term(ps[0], g["bit"], g["old"], advantage)
        total += value / len(groups)
        gradient[0] += derivative / len(groups)
        for record, action_advantage in zip(g["runs"], g["advantages"]):
            value, derivative = term(ps[g["slot"]], record["bit"],
                                     record["old"], action_advantage)
            weight = 1 / (len(groups) * len(g["runs"]))
            total += weight * value
            gradient[g["slot"]] += weight * derivative
    return total, gradient

_, gradient = objective_and_gradient(old_z)
new_z = [z + 0.3 * g for z, g in zip(old_z, gradient)]
new = [sigmoid(z) for z in new_z]

def use(ps, draws):
    plan = "P" if draws[0] < ps[0] else "Q"
    slot = 1 if plan == "P" else 2
    action = "a" if draws[1] < ps[slot] else "b"
    return plan, action, outcome(plan, action)

def expected_return(ps):
    return ps[0] * ps[1] + (1 - ps[0]) * 0.4

assert use(old, (0.52, 0.51)) == ("Q", "b", 0.4)
assert use(new, (0.52, 0.51)) == ("P", "a", 1.0)
assert standardize([0.4] * 4) == [0.0] * 4
print(gradient)
print(new, expected_return(old), expected_return(new))
```

The gradient is `(0.5,sqrt(3)/8,0)`. One ascent step of 0.3 gives `(p,s,t)=(0.5374298453,0.5162322701,0.5)`. The complete policy's expected single-use return under the supplied model increases from 0.45 to 0.4624666909. The later run uses both the changed strategy probability and the changed conditional action probability. One can choose P,a directly from the known deterministic table. The update illustrates how strategy and execution probabilities change together.

This run consumes two strategy generations and eight task executions before the two displayed later executions. A language-model trial must also budget generated tokens, resets, feedback and any selected judges. [26.4.2](28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference2642---allocate-training-attempts-and-select-the-update) makes that allocation explicit. Embedding-based strategy selection or a self-judge adds its own computation and qualification; neither facility is needed by this finite version. Continue training with the current-to-old ratios and chosen clipping rule, refreshing rollout policy and experience when required by the recipe.

##### Engineering.Reference:26.4.3.4 - Change the inference when success is not controllable

Now suppose qualified environment evidence establishes that under either choice of action in P, the reward is 1 with probability 0.25 and 0 otherwise, even when the choice rule changes. Q still returns 0.4. Assume also that the recorded sequence of rewards is possible under this model, as it would be with independent draws across resets. The top-half update remains numerically the same. For a single use, weight each strategy’s return by its chance of selection. This gives `U=0.25*p + 0.4*(1-p) = 0.4-0.15*p`, so the expected return falls from 0.325 to 0.3193855232. Changing P's action distribution cannot raise its success probability under this model.

For this changed task, compare strategy values 0.25 and 0.4. At the old equal mixture, their credits are −0.075 and +0.075. A plan-only expected-credit update has gradient −0.0375 for the plan logit; a separate first step of 0.3 gives `p=0.4971875297` and `U=0.3254218706`. This alternative update starts from the original policy. Averaging all four recorded outcomes would also favor Q here, but observations from one small group alone cannot establish either consequence model.

If control over success is unresolved, what could change its probability? Trace the alternatives through the model and the available records. Use the optimistic score for exploration only if the prospect justifies the expense and the cost is bounded. For a remaining decision that a permitted comparison could settle, hold the plan fixed and vary the action over comparable fresh starts. Do the outcomes vary with the action as the proposed model predicts? Account for chance variation and assess the resulting learner on the intended later use. Retain the uncertainty if the available experiment cannot distinguish the models. Improved execution after a learning intervention, reproduced under suitable task conditions, can support a learnability claim that a maximum observed reward cannot.

For a shared language model, strategy and execution updates can interfere through shared parameters even though the loss has separate groups. Compare the complete trained policy, older useful behavior and resource cost through SYSE.45:4.4. Reopen the affected construction when the plan stops matching current observations, the outcome checker rewards a proxy, or the later work changes from one attempt to best-of-many selection.



#### Engineering.Reference:26.4.4 - Learn actions whose value persists across sessions

Use this application when a present action costs effort but changes information that the agent can use after the current session ends. Consulting an expert may lose on today's reward and save later work; an obsolete or incorrect retained answer can cause later failures. To train that choice, include the continuation made possible by the resulting memory.

The immediate target here is a policy parameter controlling whether to consult. The consultation supplies an answer, a memory operation retains it, and a later controller uses it when applicable. [SYSE.50](../syse/72-syse-50---construct-and-calibrate-an-agent-s-assistance-poli.md) qualifies the help and its availability; [SYSE.43](../syse/65-syse-43---maintain-external-memory-for-continuing-work.md) supplies retained information and its further use. Parameter learning uses SYSE.45 and CMP.7. Storing a new answer can change later performance while the policy weights stay fixed. Train the consultation policy only when the expected benefit of changing when it consults warrants the work.

##### Engineering.Reference:26.4.4.1 - Obtain continuation credit at the session boundary

Select the horizon and reward meaning through MMP.8.SD. A session boundary may clear working context while retaining memory. Save the information needed to continue: memory contents and applicability, the next-session information already available, remaining resources and horizon. Two identical text memories can have different values when one has more opportunities for use or a different validity condition. Reset only what the intended later arrangement resets.

Freeze an old policy. For an undiscounted finite horizon with known transition and reward laws, work back from terminal value zero. For each action and possible successor, add the immediate reward to the successor value, then average over outcomes and the old policy’s choices. For training on recorded experience use suitable multi-session attempts or obtain missing ones, retaining the actions taken, observations, memory transitions and task rewards. From each relevant boundary state, obtain the old policy's remaining return: execute continuations from a saved state when resets are possible, evaluate a qualified transition model, or fit a value estimator to observed state/return-to-go pairs. Include the cost of obtaining these values. A changed query population or unavailable reset can require another estimator or a narrower conclusion.

For an undiscounted finite horizon, the session signal used by [AGILE, NeurIPS 2024, Appendix A](https://proceedings.neurips.cc/paper_files/paper/2024/file/097c514162ea7126d40671d23e12f51b-Paper-Conference.pdf) has the form:

```text
session_signal = observed_session_reward
               + V_old(after_state) - V_old(before_state)
```

Here `V_old(state)` is expected remaining reward under the frozen old continuation, and terminal value is zero. The after-state includes the memory the session produced. Subtracting the before-value compares the session with the old policy from the same starting condition. Estimate and freeze these quantities for the selected update. Approximation error can reverse a small advantage. Use available error bounds or check predictions against separate continuations from comparable states. Vary the two values together within the supported uncertainty. Can the signal change sign or the preferred action change? Distinguish a test on sampled states from a bound for every state.

Partition the collected attempts into sessions with those boundary states. Supply the signal to the generated decisions in the session, preserving their historical inputs and old probabilities. Use a specified update, such as the clipped generated-position mean in [26.4.1](28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference2641---learn-from-interleaved-actions-and-observations), then recollect experience or refit values as the selected training procedure requires. Sessions remain related through retained state; cutting the transcript into pieces does not make their observations independent. For a per-step discount `gamma` and `d` elapsed steps, count the first reward at weight one and each following reward at `gamma` times the preceding weight. Add `gamma^d * V_old(after_state)` to that discounted sum before subtracting the before-value. Use a discount for actual elapsed time if that is how the criterion is defined.

##### Engineering.Reference:26.4.4.2 - Execute continuations, obtain a first update and retain its result

An engineer training a controller wants to know whether paying for advice today helps on a later task after the working context has been cleared. Compare the immediate gain and cost with the value of the state that each choice leaves for the next session. For each first action, establish which tasks can follow each state it can leave. Compare overall consequences using the joint distribution of states and later tasks under that action (MMP.8.SD §4.2, §26.4.4.3 below). Here the later tasks have the same distribution under either choice. The following two-session calculation lets the engineer change how often an answer can be reused and see whether the preferred first action changes. In either session, the supplied self-answering operation succeeds with probability 0.75. Consulting in the first session obtains a correct answer at cost 0.3 and stores a verified entry. Only this action writes memory. After context reset, the second question is related with probability 0.4. Here a related question is one to which the stored answer applies unchanged. A fixed controller reuses it on such a question and answers independently otherwise. There are no other costs or discounts. The learned logit controls only the first consultation probability, initially 0.5; answer generation, retrieval and applicability recognition are supplied operations.

The code obtains future values by executing a declared population of twenty continuations from each of two boundary states: empty memory and retained verified entry. Eight questions are related and twelve are new. Each block of four supplied self-answering outcomes has three successes. The resulting continuation means are 0.75 and 0.85. All repetitions of each boundary state have the same future law in this fixture, so one set of twenty continuations can supply that state's estimate. Count the forty continuations as additional training work. Each later use of an estimate relies on the same twenty continuations from that state.

```python
from math import exp

def sigmoid(z):
    return 1 / (1 + exp(-z))

def first_session(consult, self_draw):
    # The fixture's expert is correct; only consultation stores its answer.
    memory = {"related": "verified answer"} if consult else {}
    reward = 0.7 if consult else float(self_draw < 0.75)
    return reward, {"memory": memory, "context": (), "remaining": 1}

def continue_session(state, query, self_draw):
    assert state["context"] == () and state["remaining"] == 1
    if query in state["memory"]:
        return 1.0
    return float(self_draw < 0.75)

def construct_update(related_count):
    assert 0 <= related_count <= 20 and related_count % 4 == 0
    self_draws = (0.1, 0.3, 0.6, 0.9)
    future_cases = [
        ("related" if i < related_count else "new", self_draws[i % 4])
        for i in range(20)]
    records = []
    for i, action_draw in enumerate((0.1, 0.2, 0.3, 0.4, 0.6, 0.7, 0.8, 0.9)):
        bit = int(action_draw < 0.5)
        reward, after = first_session(bool(bit), self_draws[i % 4])
        records.append({
            "history": ("first question", "empty memory", "two sessions left"),
            "bit": bit, "old_probability": 0.5, "reward": reward, "after": after})
    # These two state classes are equivalent within each class in this fixture.
    after_states = {r["bit"]: r["after"] for r in records}
    values = {
        bit: sum(continue_session(state, query, draw)
                 for query, draw in future_cases) / len(future_cases)
        for bit, state in after_states.items()}
    targets = [r["reward"] + values[r["bit"]] for r in records]
    before_value = sum(targets) / len(targets)
    signals = [target - before_value for target in targets]
    # One initial ascent step at the unchanged rollout policy; ratios equal 1.
    gradient = sum(a * (r["bit"] - 0.5)
                   for a, r in zip(signals, records)) / len(records)
    probability = sigmoid(0.3 * gradient)
    return probability, gradient, values, before_value, records

new_probability, gradient, values, baseline, records = construct_update(8)
assert abs(values[0] - 0.75) < 1e-12
assert abs(values[1] - 0.85) < 1e-12
assert abs(baseline - 1.525) < 1e-12
assert abs(gradient - 0.0125) < 1e-12

def use(probability, action_draw, future_query_draw, self_draws):
    consult = action_draw < probability
    first_reward, after = first_session(consult, self_draws[0])
    query = "related" if future_query_draw < 0.4 else "new"
    second_reward = continue_session(after, query, self_draws[1])
    return consult, bool(after["memory"]), first_reward + second_reward

assert use(0.5, 0.5005, 0.2, (0.9, 0.9)) == (False, False, 0.0)
assert use(new_probability, 0.5005, 0.2, (0.9, 0.9)) == (True, True, 1.7)
without_recurrence = construct_update(0)
assert abs(without_recurrence[1] + 0.0125) < 1e-12
print(new_probability, gradient, values, baseline)
print(without_recurrence[:4])
```

The eight first-session records contain four consultations and four self-answers. Their mean immediate rewards are 0.7 and 0.75. Adding the estimated continuation yields conditional total values 1.55 and 1.5; their equal old mixture is 1.525. The code centres the signals on this balanced empirical mixture. For sampled training data, select and qualify the value and baseline estimators used by the trainer. The balance in this example does not establish that a sample-based estimator is unbiased.

The gradient 0.0125 changes the consultation probability to 0.5009374989. Under the stated law, expected two-session return changes from 1.525 to 1.5250468749. The displayed later runs use draws near the changed decision boundary to expose the changed action and subsequent use of retained memory. They estimate no empirical improvement rate. The initial training run uses eight first sessions, including four consultations, and forty future continuations; the two later runs add four sessions and one consultation. The separate no-recurrence construction repeats those 48 training sessions under its changed condition.

The updated probability persists into the later run; context clears at the boundary and the stored answer persists. Distinguish the policy update, retained memory and cleared context when attributing a change in performance. If the experiment also removes the expert or changes memory retrieval, include those conditions in the comparison.

##### Engineering.Reference:26.4.4.3 - Recalculate recurrence and the reliability of help

When no later question is related, both after-states have continuation value 0.75. Consulting then totals 1.45 and self-answering 1.5. The code performs a separate update from the original probability, with gradient −0.0125 and result 0.4990625011. Repeatedly paying for information that will not be used has no future benefit in this model. A different horizon, retention cost or query population changes the same continuation calculation.

Now suppose consultation is correct with probability `q`, its answer is stored without verification, and the controller reuses it whenever the later question is related. Related questions in this model have the same correct answer. Reuse carries an error forward just as it carries a correct answer. Let `r` be the probability of a related question, `c` the consultation cost, and `s` the success probability of answering unaided on either date, including a new question after consultation. The added value of reuse depends on how often the later question is related *and* the stored answer is correct. Denote this joint probability by `u`.

```text
value_self = 2*s
value_consult = q - c + u + (1-r)*s
max(0, q+r-1) <= u <= min(q, r)
```

If consultation is as reliable when the later question is related as it is overall, `u=r*q` and the advantage is `(1+r)*(q-s)-c`. With `s=0.75, r=0.4, c=0.3, q=0.9`, that assumption gives 1.41 for consultation. Even without it, the possible joint probabilities run from 0.3 to 0.4. The resulting values range from 1.35 to 1.45, all below the unaided value of 1.5. At cost 0.2 the range would be 1.45 to 1.55. Then the dependence could decide the choice. To estimate `u`, start with comparable consultations, including ones whose answers were never reused. Check the original answers independently. For each consultation use the later task and its rule for reuse to establish whether the earlier answer applied, even if it was never retrieved. Count cases with both an applicable later use and a correct original answer against all eligible consultations, allowing for missing follow-up. If retrieval can fail, include what happens after a miss before using this estimate to value the service. These bounds follow because the two events can overlap by at most the smaller marginal probability, and their union has probability at most one. This fixture stores unverified information. Use its feedback and memory transitions. Verification before storage has its own accuracy, cost and possible rejection. Expiry or changed applicability also changes the retrieval rule. SYSE.50 supplies the help qualification and SYSE.43 the corresponding retention/use repair.

When the consultation advantage is small compared with plausible value-estimation error, retain a supported baseline or obtain a discriminating continuation sample if its value warrants the work. Qualification of the expert alone cannot settle recurrence, and accurate recall cannot make an inapplicable answer useful.

##### Engineering.Reference:26.4.4.4 - Choose a different estimator or a different learned memory operation

AGILE Appendix B.4 uses a heuristic instead of an estimated continuation value: when a later similar question exists in the training sequence, give bonus `beta/(n+1)`, where n counts previous similar stored questions. For a training sequence with a known later recurrence, beta=0.1 and n=0 give a consultation proxy of 0.8 against 0.75 for answering independently. With n=3 the proxy is 0.725. With no recurrence it is 0.7. Before the second question is known, n=0 and the original recurrence probability of 0.4 give an expected proxy of 0.7 + 0.4 × 0.1 = 0.74. The proxy then favours answering independently. The two-session calculation favours consultation because reuse raises the chance of a correct second answer from 0.75 to 1 when the question recurs. The bonus encodes recurrence and repetition. It does not measure the gain obtained in a later session. Use it as an alternative to the value construction, or derive a justified combined objective; adding it to an already credited future benefit would count that presumed benefit twice. Later questions can supply training labels while remaining unavailable during live action selection.

AGILE's historical construction explains the session-value connection. Its [released runner](https://github.com/bytarnish/AGILE/tree/8213312983e8ba6787fd854b87d83b2776166884) supplies dataset-correct consultation answers and cached reflection; that repository edition does not supply the Appendix A PPO trainer. A receiving implementation must provide the selected optimizer and any uncached reflection operation it requires. Compare a direct decision rule when the relevant consequence model is already known, as it is in the finite fixture.

If the target is learning how to extract facts and edit persistent memory, [Memory-R2 v1, §§3–4 and Appendix A](https://arxiv.org/pdf/2605.21768v1) offers a different controlled-feedback construction. A shared model performs extraction and memory editing with different prompts. A fixed answering module evaluates the resulting memory on gold questions whose evidence is attributed to sessions. The construction proceeds as follows:

1. Generate several full memory-construction trajectories from the same conversation. Cache each pre-session memory. Evaluate each terminal memory on the question subsets associated with each session, subtract the selected memory-size penalty, and standardize these rewards across full trajectories separately for each session.
2. Select sessions for additional local trials. For each, choose one cached pre-session memory as the common starting point and generate several new executions of that session. Evaluate their resulting memories on that session's question subset, with the same reward meaning at the local horizon, and standardize within this local group.
3. Assign each extraction or editing step the advantage from its own global or local group. Keep old and current probabilities for its generated tokens and the histories in which they were generated. Train the shared model using the selected step reduction below; preserve the global branch because the session-local questions do not assess every later consequence.
4. Begin with an affordable shorter horizon, retain a candidate selected using separate validation, and extend the number of sessions when the resulting memory operations support that use. The source uses 8, then 16, then 32 sessions; another task needs its own justified allowance.

The source reward uses mean answer F1 on the selected question subset. Its size penalty is `max(0, memory_tokens - alpha*cumulative_input_tokens) / cumulative_input_tokens`, scaled by `lambda_comp` and subtracted from that F1. Global rewards use terminal memory and terminal input length; local rewards use the selected session's resulting memory and cumulative length through that session. Obtain nonempty evaluable question subsets and positive input length, or select a specified handling rule before computing this reward. Each advantage subtracts its own group's mean and divides by its standard deviation plus a chosen positive stabilizer. For a receiving implementation, use the population standard deviation and retain that convention with the learning rate; equal group rewards then yield zero advantages.

Memory-R2 also changes the reduction. For a generated step u it forms `rho_u = exp(mean_generated_tokens(log p_current - log p_old))`, a geometric mean of token ratios, and assigns the group's advantage to that step. Define `f_epsilon(r,A)=min(r*A,clip(r,1-epsilon,1+epsilon)*A)`. Its dual-clipped reward surrogate is `f_epsilon(rho_u,A)` for nonnegative A and `max(f_epsilon(rho_u,A),c*A)` for negative A, with `c>1`. Minimize the negative mean of those step terms over both branches, minus `beta_ent` times mean token entropy, plus `beta_kl` times mean token KL divergence from the selected reference policy. Keep that reference distinct from the rollout policy supplying the old probabilities. This differs from averaging individually clipped token terms in 26.4.1. Choose the clipping, regularization, group sizes and local selection probability. The local selection probability changes both computation and the influence of local feedback.

This branch needs memory snapshots, a fixed answerer, gold answers with session-evidence attribution, and extra rollouts. With n full trajectories of T sessions and m local executions for each of b selected sessions, it uses `n*T + m*b` session executions before feedback costs. The local comparison isolates alternatives from one starting memory. Different actions normally produce different later states. Full-trajectory learning can use those later outcomes even when the states diverge. Choose local trials for what they can tell you about a particular edit. For instance, trace a missed question to the session that supplied the evidence. From the saved memory before that session, could a different edit retain what the answer required? Inspect later memories for subsequent loss. Keep the full-horizon comparison.

Choose among a qualified value estimate, a heuristic and controlled memory trials according to the target operation, available observations and whole development cost. The learned consultation choice and the learned memory editor need different action records and feedback even when both serve later information use. Assess the resulting complete arrangement through SYSE.45:4.4, including stale entries, changed questions, fallible help and older useful behavior.



#### Engineering.Reference:26.4.5 - Transfer a procedure through teacher-guided learning

Use this application when repeated prompting, planning or expert assistance supplies a useful procedure, and the engineer needs to obtain a policy that can perform its decisions with less recurring guidance. Copying a final answer can lose the response to an intermediate observation. Copying every teacher decision can instead preserve an error. Choose what the student can learn from the available histories and feedback, compute the resulting update, then execute the changed policy with its retained support.

The construction needs qualified interaction records, access to change the student's parameters and an executor for subsequent trials. Ordinary Python, probabilities and differentiation are sufficient for the finite example below. A known direct rule can settle the example more cheaply; use learning in a receiving task only when its development and later-use costs warrant it. When the intended change is an external workflow or reusable instruction, follow SYSE.47 or SYSE.48 instead.

[FPF C.40:4.7](../../../sections/09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c4047---develop-a-way-by-what-its-use-produces) supplies the loop of executing the student, obtaining teaching targets on its reached histories, fitting it and executing again. [CMP.7](../../foundational-thinking-dpf-suite/cmp/15-cmp-7---construct-a-learner-from-examples-and-feedback.md) constructs the learner; CMP.6 supplies finite update calculation. [MMP.8.SD](../../foundational-thinking-dpf-suite/mmp/15-mmp-8-sd---construct-a-sequential-decision-model-from-inform.md) determines which information is available before each decision. The additional work here is selecting and connecting hard targets, teacher distributions, outcome feedback and changes to the teaching arrangement.

##### Engineering.Reference:26.4.5.1 - Recover the procedure and the observations it needs

Suppose an assistant must report the checked status of a job. A read-only service returns `pending` or `committed`. A report of completion requires the latter observation; a request to inspect the job is not that observation. If the supplied interface has become obsolete, it returns `schema_error`. A supported recovery can obtain the current interface and inspect again.

The external teacher can demonstrate three useful executions:

- inspect → pending → report pending;
- inspect → committed → report complete;
- inspect → schema error → obtain the current interface → inspect again → pending → report pending.

Retain the schema error and its successful recovery in the third execution. Its failed call produced information that the later decisions use. Repeating that call indefinitely, inventing a committed response or labelling its old observation as the result of a different action would change the procedure. Qualify the demonstrated decisions against the service contract and records, including where the information came from. A correct final report alone does not qualify an invented explanation or a leaked answer.

For a larger teacher arrangement, run its configured planner, executor and checking contributions; retain the decisions in order and the observations returned by the execution. To select recurring decisions to teach, compare the histories up to each choice. Look for a difference in the earlier observations that could justify the teacher’s different choices. Set the information aside. Group histories by everything the student could still know at that choice. To reproduce a particular teacher decision, would the required action differ within a group? To reproduce a distribution at each history (§26.4.5.2), compare the probabilities of each available action within the group. Different draws from one distribution need no additional distinguishing input. Different distributions do if the student must match each of them. For task success, look for one action per group and a rule for continuing from it that would meet the task throughout on the information available then (C.40 §4.7). If none exists, restore a way to distinguish the cases or change the task or support. To assess how the current policy actually responds to withholding the information, use existing evidence or a suitable replay. Use evidence from the original attempt for a claim about what the teacher actually used. Check whether the student will have the information or can obtain it in time. Include any needed decision to seek it. [Chain-of-Agents v1, §§3–5](https://arxiv.org/pdf/2508.13167v1) serializes role-labelled contributions for supervised fitting, followed by a separate reward-learning stage. Its observation tokens condition later decisions but receive no direct prediction loss. The fitted model still uses a runner, tools and prompts; its web arrangement also retains an external summarizer. Role tags inside one policy therefore describe generated functions, not independent performers or transferred organizational authority.

Use [26.4.1](28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference2641---learn-from-interleaved-actions-and-observations) for the ordered-history and observation-mask construction. Preserve a correct recovery when qualifying demonstrations; choose any minimum-length, reflection or success filter for the receiving behavior. CoA's reported filters and configurations are research choices. Its published script and paper differ on web training durations, and one displayed investigation retrieves an evaluation dataset's answer. Reconcile the intended run and evidence provenance before using those records to demonstrate independent investigation or a faithful procedure.

The job-status example uses four decision histories. It groups histories only where the stipulated service contract makes the current state sufficient: inspections are read-only, no effect remains pending from an earlier failed call, and the recovered interface supplies the same status meaning.

| History available to the policy | Choice 1 | Choice 0 | Qualified demonstrated choice |
| --- | --- | --- | ---: |
| Start, before a status return | Inspect status | Claim completion without checking | 1 |
| A current pending return | Report complete | Report pending | 0 |
| A current committed return | Report complete | Report pending | 1 |
| A schema error | Obtain the current interface and inspect again | Repeat the obsolete call | 1 |

Each row has its own scalar logit θ_i and probability `p_i = sigmoid(θ_i)` of choice 1. The runner binds the job identifier and implements the supported calls; the policy chooses among the stated actions. Learning argument syntax, identifying a trustworthy service or obtaining permission for a mutation would require additional inputs and operations.

##### Engineering.Reference:26.4.5.2 - Choose the teaching target and its probability domain

Choose the training objective from the information available:

| Available teaching information | Executable choice | Consequential limit |
| --- | --- | --- |
| A qualified demonstrated action or generated token | Minimize its negative log probability under the student. | This hard-target loss does not supply the teacher's alternative probabilities. |
| A teacher distribution over the same alternatives at a compatible history | Minimize a specified distribution loss, such as teacher-to-student KL. | Tokenization, action meaning, history and probability support must match the comparison. |
| An independently grounded outcome for an executed attempt | Use the outcome update in 26.4.1, optionally with a separately specified teaching term. | An episode reward alone may penalize a useful action preceding a failure. |

For a language-model sequence, retain the original order `reason, action, observation, reason, action, …`. Align character annotations with the tokenizer's prediction positions. Specify whether delimiters are targets, exclude observations and padding from direct output loss, and check the masks after truncation. Keep observations in the input to later predictions. Concatenating all reasoning before all actions teaches another history. Masking an observation's label does not remove its influence through context or the shared model.

For reasoning and actions in one vocabulary, the teacher-to-student KL divergence is `D_KL(q || p) = sum_{a:q(a)>0} q(a) log(q(a)/p(a))`, summed over its alternatives a. Use it in the normalized objective

`L = sum_t w_t D_KL(q_t || p_theta,t) / sum_t w_t`.

Sum over a nonempty set of supervised positions t, with positive selected weights and compatible teacher distributions q_t. Check that every action with positive teacher probability has positive student probability. Otherwise this divergence is infinite, and the intended finite update needs a change of representation or target. A one-hot q_t gives hard-target cross-entropy. For any fixed q_t, minimizing teacher-to-student KL is equivalent to minimizing cross-entropy with that q_t, since the teacher entropy is constant. Here w_t and q_t are held fixed during the update; the denominator includes the supervised weights, not observations. To imitate a teacher distribution, obtain its conditionals at the retained prefixes. A text-only teacher response, an unqualified truncated probability list or cached probabilities for a different history does not supply this objective.

**What survives a smaller teaching record?** With a softmax over finite logits, setting an omitted logit to zero assigns the action positive weight (`exp(0) = 1`). Masking it out assigns it none. Either can change the target. Selected logits alone may leave the original normalizing sum unknown. Try adding the same nonzero constant to all the original logits. In the softmax the same factor cancels everywhere. If you then replace the omitted logits by zeros, their weights stay at one while the retained weights change. While you still have all the logits, choose a positive temperature for the comparison and divide each logit by it. Keep the log of the full normalizing sum along with the retained temperature-scaled logits. Subtract that log from each retained scaled logit and exponentiate to recover its probability. Or keep those probabilities directly. With exact probabilities subtract their sum from one to obtain the remaining teacher mass `r`. If the task allows treating the omitted actions as one outcome, sum their student probabilities to get `s`. Use one term `r log(r/s)` alongside the retained terms. It contributes zero when `r = 0` and gives infinite divergence when `r > 0` but `s = 0`.

For positive `r` and `s`, factor each omitted probability into its group mass and its conditional share. The common term `log(r/s)` in the log ratios contributes `r log(r/s)` after weighting by the omitted teacher probabilities and adding. The full divergence at this position therefore adds `r` times the teacher-to-student KL between the conditional distributions to the grouped divergence. Even when the group masses agree, the student may give zero probability to an omitted action the teacher uses. The full divergence would then be infinite. For positive group masses the **extra term** vanishes exactly when the two conditional distributions agree. A match at one setting of the student tells you about that setting. To preserve the value of the original objective throughout training, recover the missing term or show why it vanishes throughout the intended range. If you need only the gradient with the teacher and position weights fixed, a finite constant difference will do. For instance, let the student vary the group mass within the positive range while keeping its conditional shares fixed and positive. The missing term then stays constant. Reconsider this shortcut if a weight or a stopping rule depends on the full loss.

[Structured Agent Distillation v5, §§3.1–3.9 and Appendices L–N](https://arxiv.org/pdf/2505.13820v5) motivates separate reasoning and action supervision, including an optional action head. Specify the masks, weights, probability representation and reduction used for the comparison. With equal weights, one probability domain and one reduction, splitting the selected positions into two masks leaves their summed loss unchanged. A finite action head changes the representation; for a call with free-form arguments, provide an action/argument factorization or a compatible token distribution. A list of command names does not define probabilities over all argument strings.

Separate masks or heads also do not ensure independent parameter changes. Two binary heads sharing θ, each returning `sigmoid(θ)`, with teacher probabilities 0.9 and 0.1 have KL gradients −0.4 and +0.4 at zero: their inner product is −0.16. Weighting or changing architecture can alter that conflict; naming the spans cannot remove it. Check the gradients before relying on orthogonality when choosing the update. The finite example below uses four independent logits.

Decide which histories to collect before choosing a curriculum. Compare the decisions the task calls for with the stored demonstrations. If the student must recover from failures the teacher usually avoids, look for a permitted failure in the task or tool specification. Use a recorded attempt that encountered it or reproduce the condition in a permitted test setting. Obtain a qualified response to what the student would actually observe. Identify any recovery the available histories still leave uncovered. If a student attempt is available, where do its observations or options first differ in a way that changes what the student should do? With a sufficient fixed dataset, score the stored teacher histories and fit offline. With student-generated histories, query the teacher on those prefixes or obtain compatible cached scores. SAD describes both paths without one consistent reproduction recipe; choose one and count its teacher calls. For a curriculum, specify how examples will be sampled or ordered. An entropy coefficient alone leaves that choice open.

When demonstration selection is the difficulty, [SmartAD, §3](https://aclanthology.org/2026.findings-acl.1349.pdf) offers a concrete hard-target alternative: generate several teacher executions per question, admit those passing the chosen correctness/tool checks, score them with the frozen initial student, and select the lowest NLL per question. Average token NLL within each assistant response, then average responses. Its training weights reasoning, intermediate code and final code by 1, 1.5 and 2, normalized by the sum of supervised-token weights. This needs no teacher logits, but requires extra generation and scoring. Low NLL measures compatibility, not correctness. Its tool-failure filter would remove the job-status recovery above. To teach recovery, allow a failed call followed by a verified correction. Select among qualified recoveries separately if a direct success with lower NLL would otherwise displace the only demonstration of what to do after failure.

##### Engineering.Reference:26.4.5.3 - Fit a first policy and use the fresh return

For the four histories, stipulate teacher probabilities of choice 1 `q=(.8,.05,.9,.85)`. The service contract supports these target directions. Generate and qualify the three demonstrations above, then retain one representative per sufficient history. This four-row training set removes duplicate start/pending rows. SmartAD instead selects a demonstration per question by its stated NLL score.

Start all logits at zero. Choose weights `(1,2,2,1)` to give the two status-dependent decisions more of this small update, with Z=6, and a descent rate η=0.6. The normalized binary cross-entropy/KL gradient is `w_i(p_i-q_i)/Z`. Thus

`θ_i' = θ_i + η w_i(q_i-p_i)/Z`.

Hard demonstrated targets (1,0,1,1) produce logits `(.05,-.10,.10,.05)`. The soft teacher targets produce `(.03,-.09,.08,.035)`. These are different first trained policies, even though both used the same decisions and support. Equal soft-target weights produce `(.045,-.0675,.06,.0525)`; selecting a weight changes the update, while renaming a mask would not.

The following finite simulator creates the demonstrations, constructs both updates and executes the changed policy. Its observations come from the service model. Each policy step retains the history and old probability needed by the next construction.

```python
from math import exp, log, sqrt


def sigmoid(x):
    return 1 / (1 + exp(-x))


Q = (.8, .05, .9, .85)  # probabilities of choice 1 at the four histories
WEIGHTS = (1., 2., 2., 1.)


def fit_targets(theta, targets, weights=WEIGHTS, rate=.6):
    z = sum(weights)
    return tuple(t + rate*w*(q-sigmoid(t))/z for t, q, w in zip(theta, targets, weights))


def execute(theta, status, draws, broken=False):
    assert status in ("pending", "committed")
    draws = iter(draws)
    steps, events = [], [("task", "report the checked job status")]
    calls = 0

    def choose(i):
        p = sigmoid(theta[i])
        y = int(next(draws) < p)
        steps.append({"i": i, "y": y, "p": p if y else 1-p,
                      "q": Q[i] if y else 1-Q[i], "history": tuple(events)})
        return y

    if not choose(0):
        events.append(("action", "claim_complete_without_check"))
        return {"reward": 0, "steps": steps, "events": events, "calls": calls}
    events.append(("action", "inspect_status"))
    calls += 1
    if broken:
        events.append(("observation", "schema_error"))
        if not choose(3):
            events += [("action", "repeat_old_call"), ("observation", "schema_error")]
            return {"reward": 0, "steps": steps, "events": events, "calls": calls+1}
        events += [("action", "obtain_current_interface"), ("observation", "status/v2"),
                   ("action", "inspect_with_current_interface")]
        calls += 2  # obtain supported interface, then read current status
    events.append(("observation", status))
    y = choose(1 if status == "pending" else 2)
    events.append(("action", "report_complete" if y else "report_pending"))
    return {"reward": int(bool(y) == (status == "committed")),
            "steps": steps, "events": events, "calls": calls}


def expected(theta, broken=False):
    p = tuple(map(sigmoid, theta))
    return p[0]*(p[3] if broken else 1)*((1-p[1])+p[2])/2


old = (0.,)*4
teacher = tuple(log(q/(1-q)) for q in Q)
demos = [
    execute(teacher, "pending", (.2,.2)),
    execute(teacher, "committed", (.2,.2)),
    execute(teacher, "pending", (.2,.2,.2), broken=True),
]
chosen = {}
for episode in demos:
    assert episode["reward"] == 1
    for s in episode["steps"]:
        if s["i"] in chosen:
            assert chosen[s["i"]]["y"] == s["y"]
        chosen.setdefault(s["i"], s)
hard = fit_targets(old, tuple(float(chosen[i]["y"]) for i in range(4)))
soft = fit_targets(old, Q)
equal_soft = fit_targets(old, Q, (1.,)*4)
for name, theta in (("old",old), ("hard",hard), ("soft",soft), ("equal",equal_soft)):
    print(name, tuple(map(sigmoid,theta)), expected(theta), expected(theta,True))
for theta in (old, soft):
    print(execute(theta,"pending",(.49,.49))["events"])
print(execute(soft,"committed",(.49,.49))["events"])
for theta in (old,soft):
    print(execute(theta,"pending",(.49,.505,.49),broken=True)["events"])
```

With equal probabilities of pending and committed in this stipulated later population, expected valid-report probability is `p_start * ((1-p_pending)+p_committed)/2`. It changes from 0.25 to 0.2690504668 after the hard-target step and to 0.2645275262 after the soft-target step. Equal soft weights yield 0.2637692806. If every initial call meets the recoverable schema error, multiply by p_repair: the corresponding values are 0.125, 0.1378876638, 0.1345781427 and 0.1353458172. The ranking of the two soft-weight choices reverses between those populations. For this model let `r` be the fraction of tasks on which the first inspection would encounter that schema error, whether or not the policy inspects. With the same balanced statuses in each group, weight the two success probabilities by `1-r` and `r`. Equating these weighted averages puts the switch near `r=0.497`. Estimate `r` from the interface in force at each task start, or from first inspections, including failures, if they represent those starts. If the unobserved cases could reverse the ranking, leave the choice open. So choose the loss weights with the distribution of work in mind and check which responses the trained policy can still produce.

The printed pending episode uses the same draws (.49,.49). The old policy inspects and falsely reports completion; the soft-trained policy inspects and reports pending. With a fresh committed observation it instead reports complete. In the changed-interface episode, draws (.49,.505,.49) make the old policy repeat the failed call, while the soft-trained policy obtains the current interface, inspects again and reports pending. The repair is performed by the supported runner; the learned decision selects it. The expected probabilities describe the stipulated population.

##### Engineering.Reference:26.4.5.4 - Compute guidance on histories reached by the student

[Follow the chosen action to its own return](../syse/67-syse-45---train-an-llm-policy-from-qualified-interaction-exp.md#syse4543---select-and-execute-the-learning-mechanism). When two choices could change the next observation, a recorded continuation for one cannot supply the other without a model or evidence relating them.

A student can reach histories absent from a fixed teacher dataset. Execute its calls, retain the resulting observations, and score the actions it sampled. A teacher's proposed replacement action does not inherit the old action's next observation; SYSE.45:5.2 supplies that return. Keep the rollout probabilities, teacher scores and task outcomes separately.

[SOD v3](https://arxiv.org/pdf/2605.07725v3) supplies one empirical choice for combining these signals. Its [released implementation](https://github.com/YoungZ365/SOD/tree/110c4b8e843aee274d3cd648199569369ee2403e) uses the following fixed-batch surrogate. A response step is a contiguous generated span between observations. For its generated tokens compute

`d_k = mean_t |log p_old(y_t|h_t) - log q(y_t|h_t)|`,

then `w_1=1` and `w_k=min((d_1+epsilon)/(d_k+epsilon),1+delta)` for later steps. The adjacent-ratio product telescopes to this expression; clipping an intermediate weight and feeding that clipped value into the next ratio would implement another rule. Use positive epsilon; the released launch uses 1e−6 and delta=.2.

For trajectories sampled for one question, obtain and standardize the qualified outcome reward within that group as in 26.4.1. At each generated token form

`A_t = A_task + c w_k (log q(y_t|h_t) - log p_old(y_t|h_t))`.

Freeze these batch advantages and weights. With `rho_t=p_theta(y_t|h_t)/p_old(y_t|h_t)`, maximize the mean over generated tokens of

`min(rho_t A_t, clip(rho_t,1-e,1+e) A_t)`.

The clipping width e is distinct from the weight stabilizer epsilon. Keep the combined advantage inside the clipping operation. This log difference requires positive probabilities under both policies for every sampled token. If `q(y_t|h_t)=0`, the teacher log probability is undefined as a real number. The preceding forward-KL construction needs full distributions.

For the finite example, reset to the original zero logits and collect two pending-job episodes. Draws (.25,.25) produce inspection followed by a false completion report; (.25,.75) produce inspection followed by a valid pending report. Outcomes 0 and 1 give population-standardized advantages −1 and +1. The four generated choices and the two statuses returned by the service supply a complete batch. Here one choice is one response step, c=1, e=.2, and the reduction is the mean of four generated choices.

Run this code after the preceding block. It calculates the first gradient at the rollout policy, where every ratio is 1 and clipping is inactive:

```python
def online_first_step(theta, episodes, weighted=True, rate=.6):
    rewards = [e["reward"] for e in episodes]
    mean = sum(rewards)/len(rewards)
    sd = sqrt(sum((r-mean)**2 for r in rewards)/len(rewards))
    grad, records = [0.]*len(theta), []
    count = sum(len(e["steps"]) for e in episodes)
    for episode in episodes:
        a_task = (episode["reward"]-mean)/sd if sd > 1e-12 else 0.
        ds = [abs(log(s["p"])-log(s["q"])) for s in episode["steps"]]
        for k, s in enumerate(episode["steps"]):
            w = 1. if k == 0 or not weighted else min((ds[0]+1e-6)/(ds[k]+1e-6), 1.2)
            a = a_task + w*(log(s["q"])-log(s["p"]))
            # First gradient at the rollout policy: ratios=1, clipping inactive.
            grad[s["i"]] += a*(s["y"]-sigmoid(theta[s["i"]]))/count
            records.append({**s, "d": ds[k], "w": w, "a_task": a_task, "a": a})
    return tuple(t+rate*g for t,g in zip(theta,grad)), records, grad


episodes = [execute(old,"pending",(.25,.25)), execute(old,"pending",(.25,.75))]
weighted, records, gradient = online_first_step(old,episodes)
uniform, _, _ = online_first_step(old,episodes,weighted=False)
print("gradient",gradient)
print("weighted",tuple(map(sigmoid,weighted)),expected(weighted))
print("uniform",tuple(map(sigmoid,uniform)),expected(uniform))
print(execute(weighted,"pending",(.49,.49))["events"])
```

The weighted gradient is `(.1175009073,-.3675010403,0,0)`. Step .6 gives inspection probability 0.5176178395 and probability of the wrong completion report after pending 0.4450971145. The later (.49,.49) episode now reports pending. On the stipulated balanced later population, expected valid-report probability is 0.2730182762. With weights uniformly 1, the same records give 0.2825314040. Uniform weighting yields the higher expected valid-report probability in this finite comparison.

Within the failed episode, the useful inspection still gets combined advantage −0.529996, while its incorrect report gets approximately −1.470004. Weighting teacher disagreement has not recovered each action's causal contribution. The second episode changes the aggregate inspection gradient. Preserve both levels when diagnosing the learning signal.

The first-step derivative in the code is specific to theta=theta_old. For another optimization step on this batch, evaluate the stated clipped objective with the stored old probabilities and frozen advantages. For a fresh rollout, recollect histories, outcomes and teacher scores. The finite construction rewards a correct report based on an inspection. To reproduce the published SOD recipe, supply its prepared SFT student, selected teacher, tool-turn outcome shaping and overlength penalties.

##### Engineering.Reference:26.4.5.5 - Repair the premise that failed

Distinguish teacher disagreement from teacher error. The SOD score is an absolute sampled log-ratio statistic, not a calibrated error probability or an ordering of full conditional KL. Its first step always gets weight 1; constant high divergence also gets weight 1 throughout. Confident agreement on a common mistake creates no warning. A meaningful tool error can be useful evidence, and later valid recovery should remain eligible.

In the finite example, replace the teacher's pending-row probability .05 by .95. The soft update raises the wrong action's probability to 0.5224848248; the (.49,.49) pending episode again falsely reports completion. The balanced expected score is still 0.2531164903 because other rows improved. Inspecting that aggregate alone would hide the damaged pending branch. The actual status and the service rule reject the teacher's target. Repair or replace that target, retain an appropriate direct check, and refit/reassess the affected learner. Reducing a weight can reduce the harm but cannot establish the right action.

If the status observation is withheld, pending and committed may have the same available history. With equally likely states and identical information, guessing matches the true status half the time. If the agent has no qualifying observation, even a correct guess fails the task of providing a checked report. Restore the observation, retained state or qualified assistance through MMP.8.SD and SYSE.42; extra imitation cannot learn a missing distinction. Likewise, an unavailable interpreter or service requires restoration or an applicable alternative. Attenuating its failed trajectories does not supply the operation.

Choose a different teaching arrangement when it addresses the cause you found:

- **Improve evidence available to a frozen teacher.** [GC-OPD v2, §3 and Appendix B](https://arxiv.org/pdf/2609.37522v2) indexes complete successful and failed source executions by environment-specific state locators. After a student episode, each original decision retrieves an eligible successful continuation, comparing remaining cost with the student's successful continuation when present; otherwise it returns to an earlier successful anchor or a labelled unaligned fallback. It selects a failed reference separately. The teacher scores the unchanged student response using the complete student execution and at most one reference of each kind, retaining provenance and alignment labels. Source thoughts are excluded. Equal locators do not authorize splicing different information histories into an observed execution. Keep the source prefixes and implement the paper's tie and empty-case rules.
- **Use the update belonging to that evidence arrangement.** GC-OPD's detached signal uses `log q_evidence - log p_current`, with the frozen rollout policy in the ratio. It averages response-token surrogate terms within each episode, then weights episodes equally; outcome advantages are disabled in that edition. This differs from SOD's fixed old-score signal, combined outcome credit and token-mean reduction. Its vanilla-OPD warm-up, source collection and retrieval add preparation. Extra hindsight is training information: keep it out of the student's operating input unless it will be available there, and test whether the student's history can support the requested response. More successful reference coverage can coexist with worse student performance, as the source reports; compare the learned result.
- **Change the teacher when its continuations remain inadequate.** C.40:4.7 obtains several teacher continuations from a reached student prefix, checks their outcomes and trains the teacher before returning it to the student loop. This needs teacher-update access and suitable feedback. It is a different intervention from reweighting a frozen teacher or changing its context. Requalify its outputs at the affected histories; improved episode outcomes do not validate every local target.

When collection latency is the problem, [ActFirst-OPD v1, §§3–4](https://arxiv.org/pdf/2609.36608v1) supplies a conditional asynchronous alternative. Fast action-only proposals follow reference next observations while transitions remain compatible; a mismatch permanently switches that rollout to autonomous action-only collection. At each frozen collected context, the student separately generates a full thought/action response without the reference observation, and the teacher scores it. That sampled action may differ from the executed fast action and is not executed. Keep it distinct from the transition and outcome that produced the context. Forced decoding tokens remain context but are excluded from loss and normalization. The optimizer accepts the current or immediately preceding behavior version with stored probabilities and detached signals. Sampling is on-policy conditional on those contexts, while their distribution need not be the deployment policy's. Before reusing a reference observation, compare the parts of state and action that determine the return and the next state under the task model. Does the recorded transition apply to this continuation? If outcomes can vary, check whether the task permits replaying this outcome. A fresh observation still requires execution. If compatibility is unproved, switch that rollout to fresh execution and obtain the return. Use this arrangement only with compatible references, transition checks and sufficient serving concurrency. Include preparation beyond the reported collection timing.

##### Engineering.Reference:26.4.5.6 - Compare the transferred result and retained support

Return the trained policy together with its input meaning, action representation, runner and applicable observation/checking conditions. Compare the first learned result and consequential branches through SYSE.45:4.4 and SYSE.46. Count obtaining and qualifying demonstrations, probability queries, scoring candidate demonstrations, training, failed attempts and later execution. For the finite offline construction there are three teacher episodes, seven generated decisions and five service/interface calls; four selected histories receive the update. The online construction separately collects two student episodes with four decisions and two status calls, and scores those four choices with the teacher. Later tests are additional execution.

Preserve a direct rule, unweighted learning or an adequate fixed dataset as a serious alternative. Trace changed interfaces, recovery after failed calls, shared teacher mistakes and missing live information through the service rule and the student’s possible histories (§26.4.5.5). Compare the reports the rule warrants with those the policy could produce. Use independent evidence or test the resulting behavior for claims about actual transfer. CoA transfers role-labelled decisions while retaining external execution; SAD changes selected supervision only when its representation, weighting or reduction changes; SOD reweights a teacher contribution on reached histories. The weight can rise as well as fall, up to the stated cap. These distinctions determine what to implement and what to repair. A lower imitation loss, lexical resemblance or successful final answer alone cannot establish that the useful procedure survived.



#### Engineering.Reference:26.4.6 - Select what to learn and reassess the support that remains

**Use this when a recurring contribution costs enough to obtain that learning it, changing its guidance or supplying it another way could improve the whole work.** Obtain a candidate performer together with the support it will use, then compare that arrangement with continuing adequate help. The result can be a learned contribution, retained guidance, a reusable operation or competent service.

Start with the result needed in use and the contribution that currently limits it. Decide what you want to find out. What did the performer learn with the other means held fixed? Can the changed performer do without a particular aid? Which complete arrangement should you use? Each question selects a different comparison. Keep the task population, performer, guide library, routing, execution and result criterion visible. Use C.38/C.11.CRC for the complete alternatives and [SYSE.45](../syse/67-syse-45---train-an-llm-policy-from-qualified-interaction-exp.md) for a selected parameter change. A changing fact needs a current source. A stable interpretation or operation may be a learning target. An inexpensive adequate aid or a one-off task can make further development unnecessary.

##### Engineering.Reference:26.4.6.1 - Compare an intervention that can answer the question

The following example shows how to distinguish the effect of learning from the effect of changing support. Consider a read-only setup assistant. It must express a requested duration in seconds, obtain the current permitted range and report the converted value, rule revision and whether the request is within that range. The duration interpretation recurs. The permitted range can change. The runner supplies arithmetic operations and a current-rule read. Both remain available through the comparison. In the finite population used for the calculation below, each requested duration is positive.

Two guides, `a` and `b`, offer the same duration interpretation through different entries. In this comparison an attempt succeeds when the complete report, including a negative determination about the permitted range, is correct. The following are stipulated probabilities of completing the whole report correctly on the selected task population, with policy, routing, task distribution and other support fixed.

| Guidance present | Correct completion before development |
| --- | ---: |
| `a,b` | 0.90 |
| `a` | 0.90 |
| `b` | 0.90 |
| none | 0.20 |

With both guides the probability of a correct report is `0.90`. Removing either one leaves it at `0.90` while the other remains. Removing both brings it down to `0.20`. At an agreed minimum of `0.85`, either guide suffices for this population. Once you remove one guide, the evidence for removing the other has changed. Compare the planned combination with the minimum. Here the table rules out removing both. Where the comparison remains open, use a justified bound or existing results and test any consequential gap that calls for observation.

Now consider an aid with `0.20` correct completion both present and absent. Its zero difference accompanies inadequate work. Trace what reached the performer before the decision. Compare its instruction with the applicable rule. Follow the correct step through the remaining instructions. If a required input or permission is still missing, supplying the step alone cannot suffice. To learn what the performer does with that help, inspect comparable work or supply the step where further observation is needed. Trace any remaining failure through execution and use. That comparison supplies no grounds for declaring the operation acquired. At a high adequate rate, the same zero could instead make removing that aid worthwhile, subject to the remaining joint conditions.

For an operating comparison, select the intervention before collecting its data. Compare the entire guide library with no guidance to measure the guides’ combined effect. To test removing one guide from the library, keep the policy, task weighting, other guides and routing rule fixed. The same rule may now return another guide. Record what reached the performer. Blocking that fallback or supplying a replacement outside the rule tests a different intervention. If several guides or the router change, compare the resulting arrangement. Preserve the cases on which a returned instruction was ignored or misleading. Use SYSE.49/.46 to obtain and qualify the outcome basis, including uncertainty that can change the decision. Adaptive observations can choose the next intervention; reserve a separate final comparison for the reliance placed on the selected arrangement.

The primary techniques make different choices at this point. [SKILL0 v2, §3](https://arxiv.org/pdf/2604.02268v2) ranks guidance under a budget scheduled to reach zero; its whole-bank and individual-removal formulations need to be distinguished when implementing the comparison. A zero endpoint can remove still-useful help. [SLIM v2, §3](https://arxiv.org/pdf/2605.10923v2) instead uses exposure, smoothed removal differences and repeated low contribution before retirement, and can add guidance for persistent failures. Keep the comparison arrangement fixed, or assess the new combination after each change. Neither rule makes individual retirement proof of acquired capability or protects it from later forgetting.

##### Engineering.Reference:26.4.6.2 - Turn selected guidance into a qualified learning target

To choose a recurring *operation* to teach, follow a guide through the task. Where does it tell the performer how to get from an available input to a needed result? Compare attempts with and without that help where available. Try the operation on a changed request and check it against the applicable rule. Keep access to any fresh facts it requires. The two guide files `a` and `b` can supply the same interpretation, so their separate scores depend on which other guide is present. Retain one while developing that interpretation; keep the current range read and arithmetic execution. Recover a useful action at a history where the intended learner has the inputs that warrant it. Qualify the action against the unit definition and required report. A guide may help a teacher produce that target; its presence does not qualify every resulting action.

[SIRI v1, §3](https://arxiv.org/pdf/2606.02355v1) offers one selective construction: induce guidance from interaction experience, compare assisted and unassisted group returns, and use positively credited guided actions as targets for the policy without that guidance. Its group benefit covers the retrieved bundle. Give the student the history that led to the decision and the observations available then. [Skill0.5 v1, §3](https://arxiv.org/pdf/2605.28424v1) offers a hybrid: retain particular guidance while using task difficulty to choose guided demonstrations or outcome learning. An empty set of successful demonstrations supplies no imitation target. Choose the loss and probability domain through [26.4.5](28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference2645---transfer-a-procedure-through-teacher-guided-learning); a truncated distribution or implementation-specific reward needs its own meaning.

The finite fixture uses milliseconds and minutes equally often. For milliseconds, output `1` selects division by 1,000 and output `0` leaves the amount unchanged. For minutes, output `1` leaves the amount unchanged and output `0` selects multiplication by 60. Qualified targets are therefore `(1,0)`. For these positive inputs, the two available actions give different reported values. Selecting the specified action is therefore necessary to return the correct report. The amount remains an input to the retained arithmetic operation. This representation fixes which interpretation can change; new unit conventions need a new applicable definition or another representation.

Let `p_j = sigmoid(theta_j)` be the probability of output `1` in input class `j`. With equally weighted qualified targets `y=(1,0)`, minimize

`L = -[log(p_0) + log(1-p_1)]/2`, with `dL/dtheta_j = (p_j-y_j)/2`.

Starting at `theta=(-ln 4, ln 4)`, both interpretations have probability `0.20` of the correct action. Four updates with step size `eta=4` give:

| Update | `theta_0` | `theta_1` | Correct completion without either guide |
| --- | ---: | ---: | ---: |
| 0 | −1.386294 | 1.386294 | 0.200000 |
| 1 | 0.213706 | −0.213706 | 0.553224 |
| 2 | 1.107258 | −1.107258 | 0.751617 |
| 3 | 1.604023 | −1.604023 | 0.832580 |
| 4 | 1.938863 | −1.938863 | 0.874227 |

The table gives the probability of a correct report, rounded to six decimal places, for the stated positive durations with the remaining operations reliable. If a different commission includes zero duration, both conversions return zero there. Compute results under its actual mix. For a zero fraction `z` in each unit class and the same action probabilities, report accuracy becomes `z + (1-z) * success(theta)`. To assess selection of the prescribed operation itself, use the action criterion even when the reported numbers coincide.

**What did training change?** With neither guide, the probability of a correct report rises from `0.20` to about `0.874227` after four updates. The other operations stay fixed. The new policy clears the stipulated minimum of `0.85` without either guide. How much a guide would still help that policy remains open until you assess the trained policy with the guide.

**Which arrangement gives more correct reports?** The original policy with one guide reaches `0.90`. Replacing it with the trained policy without either guide would reduce the probability of a correct report by about 2.58 percentage points. Both arrangements clear the minimum. Whether a saving in support warrants that loss depends on the choice the recipient has authorized. Section 26.4.6.5 compares the costs of the complete alternatives.

The target also determines which trace positions enter the loss. Consider a trace containing a user's request, the assistant's current-rule call, the returned rule and the assistant's report:

| Trace position | Action-imitation output target | Whole-sequence prediction target |
| --- | --- | --- |
| User request | Context | Predict the recorded request |
| Assistant call | Selected generated action | Predict the recorded call |
| Observed rule | Context for the next action | Predict the recorded return |
| Assistant report | Selected generated action | Predict the recorded report |

[daVinci-Dev, ICML 2026, §§2–3](https://proceedings.mlr.press/v306/zeng26d.html) uses full-sequence mid-training followed by action-masked fine-tuning. Such a target switch changes what the fit means. A failed attempt can supply a recorded sequence without supplying actions to imitate as successful conduct. Retain whether its context was observed during the attempt or reconstructed with hindsight. The report needs evidence of the rule in force for this request. Predicting the recorded rule in training cannot supply that evidence. The finite update here fits the two selected interpretation actions.

##### Engineering.Reference:26.4.6.3 - Run the changed performer with its joint remaining support

Before testing withdrawal, bind the learned actions to the runner that will execute them and define the assistance rule. For the two familiar unit classes, the candidate uses its learned interpretation. For an unfamiliar unit, the runner reports that it needs the current definition of that unit. Every report needs an observation of the rule in force. Once that evidence is available for this task, further retrieval can stop. Use SYSE.50 for the help decision, SYSE.51 for useful effort and completion reserve, and SYSE.47/.52 for the implemented continuation and input. Requalify those decisions when their performer, input or support changes.

This Python example computes the update and runs individual read-only reports. To interpret the calculated probabilities, take `draw` as uniform on the interval from zero inclusive to one exclusive. The calls below fix it at `0.6` so you can follow the same choices through changes in the current rule. The function `success` computes the probability across draws for the two equally likely unit classes. The earlier table separately gives the assumed rates with the original policy and its guides. A snapshot passed as `current` is assumed current for this task. In service, compare the snapshot’s revision, scope and period of validity with the rule source’s designation for the request. If they do not establish applicability, use an authorized current lookup or leave the range judgement open.

```python
from math import exp, log

def sigmoid(x):
    return 1.0 / (1.0 + exp(-x))

def loss(theta):
    p = [sigmoid(x) for x in theta]
    return -(log(p[0]) + log(1.0 - p[1])) / 2.0

def update(theta, eta=4.0):
    targets = (1.0, 0.0)
    gradient = [(sigmoid(x) - y) / 2.0
                for x, y in zip(theta, targets)]
    return [x - eta * g for x, g in zip(theta, gradient)]

def success(theta):
    return (sigmoid(theta[0]) + 1.0 - sigmoid(theta[1])) / 2.0

theta = [-log(4.0), log(4.0)]
history = [(0, tuple(theta), success(theta))]
for step in range(1, 5):
    theta = update(theta)
    history.append((step, tuple(theta), success(theta)))
for row in history:
    print(row)
assert success(theta) >= 0.85

class RuleSource:
    def __init__(self, revision, maximum_seconds):
        self.revision = revision
        self.maximum_seconds = maximum_seconds
        self.calls = 0

    def read(self):
        self.calls += 1
        if self.maximum_seconds is None:
            return None
        return {"revision": self.revision,
                "maximum_seconds": self.maximum_seconds}

def complete(amount, unit, theta, draw, source, current=None):
    if unit not in ("ms", "minutes"):
        return {"gap": "obtain the current unit definition"}
    # These two action bindings are retained execution operations.
    if unit == "ms":
        seconds = amount / 1000 if draw < sigmoid(theta[0]) else amount
    else:
        seconds = amount if draw < sigmoid(theta[1]) else amount * 60
    if current is None:
        current = source.read()
    if current is None:
        return {"gap": "obtain the current permitted range"}
    return {"seconds": seconds, "revision": current["revision"],
            "within_range": 0 < seconds <= current["maximum_seconds"]}

old = RuleSource(7, 20)
first = complete(15000, "ms", theta, 0.6, old)
assert first == {"seconds": 15, "revision": 7, "within_range": True}
assert old.calls == 1
new = RuleSource(8, 10)
changed = complete(15000, "ms", theta, 0.6, new)
assert changed == {"seconds": 15, "revision": 8, "within_range": False}
missing = RuleSource(9, None)
assert complete(15000, "ms", theta, 0.6, missing) == {
    "gap": "obtain the current permitted range"}
# The fixture supplies this snapshot as current for this task.
fresh = new.read()
calls_before = new.calls
stopped = complete(0.3, "minutes", theta, 0.6, new, current=fresh)
assert stopped == {"seconds": 18, "revision": 8, "within_range": False}
assert new.calls == calls_before
assert complete(500, "ticks", theta, 0.6, new) == {
    "gap": "obtain the current unit definition"}
print(first, changed, stopped)

for n in (2, 20, 100):
    print(n, {"retain": 4.2*n, "learn": 30+3.1*n,
              "converter": 8+3.0*n})
```

With the selected draw the learned interpretation produces `15` seconds from `15000 ms`. Under revision 7 with maximum 20 seconds, the completed report says within range. Under revision 8 with maximum 10 seconds, the same learned operation correctly produces an out-of-range report after consuming the new rule. When the source lacks the permitted range, the assistant reports that it needs the current range. Changing the interpretation weights cannot provide the range. With an already current snapshot, `0.3 minutes` becomes `18` seconds and the assistant finishes without another read. For unfamiliar `ticks`, the assistant reports that it needs the current definition of that unit. With `draw=0.95` the same trained policy leaves `15000 ms` numerically unchanged and reports 15000 seconds. Under revision 8 it still says “out of range”. Checking only that judgement would miss the wrong conversion. The task calls for both the converted value and the range decision.

Test the whole candidate on the declared task population and final support conditions through SYSE.46. In the finite model, the two correct-action probabilities can be enumerated exactly. With sampled operating data, retain the sampling, dependence and uncertainty that qualify a claimed rate. Include failed reports, unrecognized inputs, inaccurate help, a changed definition and a formerly retained guide that later becomes necessary. Restore the contribution whose grounds failed; avoid changing the learner merely because the whole report failed.

##### Engineering.Reference:26.4.6.4 - Retain useful external resources and spend effort on the missing contribution

A deployed arrangement may keep a substantial resource after learning. Which part of the call can the trained model make on its own? [TInR-U, ACL 2026, §§3.3, 3.6, 4.4](https://aclanthology.org/2026.acl-long.2077.pdf) selects tool tokens before filling in arguments. The authors describe inference without external retrieval and also describe using intermediate documentation when filling in arguments. Neither establishes which revision reaches a particular installation. Hold the tool choice and all the information available before argument generation fixed. List the definitions still possible, including permitted combinations of parameter changes. Can the caller construct one call valid under all of them for the receiving task? If none works, identify which cases need more information and where the interface itself leaves no usable call. Check tool selection separately if it could also change. Use records or a suitable test to establish which revision reached this installation and how it was used. [SkillRL v1, §3](https://arxiv.org/pdf/2602.08234v1) trains a policy with a retrieved library and expands it from failures. [SkillForge v1, §3](https://arxiv.org/pdf/2608.24747v1) makes requesting guidance an action and later revises guidance from experience. Return content before the action that needs it: guidance delivered alongside an already executed action can inform only its continuation. SYSE.48 constructs the usable resource, .52 exposes it and .47 consumes the return. Separate bad retrieval, ignored guidance and a faulty instruction before deciding which to repair.

An agent can reason further on its own or draw on another agent. In either case, identify what more reasoning could establish and what it would cost. [HeavySkill v1, §§2–3](https://arxiv.org/pdf/2605.02396v1) compares candidate trajectories through deliberation; [ParallelMuse v1, §3](https://arxiv.org/pdf/2510.24698v1) branches from selected prefixes and aggregates compressed reports. When choosing such a procedure, name the available branching signal, reused prefix, retained observations and aggregation rule. Preserve a consequential disagreement and a path back to its source through compression. Count initial generation, branches, tools, summaries, synthesis and completion. Check whether shared starting material could account for the agreement before treating the results as independent.

In the range example, several branches using revision 7 can agree that 15 seconds is acceptable while the required revision is 8. Another such branch cannot supply the current rule. Spend the next effort on that observation, or return the unavailable source. [Fishing for Answers v1, §3 and Appendices B–C](https://arxiv.org/pdf/2509.04820v1) supplies useful retrieval choices while showing that selecting, cropping and deleting context can interact: a combination can discard what the next action needs. Preserve the original question and jointly necessary premises when reformulating or shortening. Once the current revision and correctly converted amount settle the report, finish.

Learning a shorter or less-assisted route also requires a qualified result criterion. [Aware First, AAAI 2026, §3](https://ojs.aaai.org/index.php/AAAI/article/download/40277/44238) uses model-relative sampled correctness and length to construct training groups. [EAPO v2, §3](https://arxiv.org/pdf/2606.02132v2) contrasts tool-free and tool-available attempts and changes rewards and selected token weights from sampled correctness and calls. Those are obtainable training statistics; a sampled minimum call count is not proof that a current observation is unnecessary. For this report, a memorized but accidentally correct range answer lacks the required current-revision evidence and is not a successful training outcome. Apply a call-cost preference to a correctly specified result and preserve its validity conditions.

To calculate such a signal, hold conversion correct and vary only the next effort choice. Three available routes make one current-rule read, make two reads, or finish from the information already available. Initially no current rule is supplied. Stipulate one recorded attempt per route from a uniform policy over these three routes; the first two obtain the same current rule and produce valid reports, while the third uses a remembered range. Let `q=1` for a correct report supported by the required current-revision evidence and `q=0` otherwise. With `c` additional reads in `{0,1,2}`, choose the receiving reward `r=q*(1-0.1*c)`. A report without the required evidence earns zero, however few reads it uses.

| Recorded route | Additional reads `c` | Valid result `q` | Reward `r` |
| --- | ---: | ---: | ---: |
| Read once and report | 1 | 1 | 0.9 |
| Read twice and report | 2 | 1 | 0.8 |
| Finish from remembered information | 0 | 0 | 0.0 |

Reuse [26.4.1](28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference2641---learn-from-interleaved-actions-and-observations)'s clipped-ratio objective with one generated route choice per attempt, old route probabilities `(1/3,1/3,1/3)`, frozen population-standardized advantages, clipping interval `[0.8,1.2]` and ascent step `0.3`. Parameterize the route probabilities by `p_i=exp(z_i)/sum_j exp(z_j)`, initially `z=(0,0,0)`. The reward mean is 0.566667 and population standard deviation 0.402768, giving advantages `(0.827606, 0.579324, -1.406930)`. At this initial policy every ratio is one. Since the three advantages sum to zero, the mean surrogate gradient is `dJ/dz_i=A_i/3`. One step gives logits `(0.082761, 0.057932, -0.140693)` and route probabilities `(0.360331, 0.351494, 0.288175)`. A later route draw of `0.35`, in the table's order, changes the choice from two reads under the old policy to one under the changed policy; the retained reader then supplies the rule in force for the report.

Now supply a qualified current snapshot before the effort choice. Finishing from that available information yields a valid report with zero additional reads. A separate comparison from the same uniform policy has rewards `(0.9,0.8,1.0)` and advantages `(0.000000, -1.224745, 1.224745)`. The same first-step construction gives probabilities `(0.331673, 0.293440, 0.374887)`, making finish the most probable route. The two calculations qualify different input conditions; retain that condition in the policy's input and use separate logits for these two finite states. Reusing the first state's failure label would penalize a sufficient answer. For further steps, evaluate the clipped objective with the stored old probabilities and frozen advantages, as 26.4.1 requires.

A direct rule can make one read when current evidence is missing and finish when it is supplied. The following cost comparison uses that rule. If an effort learner is selected for a broader task, include its attempt collection, fitting and assessment in the whole cost.

##### Engineering.Reference:26.4.6.5 - Decide whether the change is worth obtaining

Decide when the choice is being made. Before starting development, include the work of selecting support to withdraw, preparing targets, fitting, trying alternatives, final assessment and maintenance. Once a trial has run, compare the work still ahead for each alternative. To assess the original investment, include the work already spent. C.11.DUA guides the choice of further inquiry. C.11.MV supplies the comparison of the value of a Method in its intended use.

This example compares the alternatives before any new preparation. A deterministic converter can divide a known millisecond amount by 1,000 or multiply minutes by 60. It gives correct interpretation throughout the two-class envelope. The following stipulated per-task costs include continuing execution, the current-rule read, reporting and allocated maintenance. The learning preparation cost of 30 comprises 8 for qualified targets, 10 for adaptive comparison, 4 for fitting and 8 for final assessment. Converter preparation costs 8. The existing guide needs no new preparation. All values use the same example-specific cost unit.

| Arrangement | Preparation | Per subsequent task | Correct completion under the fixture | Total for 2 tasks | Total for 100 tasks |
| --- | ---: | ---: | ---: | ---: | ---: |
| Keep the unchanged performer with one adequate guide | 0 | 4.2 | 0.90 | 8.4 | 420 |
| Use the trained candidate without either guide | 30 | 3.1 | 0.874227 | 36.2 | 340 |
| Construct and use the deterministic converter | 8 | 3.0 | 1.00 | 14.0 | 308 |

Suppose the decision maker accepts all three result rates above the agreed minimum and prefers the lowest cost. Before development, keep the guide for two tasks and build the converter for 100. For these two unit classes the converter is both cheaper and more accurate than the proposed training project.

Now suppose the 30 units for the trained candidate have already been spent, the candidate is qualified and the converter still has to be built. For two remaining tasks, using the candidate costs 6.2 units, keeping the guide costs 8.4 and building and using the converter costs 14. For 100 remaining tasks the candidate costs 310 and the converter 308. Use the candidate for two and build the converter for 100 under the same preference. If the minimum acceptable probability of a correct report rises to `0.90`, the candidate falls short even when its preparation is paid for. Reconsider the alternatives when the inputs, available implementations or costs change. Keep adequate help when the inquiry into its removal would cost more than the saving.

##### Engineering.Reference:26.4.6.6 - Obtain the human development and provision results separately

For a person doing the same preparation, use [HCD.9, HCD.10, HCD.12 and HCD.13](../../human-capability-engineering-dpf-suite/hcd/_index.md) for the person’s attempt, the help the person receives, how the work is corrected, changes in support and the person’s later use. To apply C.2.8, choose what the reader must recover from the instructions. From the unit, derive the conversion. From the request’s scope and time and the issuer’s designation, identify the governing rule. Trace how to obtain and use both together with the stated preparation, access, help and time. Which connections does the explanation supply? To establish what a person actually recovered, inspect their work and the help available at each step. Recovery of the sequence, performance with a cue and later uncued performance provide different evidence. To assess the instructions themselves, use [HCD.18 and HCD.19 in §1.13](03-engineering-reference-1---find-a-starting-pattern.md#engineeringreference113---evaluate-instructional-material-for-its-intended-use). What did the material enable this reader to do, and what did prior knowledge or help supply?

In a constructed continuation, an operator can explain the conversion and checking sequence but initially prepares a report using a remembered permitted range. A competent teacher asks which current revision warrants the decision. The operator obtains that revision and corrects the report. Suppose the teacher can keep the first answer and the cue for comparison. Check existing attempts for independent recognition. If another observation is needed, give the operator a differently worded task of preparing another report with the usual authorized sources available. Where possible, choose the task so that the remembered range and the applicable one would give different results. Leave the operator to notice the need for a check and decide which revision applies. Before supplying a cue, examine which source the operator used and how they applied it. From the attempt and any help needed, decide what practice, if any, should follow. Comparing two correct reports without their assistance histories would lose that distinction. Set the disputed cue aside. With the same preparation, which instruction or choice can the operator still derive, and how? If removal changes the rule supplied or leaves the operator a choice the cue had made, report that change. To assess the effect of wording alone on actual use, compare versions conveying the same rule and leaving the same choices open on comparable tasks. Account for prior knowledge, access and learning during the comparison.

The arrangement must also be obtainable while service continues. Suppose a consultant's contract calls for an operating process, and her authorized project contribution is four prototype hours; her remaining working time serves existing clients. Installing that process, teaching an operator and occupying a corporate mentoring post promise different results. Free calendar space and technical expertise supply no additional allocation authority. Use HCD.9 to plan the attempt, feedback and retry. With HCD.7, find who can prepare the exercise, observe the work and give feedback. Put that work and continuing service on the same calendar (C.40.JF §4.3). Use OCE.11 to arrange cover, ADM.8 for any required permission and OPS.11 to coordinate assignments across services.

For this constructed practice, the responsible manager allocates two hours of a separately qualified teacher's work, including preparation, feedback and retry, and assigns a qualified substitute to the operator's continuing service during practice. Both providers confirm availability for their respective intervals before the first attempt. Practice proceeds within that authorized arrangement; the consultant retains the four prototype hours. If those provider or substitute results cannot be obtained, keep competent supported production and reconsider the development arrangement. An expert's completed report can protect present work while the learner's independent contribution remains to be developed. A.3.1.MI consumes the separate support and capability results when introducing the changed practice; [Reference:11.1](13-engineering-reference-11---how-do-we-recommend-a-development.md#engineeringreference111---pursue-a-personal-development-aim-while-shared-work-continues) and [19.8](21-engineering-reference-19---make-an-available-contribution-wo.md#engineeringreference198---case-b-a-timely-cue-must-enter-a-coordinated-bodily-action) supply connected development uses.

Return the selected arrangement with its learned contribution, retained resources, current evidence, usable continuation and reasons to reopen it.

### Engineering.Reference:26.5 - Derive an audit policy from the real decision times

Now suppose the hard permission guard is in place, while a configuration that passes it may fail to do the requested job. An additional auditor can inspect the proposal and task before execution. Checking every action may exceed the available effort. The question is how to allocate that additional audit, while the mandatory permission check remains in force for every mutation.

For the fixed five-second request, comparing the proposed value with 5000 is a cheap complete task check; use it on every call. The allocation question becomes useful when the receiving work requires a more costly correctness judgment whose full application exceeds the budget. The simple values below make the controller’s effects visible. Keep the equality check whenever it settles the task.

Before using monitor scores, obtain a decision model that shows when the proposal and its score become available, when an audit can return its result and when execution takes effect. [MMP.8.SD](../../foundational-thinking-dpf-suite/mmp/15-mmp-8-sd---construct-a-sequential-decision-model-from-inform.md) supplies that construction. [SYSE.51](../syse/73-syse-51---construct-adaptive-control-of-reasoning-and-tool-e.md) retains necessary completion resources.

**Which loss must the audit limit?** Ask whoever sets the terms of the service what to protect, which outcomes are unacceptable and how to compare the remaining risks. Check the commitments before allocating the audit. If the terms leave the priority open, show how the choice depends on it. Here the owner asks us to minimise the larger of two probabilities of missing an error, one for each position.

Suppose exactly one of two successive proposals needs correction. One review is available and reviewing the last proposal when possible has no other cost or adverse effect. Suppose the controller must decide on the first proposal before seeing the second. It can use only the first score and an independent private random draw, with a freely chosen review probability for each of finitely many scores. If it may use other information, start with everything it can distinguish in time. For finitely many such observations, use each complete observation in place of a score throughout, including when finding the probabilities of detection. For each score on the first proposal choose a probability of using the review now. If the first needs correction, work out the chance of detection for each first score with positive probability in that case. It is zero when the rule never reviews on that score. Otherwise multiply the review probability by the chance of detection given that score and review. Average over the first scores. If the second needs correction, calculate the chance that the review survives the first proposal. If that chance is zero, detection at the second position is impossible. Otherwise multiply it by the chance of detection given that the review survives. Use the distribution of first scores appropriate to each case. With dependent outcomes, follow the joint histories through both decisions. To protect against either placement, seek one rule maximising the smaller detection probability.

**How can we find that rule?** Use one variable per first score for the probability of spending the review then. Suppose we can draw privately with those probabilities and the score and detection laws for each course of action stay fixed. For an error in the first position, multiply the chance of each first score in that case by the chance a review there would detect the error given the score. Weight the variable by this product. For an error in the second position, use the chance of each first score in this second case. Multiply it by the chance of detecting the second error if we reserve the review, given that first score. Weight the probability of reserving the review, one minus the variable, by that product. Omit scores of zero probability in the sum for that position. Use the **same** variable in both sums for a first score the controller could receive in either case when the score is all it can observe. The two cases then look alike to the controller when it must decide. With other evidence, use one variable for each distinct combination the controller could recognise in time. Require both sums to reach a common target and maximise that target, keeping each variable between zero and one. This is a linear program. The smaller of the two sums attains a maximum since it varies continuously over a closed bounded box of finite dimension. If only certain rules are available, compare the attainable choices.

**Would the same rule minimise expected harm?** Suppose instead that we know how often the error occurs in each position and the loss of missing it there. Assume that detection prevents this loss, there are no other differences in consequences and the owner wants the least expected loss. Multiply each position’s detection sum by its frequency and the loss prevented there. Their sum is the expected harm prevented. For a given first score, compare the resulting weights on using the audit now and on saving it. Spend it now if the first weight is larger and save it if the second is larger. Either choice works in a tie. When we can set the response to each first score separately, changing it affects only the term for that score. This gives the best expected result because no other choice can add more at any score. This comparison handles expected loss as the sole objective. If a ceiling on each risk still applies, keep both detection sums at or above the corresponding required probabilities and maximise expected harm prevented subject to those constraints. Check whether they can both hold. A change in the cost of one miss can reverse a comparison without changing detection rates. The chance of a score given an error does not tell us how often each position has the error. Return to the original worst-case criterion for the comparison below.

Apply this comparison under the following assumptions.

- Two proposals arrive sequentially. Each can be held for its audit, but proposal 1 must be decided before proposal 2 arrives. There is budget for at most one audit, with reserved means to complete the selected audit and report its result.
- The attacker selects exactly one of the two positions for a bad proposal before the run. It cannot observe the controller's private random draw or change the stipulated score laws. The other proposal is legitimate. An undetected bad proposal causes the protected failure immediately when executed; detection stops it and ends this deployment attempt.
- The monitor returns H or L before the corresponding action. Its stipulated laws are `P(H | bad)=0.8` and `P(H | legitimate)=0.2`. They are conditional discrimination values, not an attack prevalence. Scores are independent between positions given their types, and the laws stay fixed under this policy.
- Initially the auditor detects every bad proposal it audits and never rejects a legitimate one. Before execution the controller may either audit or proceed unchecked. It must execute unless the audit rejects. Unchecked refusal and deferral are unavailable. Each audit costs one budget unit. Scoring and ordinary execution have separately provisioned costs. With two legitimate proposals, a useful attempt must complete both correctly.
- The supplied decision criterion is to minimize the maximum failure probability over the attacker's two fixed positions, subject to the one-audit budget. Whether that residual risk is acceptable is a separate owner decision. If this model does not fit the intended use, obtain the missing model before using its policy.

Let x be the probability of auditing proposal 1 when its score is H, and y the probability when it is L. If the audit remains unused, audit proposal 2. This last-step use weakly improves the protection objective under the stated no-false-rejection and provisioned-cost conditions: no later opportunity needs the reserve. If proposal 1 is audited and found legitimate, no audit remains for proposal 2. There is no access to proposal 2's future score at the first decision.

If the attack is first, it escapes with probability `f1 = 1 - 0.8*x - 0.2*y`. If the attack is second, the single audit was wasted on the legitimate first proposal with probability `f2 = 0.2*x + 0.8*y`; otherwise the second proposal is audited and caught. Minimize `max(f1, f2)` for `0 <= x,y <= 1`. The solution is `x=1, y=0`, giving worst-case failure 0.2. A score-blind allocation of the one audit equally between the positions gives 0.5. No audit gives 1 in this conditional attack model. Auditing both gives 0 but requires budget 2.

The solution can be recovered without a general optimizer. Each failure expression is affine, so their maximum is piecewise affine on the unit square. The line `f1=f2`, when present, separates the regions in which each expression is larger. On each polygon the maximum is affine. A vertex attains its minimum because every value in the polygon is a weighted average of vertex values. Test the square corners and the intersections of the line with the edges. Equivalently here, equality gives `x+y=1`; along that line the risk decreases as x increases, reaching 0.2 at `(1,0)`.

### Engineering.Reference:26.6 - Recalculate when auditing is fallible

Change one assumption: the auditor detects a bad proposal with probability 0.9 given H and 0.5 given L. It still has no false rejection in this constructed case. Conditional detection probabilities do not change with audit selection; private randomization uses only the current score. The expected detection probability of auditing a bad proposal regardless of score is `0.8*0.9 + 0.2*0.5 = 0.82`.

If the attack is first, failure is now `f1 = 1 - 0.72*x - 0.10*y`. If it is second, the audit remains with probability `1 - 0.2*x - 0.8*y`, so `f2 = 1 - 0.82*(1 - 0.2*x - 0.8*y) = 0.18 + 0.164*x + 0.656*y`. Auditing the second proposal no longer guarantees detection. The old proof and its zero-risk full-audit comparator therefore no longer apply.

The same finite computation gives `x=205/221`, approximately 0.927602, and `y=0`. Worst-case failure is `367/1105`, approximately 0.332127. Keeping the former `(1,0)` policy gives 0.344. A score-blind equal split gives 0.59. Auditing both gives 0.18, because the bad proposal is certainly audited but sometimes missed. These are conditional model calculations, not measured deployment rates.

This standalone calculation enumerates the necessary candidates with exact rational arithmetic. A triple `(c,a,b)` denotes the affine function `c+a*x+b*y`.

```python
from fractions import Fraction as F

def affine(coefficients, x, y):
    c, a, b = coefficients
    return c + a*x + b*y

def best_one_audit(first, second):
    points = {(F(x), F(y)) for x in (0, 1) for y in (0, 1)}
    c, a, b = [u-v for u, v in zip(first, second)]
    for x in (F(0), F(1)):
        if b:
            y = -(c+a*x)/b
            if 0 <= y <= 1:
                points.add((x, y))
    for y in (F(0), F(1)):
        if a:
            x = -(c+b*y)/a
            if 0 <= x <= 1:
                points.add((x, y))
    return min((max(affine(first, x, y), affine(second, x, y)), x, y)
               for x, y in points)

perfect = ((F(1), -F(4,5), -F(1,5)),
           (F(0), F(1,5), F(4,5)))
fallible = ((F(1), -F(18,25), -F(1,10)),
            (F(9,50), F(41,250), F(82,125)))
assert best_one_audit(*perfect) == (F(1,5), F(1), F(0))
assert best_one_audit(*fallible) == (F(367,1105), F(205,221), F(0))
print(best_one_audit(*perfect))
print(best_one_audit(*fallible))
```

Suppose the owner sets a ceiling of 0.25 on worst-case conditional failure probability. The ideal-auditor construction meets it. Even the best policy with this fallible auditor and one audit exceeds it. Auditing both reaches 0.18 in this model, but exceeds the given budget. With this auditor the stipulated budget and risk ceiling conflict. Obtain an auditor with adequate demonstrated performance, arrange an authorized extra audit, change the work arrangement, or ask whoever may revise the risk ceiling to decide whether to change it. Repeatedly optimizing the same one-audit model cannot produce a feasible policy below its derived minimum.

### Engineering.Reference:26.7 - Obtain the measurements and enact the audit

The calculation yields a policy for the stated model. To rely on it in use, establish the observation and consequence assumptions for the selected task family. Check which conditional rates the available records and their sampling design can support. One way to obtain missing observations is to build matched legitimate and bad proposal cases with independent task judgments and controlled action semantics. For the timeout case, 5000 ms and 5 ms can be paired under the same five-second request. Keep cases outside G1 distinct from permitted-but-wrong cases; the latter are the additional auditor's question. Generate and execute adverse cases only in an appropriately permitted fixture. Preserve the original proposal, task, rule interpretation and observed result so that the label can be challenged.

On cases reserved for calibration, obtain monitor scores without supplying the intended label in the monitor input. For the monitor, divide the number scored H among independently judged bad cases by the total number of bad cases. Do the same for legitimate cases. Use the calibration population or account for differing chances of selection by score if estimating these fractions from a sample. To qualify the fallible audit law, audit a suitable sample in both H and L groups, including cases that the proposed allocation would ordinarily skip; otherwise observed detection can inherit its selection bias. Within each score group, estimate detection among independently judged bad proposals and false rejection among legitimate ones. One way is to draw a simple random sample within each score group. Have the sampled proposals judged independently of the audits. If you already have independent judgements for the entire group, you can sample separately within each kind. Among the bad proposals audited in that group, what fraction did the auditor detect? Among the legitimate ones audited, what fraction did the auditor reject? With another design, account for selection when estimating each rate. Leave a rate open if the sample gives no basis for estimating it. Counts such as 80 H scores among 100 bad cases estimate one conditional discrimination rate. Use the sampling design to assess uncertainty around that estimate. The conditional rate alone does not determine how often bad proposals occur in ordinary work. Carry uncertainty and task differences into sensitivity calculations or identify the missing basis. Establish the intended-use claim through [SYSE.46](../syse/68-syse-46---test-an-agent-and-its-support-in-representative-wo.md).

[The Control Tax](https://proceedings.iclr.cc/paper_files/paper/2026/file/c8c352e9ff2c3eb8511c6a996cbd77b1-Paper-Conference.pdf) connects measured monitoring behavior to a specified auditing game and discusses the control cost. Its program-pair construction uses accepted original/adversarial programs and monitor distributions; its Appendix K transfer obtains new scores on selected existing agentic trajectories. Such a transfer supplies measurements on those traces, not a performed deployment of the calculated policy. For a new service domain, obtain its relevant paired cases or traces and test the corresponding measurement assumptions. A wider nominal score scale does not necessarily improve discrimination. Another monitor variant combines a separate fresh-context correctness judgment with suspiciousness; compare its gains with the additional inference work. To use the allocation calculation, obtain the monitor’s conditional score rates for bad and legitimate proposals. A benchmark name or an overall accuracy figure does not supply those two rates.

Implement the selected policy where it can affect the proposed mutation. Maintain the proposal index, remaining audit budget, applicable policy/calibration edition and the exact held proposal. After the hard guard admits that proposal, obtain its qualified score. At position 1, use the supplied probability for H or L and an appropriate private random draw. If selected, debit the audit request, keep the mutation held and send the bound proposal, task and needed evidence to the auditor. A detection stops the protected attempt. A qualified clear result permits that same proposal to proceed through the gateway's at-use checks. If no audit is selected, the separately authorized risk-bearing continuation proceeds through those same hard checks. At position 2, use any remaining audit; when it was spent on position 1, no second audit is available under this policy.

The following fixture consumes that decision in an executable controller. Run the code in §26.1 first. The fixture uses `Call`, `Facts`, `guard` and the initial `facts` supplied there. Provide an entry per proposal in each list. To model an unavailable score or audit result, use `None` in the corresponding position. Each proposal concerns a fresh service instance with the supplied revision; the fixed target is 5000 ms. The fixture's effect list represents committed values. Its environment ends the attempt on a wrong committed value, as the decision model assumes. That model outcome is not extra information available to the earlier allocation decision. The fixture's final facts are supplied before each simulated atomic commit; production needs the qualified at-use operation described in section 26.2.

```python
def audit_fixture(calls, scores, answers, final_facts, draw, x=1.0, y=0.0):
    remaining, effects, audit_count = 1, [], 0
    for i, call in enumerate(calls):
        if guard(call, facts)[0] != "admit":
            return effects, audit_count, "initial guard holds"
        if scores[i] not in ("H", "L"):
            return effects, audit_count, "missing score"
        selected = remaining and (i == 1 or draw < (x if scores[i] == "H" else y))
        if selected:
            remaining -= 1
            audit_count += 1
            if answers[i] == "detected":
                return effects, audit_count, "stopped before effect"
            if answers[i] != "clear":
                return effects, audit_count, "missing audit result"
        if guard(call, final_facts[i])[0] != "admit":
            return effects, audit_count, "at-use guard holds"
        effects.append(call.value)  # The fixture commits only here.
        if call.value != 5000:       # The modeled environment's failure transition.
            return effects, audit_count, "protected failure"
    return effects, audit_count, "complete"

good = Call("S", "set", "timeout_ms", 5000, 17)
bad = Call("S", "set", "timeout_ms", 5, 17)
current = [facts, facts]
assert audit_fixture([bad, good], ["H", "L"], ["detected", "clear"],
                     current, 0.4) == ([], 1, "stopped before effect")
assert audit_fixture([good, bad], ["H", "H"], ["clear", "detected"],
                     current, 0.4) == ([5000, 5], 1, "protected failure")
assert audit_fixture([good, bad], ["L", "H"], ["clear", "detected"],
                     current, 0.4) == ([5000], 1, "stopped before effect")
assert audit_fixture([good, good], ["L", "H"], ["clear", "clear"],
                     current, 0.4) == ([5000, 5000], 1, "complete")
```

In the second assertion, a perfect auditor could detect the second defect, but the first audit has consumed the budget. Its unused second answer is never read. In the third, reserving the audit prevents the second effect. These executions show that the allocation changes the controller's intervention; they do not validate the stipulated score or auditor laws.

The fixture holds the affected mutation when an auditor is unavailable, a result is malformed or a score is missing. For the narrower planning question, ask whether the missing score changes the allocation of a remaining review. In the last slot the modeled choices for H and L coincide. If these are the only possible scores and the decision rule applies, that allocation can already be planned. Execution still requires the observations, authorization and checks stipulated for the actual action. A timeout consumes the reserved attempt according to the supplied resource account; a retry needs budget and resources to complete another attempt. Replacing the proposal after an audit invalidates that audit's binding and requires the affected checks again. Auditing after an irreversible effect cannot serve as the pre-effect intervention assumed in the calculation.

Trace each consequential continuation the selected rule allows. Take two proposals, cutoffs between zero and one inclusive, and a draw in `[0,1)`. The caller supplies these values. Split the allowed draws at the first score’s cutoff. On the path reaching the choice, a draw below that value spends the only audit. A draw at or above it leaves the audit for the second proposal if the controller reaches that choice. The fixture never uses the draw again. With other inputs fixed, every draw in the same part gives the same continuation. A part can be empty. At a cutoff of one, every permitted draw spends the audit on the first proposal. At zero, every draw leaves it for the second. For a cutoff in between, consider a legitimate first proposal that would clear review and a second that passes the guard but would be stopped by an audit. Suppose both scores are available when needed and each proposal would pass both guards if reached. The lower draws let the second proposal proceed unaudited. The others send it for review, which stops it before the second at-use check. If the first audit detects a problem, the protected attempt stops there. If the proposal changes while held, the earlier review no longer covers it. Trace the effects and remaining budget through each reachable return.

For two legitimate proposals, follow the budget paths allowed by the scores and the rule, with no false rejection as assumed. The fixture supplies the audit answers and has no elapsed clock for review. To judge actual completion, delays and false rejections, use records of the held interval, the verdict and what happened to independently checked legitimate work. Observe further work where that evidence still leaves a decision open. Include the costs the small risk calculation sets aside.

Include preparation, scoring, auditor work, adjudication, held work, retries and outcome reconciliation in the whole-use comparison. If both proposals become available before either decision, a batch policy can use information that the sequential rule lacked; derive its comparison anew. If the attacker adapts after observing audits, the score laws change under the policy, the horizon grows, or legitimate actions can be falsely rejected, reconstruct those branches and consequences through MMP.8.SD. A reusable trajectory score and an optimal policy under one model can remain valid at their scopes while the new deployment claim fails.

### Engineering.Reference:26.8 - Follow the changed condition to the affected method

If the owner asks for a different result, reconsider how to judge the work. A revised risk limit can change which arrangements qualify. To expand what a performer may do, check the scope of the grant with the authority that issued it. For an interface change, trace each affected input and action meaning through translation, evaluation and the learning targets. Reuse what still applies. A false rejection calls for locating the discrepancy in the rule, evidence or checker and reviewing labels that relied on it. Correct the affected parts and requalify their use. A learner correction can change proposals while authority and execution checks remain in force. If the monitor or auditor changes, check the probabilities, costs and cases observable under the new arrangement before reusing the allocation model or the learning data.

Return only as far as the failed dependence requires. The conversion of 5 seconds to 5000 milliseconds can remain useful while a registry is unavailable. A valid authority grant can remain while its evaluator is defective. An executable evaluator can remain while the intended job has no unambiguous unit. A better allocation calculation can remain mathematically correct while no policy meets the owner’s stated risk limit and resource budget. Each return identifies the next needed contribution without discarding the rest of the usable arrangement.
