## SYSE.48 - Construct and Maintain Reusable Tools and Procedures

> **Type:** Method pattern
> **Status:** Stable

### SYSE.48:1 - Problem frame

**Use this when** repeated work or a missing operation may justify a reusable tool or procedural aid. Evidence from earlier attempts and the available operations can suggest a candidate. Establish whether the intended performer can already obtain a suitable aid and use it reliably.

The subject is the reusable operation or aid and its usable edition: a supported implementation or procedure, varying inputs, applicability, result, failure behavior and discovery. Which actions does the aid perform and which must the person or service using it perform? The result can be a qualified aid available to the receiving task, a decision to retain direct work, or an account of what still prevents construction or qualification.

Keep adequate direct work when a reusable aid offers no worthwhile improvement. Do not package an incident's accidental sequence simply because it succeeded once. A code file, a description of a skill and demonstrated ability to perform the task are different results.

### SYSE.48:2 - Problem

A harvested trace contains useful operations beside incidental constants, permissions and state. Replaying it can affect the wrong subject or silently reuse an obsolete assumption. Generated code can return without error while doing nothing useful. Even a correct operator contributes nothing when the next agent cannot discover it or recognize its applicability.

### SYSE.48:3 - Forces

Generality can reduce repeated work while concealing unsupported cases. More operators increase choice and maintenance cost. Consolidation can remove duplication or erase a useful distinction. An easy interface can hide preconditions that still matter. A convenient verification script can share the implementation's mistake.

### SYSE.48:4 - Solution

#### SYSE.48:4.1 - Recover the reusable contribution and compare direct work

Take one occasion for the work. Trace the result the next step needs back to an operation that could supply it. If no attempt exists yet, try composing available operations as in SYSE.47 §4.2. Compare any successful and failed attempts to find what recurs or is missing. Before copying the steps, ask which choices someone had already made for that occasion. How did they know which operation to use? What would another performer have to establish before using it again?

Vary an input and follow the effect through the operation. If the same way of working still gives the intended result, provide for that input. If a change calls for a different calculation or decision, give the performer a way to recognize when to use each or restrict the aid to the cases it covers. Keep a judgement with the responsible practitioner when the aid cannot make it. A past success suggests a candidate. Test the proposed range separately. Use F.0.2.MA when there is a further question of reconciling or allocating the contributions already recovered.

Separate the stable operation from values that vary by task and from incidental data that must not be retained. Recover input meaning, required state, permissions, output and effect semantics, and known defeating conditions. Use qualified domain definitions for the underlying operation and its acceptance criteria. If a needed operation, its meaning or its acceptance criterion is missing, use a qualified source or supplier to obtain it, or identify what prevents construction.

Compare construction, discovery, selection, execution, repair and maintenance with direct work. If a trial has already produced part of the aid, compare the work still needed to complete and maintain it with the remaining direct work. Include the trial when assessing the whole investment. For platform work, SYSE.39 develops this comparison. Construct the aid when its expected contribution, at the anticipated frequency of use, justifies that total effort. A one-off operation may be better left as a qualified direct invocation.

#### SYSE.48:4.2 - Construct the implementation or packaged procedure

Give the inputs that vary a place in the operation. These might include a subject identifier, measurement, unit or source edition. Check the meaning against the work itself. If a choice was settled by the original assignment, recover what settles it on this occasion. Check the state before acting and keep track of uncertain effects of earlier actions.

Match the output of each available operation to the input needed by the next. In a layout or procedure put the varying value where the performer will need it and show which operation supplies it. In software pass the value to the corresponding argument. Inspect the candidate, including any generated code. Check dependencies, hidden constants, access needs and failure paths. For a packaged procedure or worksheet, make the variable inputs, steps and completion conditions available in a form the assigned performer can use. Establish which means that performer will need to carry out the steps. A software operator can supply the missing operation while the model that invokes it stays fixed.

State accepted inputs, effects or supported actions, outputs, error returns and compatibility. Use SYSE.26/SYSE.27 for the software operator's supported interaction and recovery. Reject missing or unsupported inputs with a useful return. For an effectful operation, preserve attempt identity and recovery; do not turn a lost reply into an automatic replay.

#### SYSE.48:4.3 - Test meaning and effect beyond the harvested trace

Establish the property the receiver needs across its claimed range. Ground a guarantee in a derivation over permitted inputs or a complete finite check. To infer that guarantee from a smaller set, show why any failure in the claimed range would be exposed there. A single observed failure within that range can defeat the guarantee. For a claim about what happened in operation, use evidence from the work itself. When proving correctness step by step, or when later work relies on an intermediate result, identify what the partial result and whatever passes to the next stage must represent together. Establish it at the start and after every allowed step. Show why the final state gives the required result. Check that intermediate values fit the available representation and that the procedure finishes where promised. New inputs can expose an assumption the derivation leaves open. Use the domain’s result criteria and independently justified expected values or observations. Check the returned result and obtain or use evidence for each effect the criteria require. If that evidence is unavailable, identify the unverified effect. A run can return normally with an incorrect value or no effect.

Could the aid still be using a value fixed by the original task? Trace each variable from the new request or the applicable agreement to the operation that uses it. For each failure it must report, follow the failing step to what the caller can observe. Could skipping the work or suppressing the error still produce a report the caller would accept? Check the grounds of the comparison itself. A test generated from the same mistaken formula can agree on every input. Where an implementation question remains or a trial is due, use an authorized setting and attainable inputs that expose the suspected fault. Vary a value that should change the result. Exercise missing permissions, obsolete editions or other failures where the claim depends on the response.

Use SYSE.46 for reliance on the complete configured agent, including discovery, invocation and receiving use. When estimating performance on new cases from a sample, evaluate on cases kept outside construction and selection, with coverage suited to the intended use. An established input rule can settle a property for every input it covers. Use SYSE.49 where informative feedback is missing. Establish success from the required effect or evidence with known correspondence to it. A message emitted by the aid can merely announce completion.

#### SYSE.48:4.4 - Expose an edition that the next task can use

Start the short entry with work the user can recognize before knowing the name of the aid. Point to the condition that makes it usable and how to check it. Explain how to invoke the aid, which inputs it needs, how to interpret the outcome and what to do on failure. Where a user could still misapply a condition, show how to check it at invocation. Use A.15.8.MS to make it reachable in the selected support configuration. Where the receiving procedure needs it, expose it in the working material or tool view through SYSE.52 and connect it to the relevant step through SYSE.47. Use SYSE.42 for the selected aid or invocation.

For a claim about receiving use, establish whether the performer found the operator, chose it under its conditions, supplied valid inputs and used the result in the receiving task. Use an adequate existing observation or observe a representative use. If a step failed, locate it as far as the observations allow. Poor discovery, mistaken selection, binding failure, bad arithmetic and ignored output require different repairs.

Retain source provenance and relevant failure evidence separately from the callable operation. An episode in SYSE.43 can explain an operator's origin without becoming its specification.

#### SYSE.48:4.5 - Revise and consolidate without erasing meaning

When assumptions, primitives or interfaces change, identify the affected edition and supported uses. A.3.1.MV distinguishes Method-semantic changes, implementation editions, variants and retirement. Apply that distinction before relabeling a changed operator as the same result.

When two aids appear to overlap, trace what each would do on the same work. Vary a condition from one aid’s instructions that the other leaves open. Compare the actions, effects and evidence each supplies. Where they differ, trace the difference to the fact or decision the replacement would need. Can the replacement obtain it in time? Where it can, follow each possible answer into the action it selects. Where it cannot, group the uses that still look alike to it. Is there one action it can take in time that supplies the promised effects and evidence throughout the group? Check that users can still exercise each choice left to them and that the replacement handles every permitted outcome (§4.3). Consolidate when the combined implementation preserves useful distinctions and improves total use. Keep a fallback where it cannot serve a needed case.

Withdraw the affected uses of a callable edition when their required assumptions no longer hold. Withdraw the edition when it has no remaining supported use. Retain historical evidence and unaffected primitives; direct specialist help may remain available. Update discovery to the supported edition and its limits. Stop when the receiving question is settled by a qualified aid, continued direct work or withdrawal of an unsupported use. Otherwise identify the missing operation, meaning or evidence.

### SYSE.48:5 - Archetypal Grounding


#### SYSE.48:5.1 - Construct a column-and-carry worksheet


This example separates the relation the aid preserves from the values that change on each use. Repeated interrupted arithmetic loses the relation between carry digits and their receiving columns. The supplied operation is three-digit non-negative integer multiplication by one digit, with its ordinary correctness criterion. In the intact records each carry can be traced to the column that needs it. In the failed attempts a carry survives but its destination is lost. The engineer therefore gives the input, multiplier, each carry and the result fixed places in a column layout. For the handover in SYSE.47 add a mark for the last completed column. Leave the digit and carry positions open for the values of each case. Try the layout first with 347 and 6.

Construct enough result space for four digits and keep the carry row visibly aligned with its receiving column. The paper preserves those place-value relations. The person performs the arithmetic.

The place-value rule explains why the layout works for every permitted input when followed. Read the result digits and the next carry at their place values. Together they give the multiplier times the part of the number already processed. For example, after the units column, the 4 in tens and the 2 in units give 42. After tens, the 2 in hundreds and 82 in the lower places give 282, which is 47 × 6. At each new column, add the incoming carry to the digit product, write the units digit and carry the tens into the next column. This preserves the equality. After the last input digit, write any remaining carry in the next result position. Each digit product is at most 81. Starting with zero carry, adding at most 8 gives at most 89, so the next carry again fits one place. The largest permitted product, 999 × 9 = 8991, fits four places. A shifted carry row breaks the correspondence between a carry and the column that consumes it. Check the layout used, and observe use when the question concerns a person's performance. An input outside the integer or width conditions needs a suitable layout or Method.

Compare preparation, use and maintenance with ordinary paper or direct calculation. Retain an already adequate sheet when a new template adds no value. A reusable worksheet can enter an existing procedure, and SYSE.47 can build a procedure from an already adequate worksheet. The resulting aid and its tested use are different from a person's acquired unaided ability.


#### SYSE.48:5.2 - Parameterize a technical calculation


This example shows when an apparent input value stands for a decision. An engineering agent repeatedly asks a specialist to normalize measurements and perform a calculation. A successful record contains one customer's value and omits the unit. The specialist knew which unit that customer used from the agreement in force for those measurements. A later agent needs the unit or a way to recover that convention before doing the conversion.

The engineer and specialist separate the recurring operations. Obtain the measurement and establish its unit, check that the equation applies, normalize the value, calculate and return the result with its units and limits of use. The specialist supplies the equation, its domain and independent comparison results. The aid accepts measurements, unit information and the applicable equation edition. Where an agreement supplies the unit, retain how to identify the agreement that applies to this measurement.

For a function that normalizes length to metres, one metre and 100 centimetres should each give one metre. A function that returns one metre for everything passes that pair. Try 250 centimetres, which should give 2.5 metres, and check the subsequent calculation against the specialist’s result for a new input inside the domain. If two applicable-looking conventions disagree and the source cannot settle the unit, return the ambiguity. Also try an unsupported unit and an input outside the domain. The specialist’s interface specifies how to report each unsupported input.

For discovery without a supplied name, start with the measurement and the question. Follow the entry to the applicable unit convention, invocation and result. Can the next agent recover the unit and equation edition from what will be available? For actual use, check discovery and application as in §4.4. If the agent cannot find the function, repair discovery. If the wrong convention was used, repair the selection of the source. If a later equation edition changes an assumption, withdraw or repair the affected variant. Unaffected conversion primitives and direct specialist calculation can still support the task.

To establish whether the proposed function saves effort, compare its cost in use, including selection and maintenance, with repeated direct work. Retain direct work when it costs less overall.


#### SYSE.48:5.3 - Recover an outcome lookup from interruption traces


This example separates a reusable inquiry from the decision that uses the answer. After an interruption the engineer needs to know whether an earlier attempt changed the target and whether it could still do so. Make the request and attempt identifiers inputs to a wrapper. Have it consult the service about that attempt and return what the service establishes. Preserve the difference between a confirmed effect, a final outcome that rules out any effect, an unresolved attempt and failure of the lookup itself. Use F.0.2.MA if the recovered contributions still need allocation.

Test the wrapper on a different attempt A19 after developing it on A17. Give the two attempts different outcomes so a reference to A17 left in the code would matter. Test an unsupported lookup and a temporary failure of a supported one. In SYSE.45 the customer allows at most one effect across the request and a repeat can produce another. The receiving procedure has to account for every attempt on that request before considering a repeat. Even a definitive rejection of A19 leaves open what A17 did if both belong to this request. If A17 is still pending, it could take effect after a fresh attempt succeeds. The wrapper reports the result of the lookup. Repeating the original change inside the wrapper would hide a further attempt from the performer who has to account for the whole request. Keep the decision to act with the authorized performer. Use A.15.8.MS to make the tested wrapper and its limits discoverable and A.3.1.MV to distinguish its variants.

### SYSE.48:6 - Bias-Annotation

Successful traces favor familiar cases and hide failures that never produced a reusable artifact. Generated tests can inherit the same mistaken convention. For the proposed extension, establish which property must carry over and what could break it. One counterexample can refute a general claim. A domain argument covering every admitted input can establish the property directly.

### SYSE.48:7 - Conformance Checklist

- Distinguish the reusable operation, the choices made for the original occasion and those a later user will still have to make.
- Identify the inputs that can vary, the facts that determine applicability and how the performer can obtain them.
- Implementation, dependencies, permissions and recovery are inspectable.
- Grounds for each result cover its proposed use. The author can identify a condition that would defeat the result or the argument showing why the allowed variations preserve it.
- The supported edition can be found by its intended user. A claim about its actual use identifies the receiving task and the evidence for that use.
- Semantic change, implementation revision and retirement remain distinguishable.
- Consolidation preserves useful variants, evidence and required fallback.

### SYSE.48:8 - Common Anti-Patterns and How to Avoid Them

**Publish the successful trace as a universal skill.** Which choices had already been made for that attempt? Trace the result to the inputs and conditions it depended on. Vary those inputs within the claimed range. Where the operation must change, trace the difference to a sign the performer can use in time (§4.1). Justify coverage of the range (§4.3).

**Taking the absence of an exception as proof of success.** Start with what the recipient has to establish or do. From the original inputs and the rules of that work, derive the answer or a property any acceptable answer must have, independently of the aid. An answer that lacks a necessary property fails. Having that property can leave other checks open. For a change, compare the effect you predict with what actually happened. Try a case that would expose a skipped operation (§4.3).

**Merge functions with similar names.** Compare their supported situations, results and defeating conditions. Where the aids differ on apparently identical inputs, can one action give the required effects and evidence in every case still possible? Check which distinctions and choices users must retain and how the replacement can provide them in time (§4.5). Keep another route wherever it falls short.

### SYSE.48:9 - Consequences

A recurring contribution can become obtainable with less repeated construction. Count the work of making the operator available, checking compatibility and maintaining it. A support agreement can also assign that work to a provider. For later use or adaptation, keep the explanations and access to specialists that the intended participants need. Check their actual use when the conclusion depends on it.

### SYSE.48:10 - Architectural Rationale

An external operator is independently reusable across procedures, so its construction has a result distinct from memory retention, controller construction and parameter training. Keeping implementation, contract, Method meaning and observed capability separate makes revision and withdrawal precise.

### SYSE.48:11 - SoTA-Echoing

[SkillWeaver v1](https://arxiv.org/html/2504.07079v1) derives reusable browser functions from practice. Appendix D.2.1–2 explains how suppressing exceptions could pass verification and why an operation could not be tested without valid input data (§4.3). D.2.4–5 separates failure to call the function from choosing the wrong arguments (§4.4). Check the effects and terms of use of the actual service.

Retain trace-based parameterization and testing within supplied domain semantics. Compare direct work or a manually written operator on the same receiving use and total burden. Reopen qualification when source assumptions, interface behavior, supported inputs or actual receiving use changes.

### SYSE.48:12 - Relations

Use applicable domain operations and any available traces to develop a candidate when the frequency or consequence of its use justifies construction. F.0.2.MA reconciles or allocates already recovered contributions when needed; A.3.1.MV preserves semantic repertoire and edition distinctions; A.15.8.MS supplies discovery and usable guidance. SYSE.26/SYSE.27 govern the consumed software interface. SYSE.39 develops the burden comparison for platform work. Use SYSE.42 to invoke the operator and SYSE.47 to connect it to the receiving procedure. SYSE.43 retains relevant provenance; SYSE.49 supplies missing informative experience and SYSE.46 tests configured use. C.36.RP retains explanation and adaptation when continuity of practice is the concern.

### SYSE.48:End
