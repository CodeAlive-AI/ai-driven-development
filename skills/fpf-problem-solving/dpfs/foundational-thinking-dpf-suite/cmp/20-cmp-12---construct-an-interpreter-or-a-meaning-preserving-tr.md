## CMP.12 - Construct an Interpreter or a Meaning-Preserving Translation

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### CMP.12:1 - Problem frame

**Use this when** a calculation, rule language or program description has an intended meaning, but an effective way to execute it is missing, too costly or must change. You need to construct evaluation rules, translate the description into another executable form, or repair a translation that changes the result or behavior on which its user relies.

The reader can distinguish the admitted expressions and the operations they describe. The task is to turn those distinctions into an algorithm for evaluation or translation. Programs become inputs and outputs of that algorithm: a reader can examine how a rule is executed and change the rule's representation without silently changing its use.

The result is an interpreter or effective translation, with the correspondence needed to use its output. Depending on the question, the preserved observation may include returned values, state changes, interaction, failure or termination. An interactive use can also require that a choice remain in the user's hands. A compiler for a programming language, an evaluator for symbolic expressions and an interpreter for a decision language are different applications of this method.

Use an existing suitable evaluator or translator when it provides the needed behavior affordably. If you still need to decide what users must distinguish or do with the notation, compare cases in their work that could require different answers, evidence or actions, or leave different choices to the user (NOT.1 §§4.1–4.2). Once the task is clear, use NOT.2 for missing rules of formation, grouping and binding. If you know the question and the subject matter but lack a way to answer it from the expression, use NOT.3 to interpret the parts and read them together. Choosing a physical realization follows the computational construction and its actual resource requirements.

### CMP.12:2 - Problem

How can expression meaning be turned into effective evaluation and translation rules, so that the resulting computation preserves the observations needed by its user?

A mathematical interpretation can assign a meaning without providing an algorithm for obtaining it. A text substitution can preserve printed names while changing what they refer to. A translation can return the right value on a simple test while evaluating an unwanted branch, capturing another binding or failing to terminate on a previously terminating input.

### CMP.12:3 - Forces

| Force | What must be reconciled |
| --- | --- |
| Meaning and obtaining | Knowing what answer an expression denotes leaves the effective evaluation work to be constructed. |
| Local syntax and surrounding bindings | The same expression can refer to different values in different environments. |
| Equal final values and observable behavior | Order, effects, failure and termination can matter even when a returned number agrees. |
| Repeated interpretation and prior translation | Translation can save later dispatch work while adding construction time and retained code. |
| Compositional reasoning and execution context | A correct component must retain its meaning when combined with neighboring components. |
| Abstract operations and finite resources | Arithmetic range, stack capacity and foreign operations can change the admitted execution. |

### CMP.12:4 - Solution

**Recover the expression structure and observations → derive effective rules for evaluation or translation → establish the behavior the recipient needs → deliver the procedure or carry out the commissioned execution.**

#### CMP.12:4.1 - Recover the expression structure and the intended observations

Identify the constructors of admitted expressions and how their parts bind and compose. Work with a parsed structure when precedence, grouping or scope matters. Trace a name occurrence to its declaration or external input under the applicable rules. If several parses remain admissible, derive what they imply for the requested observations. Agreement can settle that use. Where they differ, a language rule or supplied context may select a reading. An evaluator asked to report all permitted results must cover the alternatives. Report unresolved ambiguity when a single intended reading is needed and its selection is still open.

Specify what evaluation receives and what its user can observe. Inputs can include the expression, name bindings, stored state and external responses. Outputs can include a value, changed state, a sequence of interactions or a failure. Distinguish a language-defined error from the absence of a defined operation. A translator can be required to preserve the former without being required to assign a meaning to the latter.

For a direct interpreter, specify which observations its evaluation must produce under the source language rules. For a translation, choose the required relation between source and target observations. Equal returned values may suffice for a terminating pure expression. An interactive program may require the same ordered events. Who chooses among permitted behaviors? An implementation may be free to supply any one allowed result. Keeping all results possible across runs is a stronger demand. A user entitled to choose needs a way to exercise each promised option when the decision falls due. Timing, memory use or a probability law belongs in this relation only when the receiving question uses it.

#### CMP.12:4.2 - Derive effective evaluation rules for each constructor

For each constructor, start with the effect it must have in the current environment and state. Which parts must be evaluated to obtain it? In what order, under which bindings and under what conditions? Write the next action using just the information available at that point. Pass the state produced by an action to the next action that uses it. Specify what happens on failure or a request for external input.

A literal supplies its value. For a name, obtain its binding. For a strict operation, evaluate the required operands in the specified order and apply the available primitive. For a conditional, evaluate its test and then only the selected branch when that is the language's rule.

Give binding an explicit operation. With a nonrecursive call-by-value binding and immutable lexical scope, evaluating `let x=a in b` first obtains a's value in the current environment, then evaluates b in an environment extended with that binding. The extension's scope ends with b. Nested use of the same printed name need not change the earlier binding.

For a function expression, construct an applicable value containing the parameters, body and the bindings its later execution needs. Such a value is a **closure**. To apply it under lexical scope, extend its saved environment with the argument bindings and evaluate its body there. If variables can change, distinguish names, storage locations and current contents so that a captured reference continues to designate the intended location.

State what operation the primitive performs. An instruction to select an element satisfying a condition needs a search or other obtaining procedure. An unbounded search must retain its possible nontermination. If the implementation language has different arithmetic, truth values or evaluation order, translate those operations deliberately rather than inheriting its defaults.

#### CMP.12:4.3 - Make control, progress and resource use executable

**Derive the continuation.** At each point where the evaluator must evaluate a part, write what to do when the answer arrives. Identify the values already computed, unevaluated parts, bindings and return destination that this remaining work will use. A recursive evaluator can keep that information on its call stack if the host provides the needed control and capacity.

For an explicit machine, make a frame for each distinct kind of return. Save the needed data in that frame and start the part. On return, inspect the frame, supply the result and perform the remaining operation or arrange the next evaluation. Start with a destination that delivers the final result. When the next evaluation does all the remaining work, it can use that destination directly. Returning to the caller's lexical environment need not undo changes to shared storage. For an exception, follow the language's handler and unwinding rules, including which effects persist.

Distinguish termination of translation from termination of execution. A compiler can finish by visiting a finite syntax tree even when the code it emits loops. For a promised finite evaluation, justify progress of the calls and primitives as well as the traversal of syntax (CMP.2 §4.4). Finite program text alone gives no bound on repeated calls.

Reaching a step limit establishes a cutoff. To return a resumable computation, preserve its control position, outstanding work, bindings, state and any interaction already committed. Resuming must not accidentally repeat an effect. CMP.1 supplies the limit on general termination decisions.

Count dispatch, lookup, live continuations, arithmetic, storage and recovery of the output. For a choice between interpretation and compilation, compare the costs of the intended runs. Charge compilation and any recompilation, storage of generated code and execution of that code. Compare with the setup and repeated work of the interpreter. Compilation can save repeated analysis until a rule changes. If only conversion is commissioned, report the translator's cost and the conditions its output requires.

#### CMP.12:4.4 - Construct translation from the evaluation structure

When only execution is needed, a suitable direct evaluator can suffice. For translation, choose a target with defined execution rules. State how it will represent source values, environments, control positions and observations. Include input conversion and recovery of the result. Check that admitted values fit its arithmetic and storage. CMP.8 supplies the qualified relation for a deliberate approximation.

**Can the target decide what to do?** Fix a request. At each decision, group the admitted originals consistent with everything the performer then knows. If none fits, investigate the mismatch. A guarantee of valid requests can narrow the group. If the performer must check validity, the verdict must agree throughout the group. Likewise, an exact answer must agree across the possibilities still open when the answer is due. When any one response will do, find one acceptable throughout that group. When all alternatives must survive, check coverage in the reverse direction too. For a choice kept by the user, apply §4.5.

To implement the answer, try the existing operation on the translated data. Compare it with performing the source operation and translating the outcome, including the required effects. When an intermediate correction is moved or omitted, NOT.4 §4.3 derives that comparison at the permitted stopping points. If the operation fails the test, construct another from available instructions or identify the missing capability.

**What information reaches the next operation?** Before acting, choose an instruction that works for all the cases the performer cannot yet distinguish. Follow every possible outcome. When writing the next record, group the histories again by the evidence the writer can use at that moment, including any new observations. Include the possibility of no visible change. The same evidence must support one update that works for every history in that group. Check the next request with the resulting record and the inputs then available. Show that one procedure works for every permitted continuation. If a needed distinction is lost, preserve it in the translation or obtain it in time (NOT.5 §§4.3–4.5).

**Derive the code from what follows.** At the exit from a fragment, write where the continuation expects its inputs, which earlier values it still needs and where control must go. Choose target instructions that establish those conditions from the results of the source parts. Work back to what each part must deliver. Arrange for the emitted instructions to execute in the order the source semantics requires. If a later part could overwrite a needed result, save it or choose another location. Preserve effects that should remain visible.

Use fresh names or scoped addresses to avoid capture. Place branch code behind the appropriate transfer of control. At each join, arrange for every incoming path to supply the state the next fragment expects. For a call, agree on argument locations, access to the saved environment, the return destination and handling of failures. Reordering or sharing an operation requires a reason that its order and number of executions still meet the observation requirement.

For several translation passes, show that each pass supplies the next one's premises and that composing their relations suffices for the final observation. Give a terminating conversion on the promised inputs. If conversion can reject a case, distinguish what successful translation preserves from which inputs the translator accepts.

#### CMP.12:4.5 - Establish the correspondence at the scope needed

For a direct evaluator, derive the required observation from its rules for the constructors, bindings and execution contexts the language admits. For a structurally recursive translation of a terminating expression language, use induction on expression construction. Include the context that surrounding code can supply, such as an arbitrary admitted environment, earlier stored values and the continuation after the translated fragment. A claim that works only with an empty stack may fail when two fragments are composed. Section 5.1 derives a claim that supports this composition.

**Which executions have to match?** To rule out extra target behavior, start with an arbitrary execution of the translated program. Show that some permitted source execution accounts for it. If every source behavior must remain possible, also start with each such behavior and find a matching target execution. Check the relation in the intended surroundings, including external inputs and calls. One favorable execution in each program proves neither inclusion for a nondeterministic language.

**Can execution start?** For each admitted input and environment, use the entry and calling rules to construct a valid initial state wherever a start is required. Checking all runs that have started would pass even if none could start. Count every possible startup failure as an outcome and check that the specification allows it, even when a successful start is also possible.

One sufficient argument for excluding extra behavior applies when the source has no undefined behavior on the admitted inputs and environments. Use it for ordered events and outcomes, including whether execution finishes.

1. Relate the control positions, pending work, bindings and stored values needed on the two sides. Match every possible target start with a permitted source start for the same input and external conditions.
2. From related states, match **each possible target step** by a finite sequence of source steps with the same visible events in order. Show that the resulting states are again related. For interaction, match the permitted replies as they become available.
3. At a target return, defined error or other allowed stop, show that the source can reach the corresponding outcome with no extra visible events. Rule out any other halt, undefined operation or stuck target. Distinguish a permitted wait for input from a failure to progress.
4. If you match some target steps with zero source steps, justify why the target cannot take such steps forever. One way is to assign related states a nonnegative integer that strictly decreases on each such step. It may reset when the source advances. Then an infinite target run has a matching infinite source run.

These obligations exclude an extra silent loop before a required result. If the promise depends on scheduling, timing, memory or probabilities, also establish the corresponding conditions. Alternatively, describe sets of terminating, diverging, failing or interacting behaviors. Derive the required inclusion or equality directly when the composition laws make that simpler and the sets capture what matters.

**Who can still choose?** At each reachable decision, list the options the source promises the user. Include target states reached by hidden steps. For each option, try the commands the user can issue in time. Follow a proposed command from every situation the user cannot yet distinguish. For a choice to be exercised in one command, the target must accept that command throughout the group and give only responses the choice allows. For a longer procedure, follow every possible intermediate response and select each next command using only what the user can tell by then. Check that the whole procedure delivers the promised effect. Start from the admitted initial states. After every possible response, show that the resulting states again support the required choices and responses. This lets the same procedure serve through repeated decisions. Check progress separately (CMP.14 §§4.2–4.6).

For an editor, compare paths from the same start to the same settings, including doing nothing. If the promise is to retain exactly the same opportunities for work, check them on every return. For exact restoration compare the resulting source models themselves, including details absent from the views. For independently editable settings, use C.37.MM.IE §§4.1–4.5 to construct replies and determine what the editor must remember under its stated conditions.

Separate a general preservation claim from a check on selected translations. A small comparison can expose a defective rule or settle a bounded receiving case. A claim covering every admitted expression needs an argument covering that class. Carry out the validation the task requires. For any remaining question, use C.11.DUA §4.2 to decide whether further testing, validation of a particular translation or a general proof would add enough to justify its cost.

#### CMP.12:4.6 - Run the construction and revise the failed correspondence

Return the commissioned result. When the evaluator or translator is itself a deliverable, supply it with the input, binding, execution and recovery conditions its recipient needs. For a requested execution, obtain and return the required observation. A trial on a meaningful input can also help resolve an outstanding design question. If a comparison fails, locate the changed constructor, binding, primitive, control rule or value correspondence.

A changed language feature or execution context reopens its dependent translations. Preserve unaffected rules. Adding assignment requires revisiting captured bindings; changing integer arithmetic requires revisiting arithmetic correspondence; allowing externally supplied code requires examining the contexts with which translated components interact.

### CMP.12:5 - Archetypal Grounding

#### CMP.12:5.1 - Derive an arithmetic interpreter and stack translation

Expressions are integer literals, names and binary addition, subtraction or multiplication. An environment ρ supplies every free name. Both source and target use unbounded integers. The source evaluator returns a literal, looks up a name, or evaluates the left operand and then the right operand before applying the operator.

The target stack is written from bottom to top. `PUSH n` appends n; `LOAD x` appends ρ(x). For `ADD`, `SUB` or `MUL`, pop the right operand b and then the left operand a, and append respectively `a+b`, `a-b` or `a*b`.

Ask what the next instruction needs. The arithmetic instruction needs the right operand on top of the left, above any stack already there. The first fragment must leave its result available while the second runs. Compile each expression to append one value. This gives the following compiler C.

- `C(n) = PUSH n`.
- `C(x) = LOAD x`.
- `C(a op b) = C(a); C(b); OP`, where OP is the matching target operation.

The useful induction claim is: for every admitted ρ and every initial stack S, running `C(e)` leaves `S · [eval(e,ρ)]`, with earlier entries unchanged. Literals and names append the required value. For a binary expression, the induction hypothesis for a gives `S · [eval(a,ρ)]`; applying the hypothesis for b to that whole stack appends `eval(b,ρ)`. OP replaces just those two entries by their required combination. This proves the claim and supplies the composition condition.

With ρ(x)=5, compile `(x+1)*(x-2)` to:

```text
LOAD x; PUSH 1; ADD; LOAD x; PUSH 2; SUB; MUL
```

Starting above an earlier stack value 99, push 5 and 1 and replace them by 6. Push 5 and 2 and replace them by 3. Multiplication leaves `[99,18]`. Each syntax-tree node emits one instruction. Arithmetic costs depend on the sizes of the integers.

How much room does the claim about an arbitrary earlier stack require? Let `p(e)` count extra stack entries at the peak. A literal or name needs one. For a binary expression, `p(a op b) = max(p(a), 1 + p(b))`. One earlier result stays live during b and the final instruction pops before pushing. Here the stack needs three free entries above 99. For a bounded stack, include this capacity in the premise or implement the computation another way.

**Changed arithmetic.** Suppose the target uses unsigned eight-bit wraparound. For `x+1` at x=255 it returns 0, while the source returns 256. A wider word can cover this case. For a fixed width, justify a range covering the admitted inputs and required intermediate results. To support unbounded integers exactly, use a representation that can grow and account for its resource demands. Changing the required result to modular arithmetic changes the question.

#### CMP.12:5.2 - Preserve a function's binding when its call site changes

Extend the evaluator with nonrecursive call-by-value `let`, immutable lexical bindings, function values and function application. Evaluate:

```text
let x = 2 in
  let f = (lambda y: x + y) in
    let x = 100 in f(3)
```

The name `x` is free in `lambda y: x + y`. Creating `f` saves the function body, its parameter `y` and the environment in which `x` is 2. Calling `f` extends that environment with `y = 3`. Looking up `x` there gives 2, so the body `x + y` returns 5. Looking up `x` in the caller's environment would give 100. The body would then return 103 under that different binding rule.

The closure makes a rule available as a value without discarding its needed surroundings. A procedure can return it, receive it as an argument or construct a new closure that composes it with another rule. Each later application follows the saved bindings and the new arguments.

**Changed feature:** now permit assignment to the original captured x after creating f and before entering the inner `let x = 100`. If the language specifies capture of that variable's location, assigning it 7 makes `f(3)` return 10. Keeping a copied value 2 would instead return 5. Represent the environment as names mapped to locations and obtain current values from the store. A later shadowing declaration must allocate a different binding. Revise the capture and lookup rules without changing the arithmetic rule.

#### CMP.12:5.3 - Preserve which operation is executed

Let `ifzero(test,a,b)` evaluate test and then only a when the result is zero, otherwise only b. Use exact rational division with a defined error on a zero divisor. The expression `ifzero(x,0,10/x)` returns 0 at x=0 and 5 at x=2.

A translation that evaluates all three parts and then selects a value raises the unwanted division error at x=0. Instead generate fresh labels and conditional control:

```text
LOAD x
JZ zero
PUSH 10; LOAD x; DIV
JMP end
zero: PUSH 0
end:
```

`JZ` pops the test and jumps on zero. Otherwise execution continues. `JMP` transfers control unconditionally. `DIV` pops right then left, signals the specified error on a zero divisor and otherwise appends the exact quotient of left by right. Resolve each fresh label to its instruction position. At x=0 the program skips the division and pushes 0. At x=2 the other path pushes 5. Both paths reach `end` with one new value above the original stack. The nonzero branch needs room for two additional entries. At x=3 it must return `10/3`. A target that truncates to 3 would pass the two earlier comparisons.

For commands with the same branch rule, use these control transfers with code for each command. Check the required effects and stack at the join. A command may leave no value.

If the source requires evaluation of both branches, derive the permitted order and the required effects and failures from that rule. Revise the preservation claim and change the code wherever it would violate that claim. For instance, if `ifzero` evaluates both alternatives before selecting a value, the code above still returns 0 at `x=0`. A correct translation under that rule must signal the division error there.

#### CMP.12:5.4 - Preserve completion through internal steps

The source instruction is `return 7`. The receiving use requires that return. The caller supplies a nonnegative integer k and can enter the translated code with its counter set to k. The target takes k internal steps and then returns 7. Relate each of those internal positions to the source just before its return. Each target step matched by no source movement reduces the remaining count by one. At zero the target returns and the source can match that return. For every finite k the counter proves that the internal phase finishes, so the target supplies the required result.

Change the target to `loop: goto loop`, leaving `return 7` after this loop. Each internal step goes back to `loop`, so the return is unreachable. The target can now take infinitely many steps with no matching source advance. A correspondence that allows arbitrarily many silent steps without a completion argument would hide this failure. Restore a finite internal phase to meet the required return. A missing entry point would defeat the same promise even earlier. In that case there is no first step to check.

Internal steps can also take a choice away without delaying completion. After a return to the same settings, a program either preserves the effects of two buttons or silently exchanges them. Both effects remain possible either way. The user sees the same display and has one press to obtain a chosen effect. Neither button reliably gives the requested effect. Keep the assignment fixed or reveal it before the choice.

Could the editor reset those buttons to the standard assignment and then undo the reset? One reset instruction works for either starting assignment. Suppose it reports reliably whether it changed the assignment. Save that bit in the undo record. On undo, swap the buttons back if the bit records a change. Otherwise leave them alone. If the reset leaves only the standard assignment and no other information about the earlier state, an exact undo is impossible. The same remaining data would have to yield two different assignments.

### CMP.12:6 - Bias-Annotation

A familiar implementation language can silently supply truth tests, numeric limits, scope or evaluation order. Recover the intended operation before reusing that default. The arithmetic, closure and conditional cases each show a different observation lost by an apparently straightforward implementation.

### CMP.12:7 - Conformance Checklist

- Expression formation and binding support the requested observations across the readings the language and its context admit. A choice of one reading has the grounds the use requires.
- Every required evaluation step has an available operation and an explicit control rule.
- A promised translation terminates on the descriptions it must translate. For each admitted input and environment, verify that execution can start when required. Check that the specification permits each possible startup failure under those conditions, even when a successful start is also possible.
- A direct evaluator implements the required source observations. A translation accounts for every target behavior in scope and, when required, preserves every source possibility. In either case execution, including internal steps, meets the progress requirement.
- Users can recognize and exercise each promised option with the information and means available when they choose. Every possible reply respects their choice and preserves the required continuation. Any record needed for later decisions can be updated from evidence available to its writer at the time.
- The preservation argument includes the surrounding state or context needed for composition.
- The cost comparison covers the commissioned work under the stated arithmetic and storage assumptions. When choosing how to run a program, include both translation and subsequent execution on the translated path.
- A changed rule or failed comparison leads to a specific reconstruction.

### CMP.12:8 - Common Anti-Patterns and How to Avoid Them

| Tempting move | Failure | Useful repair |
| --- | --- | --- |
| Copy the implementation language's defaults | The interpreted language acquires unintended arithmetic, scope or order. | Implement the source operation and its conditions explicitly. |
| Substitute names by spelling alone | A new binder captures an unrelated occurrence. | Preserve binding through fresh names, locations or scoped addresses. |
| Evaluate every child before choosing a branch | In a language with selective evaluation an unchosen branch may fail or produce an effect. | Follow the source control rule in the interpreter or emit code that transfers control to the selected branch. |
| Prove a stack fragment only from an empty stack | The result cannot justify embedding after another fragment. | Establish its effect above any admitted earlier stack. |
| Treat a timeout as a divergence result | A terminating run may simply need more steps. | Report the cutoff. Supply a suspension only with enough state to resume, or give a separate argument for divergence. |

### CMP.12:9 - Consequences

Descriptions of computations become material for further computation. A reader can construct an evaluator, remove repeated interpretation work, combine translated fragments and diagnose a changed result through its binding, control or representation rule.

Preservation is relative to the observations and contexts selected. A useful translation may leave a reverse translation unavailable, settle a choice left to the implementation, or preserve values while having different resource costs.

### CMP.12:10 - Architectural Rationale

An expression, its mathematical meaning, an evaluator and one execution are different objects in this work. Keeping their correspondence visible lets operations themselves become inputs to constructive transformation. MATH.17 and MATH.18 provide the mathematical composition and interpretation; algorithmics supplies an effective evaluator or converter and explains its execution.

The preservation claim includes composition because translated fragments are normally used together. The arbitrary earlier stack, captured environment and selected branch are three forms of context that change what a local construction must retain. State-based and behavior-based descriptions offer different ways to carry that argument across a larger language.

### CMP.12:11 - SoTA-Echoing

[SICP's evaluator](https://sicp.sourceacademy.org/chapters/4.1.1.html) makes constructor cases and the environment used at application explicit. Use this approach in §§4.2–4.3 to recover decisions that an implementation language can silently make. [SICP §5.5.4](https://sicp.sourceacademy.org/chapters/5.5.4.html) checks which registers a later sequence needs and an earlier one changes. Use that comparison in §4.4 to derive the saves required by a continuation. [Bahr and Hutton's compiler derivation](https://people.cs.nott.ac.uk/pszgmh/ccc-appendix.pdf#page=4) shows how the remaining code and stack enter the claim used to calculate a translation. Compare interpretation and compilation again if execution frequency, primitives or invalidation costs change.

The [CompCert manual, §1.2](https://compcert.org/man/manual001.html) limits its guarantee to successful compilation. For source programs free of run-time errors the compiled behavior is one of the permitted source behaviors. Its treatment of undefined behavior can allow a more defined result. Time and memory use lie outside that observation. In §5.3 division by zero is a defined error when executed, so the translation must honor that rule. CompCert's [backward simulation conditions](https://compcert.org/doc/html/compcert.common.Smallstep.html#bsim_properties) distinguish existence of an initial state from matching possible starts. Its [definition of program behavior](https://compcert.org/doc/html/compcert.common.Behaviors.html#program_goes_initially_wrong) counts absence of an initial state as failure. Use these distinctions with the step, final state and progress checks in §4.5.

For interactive replacement, [de Alfaro and Henzinger, *Interface Automata*, §4, definitions 11–15](https://web.cs.wpi.edu/~heineman/html/teaching_/CS562/p109-de_alfaro.pdf#page=9) give the two directions used in §4.5 for shared services. The implementation must accept the specified inputs and issue only permitted outputs. The comparison includes internal steps and the states reached next. Also establish what the user can distinguish and do, and the progress and resource guarantees the use requires.

For larger compositions, [*Denotation-based Compositional Compiler Verification*, §7](https://arxiv.org/pdf/2404.17297#page=27) develops refinement of sets of behaviors, including terminating and diverging executions. Use that approach when the language's operations on behaviors preserve the relevant failures, interactions and outcomes and simplify the proof. Direct induction or a state correspondence can suffice for smaller fragments. Changed control features, module interaction or proof costs can reverse the choice.

### CMP.12:12 - Relations

- **NOT.2 and NOT.3** supply expression structure and intended meaning. **NOT.4 §4.3 and NOT.5 §§4.3–4.5** test which operations and distinctions survive a transformation or translation.
- **MATH.5, MATH.17 and MATH.18:** supply extension through expression construction, operations on operations and interpretation/composition arguments.
- **CMP.1:** supplies effective conversion and answer recovery for computational reductions; interpretation here also retains the required execution behavior.
- **CMP.2, CMP.3 and CMP.10:** supply recursive construction, sharing and computational representation choices used by an evaluator or translator.
- **CMP.8:** qualifies deliberate approximation of represented values.
- **CMP.15:** composes independently added expression variants and operations when new required combinations need their own implementation and preservation conditions. A sufficient closed interpreter does not require that extension architecture.
- **C.29.2 and C.29.3:** supply the surrounding computational formulation and physical realization questions.
- **C.11.DUA §4.2:** distinguish required validation or proof from extra work that could improve the answer, its grounds or its use.

### CMP.12:End
