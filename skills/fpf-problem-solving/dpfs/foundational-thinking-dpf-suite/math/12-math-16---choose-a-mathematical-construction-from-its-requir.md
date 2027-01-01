## MATH.16 - Choose a Mathematical Construction from Its Required Maps (Universal Property)

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### MATH.16:1 - Problem frame

Use this pattern when you need a mathematical object but have not decided how to construct it. You can describe what should be recoverable from it, what data should determine it, or which functions it must support. The difficulty is choosing among constructions that can all look plausible while supporting different uses.

For example, a result may need to carry two answers together, carry either kind of answer, or combine answers that agree about a shared quantity. These requests lead to different mathematical objects. Choosing a familiar representation first can hide the difference until a later operation fails.

Start by naming one operation the new object must support and the information that should determine its result. Draw the corresponding functions, including their directions. A useful first result is a requirement that distinguishes two candidate constructions. Continue to a construction and its use when the question needs them.

The method develops a **universal property**: a specification of an object through the maps it must admit and the equations those maps satisfy. The main route uses sets and all functions between them. The reader needs elementary sets, function composition and equality; the remainder example also explains the modular arithmetic it uses. Paragraphs marked **Additional structure** are optional and assume knowledge of the named mathematical theory.

If an available object and operation already answer the question, use them. A universal specification becomes useful when choosing, explaining, comparing or changing the construction is part of the work. Establishing the property for every allowed input needs an argument; working a few examples can expose a failure but cannot establish that general claim.

### MATH.16:2 - Problem

A familiar notation can suggest an object without explaining why it has the right structure. A pair of entries, a sequence, an equivalence class and a tagged alternative may all hold related information, yet the operations available on them differ.

Even an apparently adequate requirement can leave the object underdetermined. An object from which two entries can be recovered might also contain an extra entry. To say that the first two entries determine the whole, we need a further condition. Without it, a later map may require information that the proposed construction never supplied.

The problem is to turn the intended use into a mathematical specification, construct an object that satisfies it, and derive the maps and comparisons needed next.

### MATH.16:3 - Forces

| Force | Tension |
| --- | --- |
| Familiar representation and needed operations | A convenient notation can make calculation easy while omitting a required construction or recovery. |
| Recoverable data and additional choice | Recovering the inputs leaves open whether they determine the complete result. |
| General specification and existence | A universal property can identify the desired object even when it has no realization in the chosen setting. |
| Structural sameness and computational effort | Two constructions can support the same maps while requiring different work to calculate with them. |

### MATH.16:4 - Solution

**Local mantra:** start from the use; choose maps and laws; construct the object; derive its uses; when the use changes, revisit the maps and laws it relied on.

#### MATH.16:4.1 - Express the needed use as maps and equations

Describe what a user of the mathematical object will put in and obtain. Introduce symbols after those meanings are clear. A function `f:X -> A` takes an input in X and returns one element of A. Its direction matters: receiving an A and returning an X is another operation.

Hold the supplied data fixed and try varying a proposed result. Where there is a next operation, try each alternative there and compare the results. Check separately which alternatives the problem admits. If the alternatives lead to different consequences that matter to the user, or the problem admits only some of them, look for the input or rule that settles the difference. Keep the admissible possibilities open where the data do not decide between them. A product, for instance, must assemble the component maps into exactly one map with the given projections. If several outputs are acceptable and the user only needs one, find a suitable output or selection rule. If uniqueness matters, show why no other result can satisfy the same conditions. Where another participant makes an independent choice, include its possibilities in the domain of the promised result.

These examples show how the required use determines which maps to seek.

| Needed use | Maps and question to formulate |
| --- | --- |
| Carry any two supplied components together and recover each one. | Seek two projections. For every allowed source and pair of component maps from it, can you form a map into the proposed object that gives back those maps under projection? Require uniqueness if the components must determine the whole (§4.2). |
| Carry either kind of input and let the two processing rules determine how to process the whole. | Seek a map from each input object into the combined object. For every allowed destination and pair of processing rules into it, is there exactly one map from the combined object to that destination that recovers each rule on its input branch (§4.2)? |
| Combine components that must agree about a common quantity. | Express both accounts of that quantity in one codomain and require equality. |
| Identify inputs while retaining selected answers. | Which maps give the same answer on identified inputs, and therefore can operate on classes? MATH.2 supplies that quotient construction. |
| Interpret everything built from generating operations. | Which assignment to generators extends to a map preserving the operations? MATH.5 supplies the extension and its uniqueness. |

Choose the mathematical setting along with the maps. In the main route, the objects are sets and the permitted maps are all functions between them. A category specifies a setting through its objects, maps, identity maps and associative composition.

**Additional structure -- groups and topology.** For groups, choose homomorphisms preserving the group operation; for topological spaces, choose continuous functions. These choices change what must be constructed and proved.

#### MATH.16:4.2 - State the universal property before choosing an encoding

To find the maps and equations that express the intended use, compare the proposed object with every permitted way of supplying or processing its data.

1. Fix the objects already given by the question, together with their maps and laws. They remain the same throughout this comparison.
2. Introduce a variable object X for a possible source of data, or Z for a possible destination. Describe the maps and equations that make it an allowed instance of the needed use. Consider every permitted instance. For example, a source of two components supplies functions from X to each fixed component set.
3. Seek an object P with the maps through which it will be used. Ask how an allowed instance should relate to P: should its data assemble into P, or should processing extend from P to a destination? Draw that comparison map in the corresponding direction.
4. Combine the comparison map with P's use maps in the order their domains require, and equate the resulting routes with the original maps. Require a comparison map for every allowed instance, and uniqueness when the supplied data should determine it completely.

This specifies the behavior a construction must realize. If the intended use leaves the maps or agreements undecided, return to that choice before asking for a universal object. Section 4.3 derives the prepared function from its later use. Section 5.4 shows how to apply it.

Suppose the question requires two recoverable components in A and B, and those components must determine the entire result. A and B are fixed; a trial source X supplies maps to both. Seek an object P with projections `pA:P -> A` and `pB:P -> B`.

For every allowed object X and maps `f:X -> A`, `g:X -> B`, require a unique map `<f,g>:X -> P` such that:

`pA composed with <f,g> = f`;

`pB composed with <f,g> = g`.

These equations say that forming the combined result and reading either component returns the supplied component. Uniqueness says there is no further choice in that combination. Any map `h:X -> P` is consequently recovered from its components:

`<pA composed with h, pB composed with h> = h`.

An object with these projections and property is a **product** of A and B. Its specification describes both how to construct a result and how to use it.

Now suppose the components must agree through maps `s:A -> C` and `t:B -> C`. Seek projections that satisfy:

`s composed with pA = t composed with pB`.

Require a unique combined map only for f and g satisfying `s composed with f = t composed with g`. This is a **pullback** of s and t: it combines precisely the data compatible under that equation.

To choose an object for either kind of input, reverse the mapping question. Seek maps `iA:A -> S` and `iB:B -> S` that place the inputs in the new object. For maps `f:A -> Z` and `g:B -> Z`, require a unique map `[f,g]:S -> Z` with `[f,g] composed with iA = f` and `[f,g] composed with iB = g`. This is a **coproduct**. In sets, a tag can preserve which input was supplied, so the processing rule can select the correct branch.

The comparison points into the product or pullback and out of the coproduct. Its direction follows the needed operation: assemble supplied components or extend supplied processing rules.

#### MATH.16:4.3 - Construct an object and establish the property

In sets, the product is the set of ordered pairs `A x B`. Use the coordinate projections and define `<f,g>(x)=(f(x),g(x))`. Both projection equations follow by reading the corresponding coordinate. Any function with those projections must return that same pair at every x, which proves uniqueness.

If the two fields come from one admitted source state, the pair of maps defines its report in the product. To find all possible reports, take the pairs produced as that state varies. This image can be a proper subset of the product. Membership establishes that a report is possible. To identify which report occurred, use information about the actual state or its record.

For the pullback, form the subset:

`Q={(a,b) in A x B | s(a)=t(b)}`.

The same pairing formula lands in Q exactly when the compatibility equation holds. Reading the coordinates again proves uniqueness. If no pair meets the compatibility requirement, Q is empty and is still a valid pullback in sets.

For a coproduct of sets, distinguish the two input branches with tags 0 and 1:

`S=({0} x A) union ({1} x B)`.

The injections are `iA(a)=(0,a)` and `iB(b)=(1,b)`. Define `[f,g](0,a)=f(a)` and `[f,g](1,b)=g(b)`. Every element has one of these forms, which establishes existence and forces the rule uniquely. Even when A and B are the same set, the tags keep the two branches distinct. For `A=B={0}`, handlers `f(0)=0` and `g(0)=1` therefore extend to a function taking `(0,0)` to 0 and `(1,0)` to 1.

**How do I construct an object I can apply later?** In sets, suppose a setting x in X and an input a in A give the result `eX(x,a)` in B. After receiving x we want to pass on the prepared operation. Two operations count as the same here when they give the same result on every input. This tells us what to retain for x, namely the function taking a to `eX(x,a)`.

Take `E=B^A`, the set of all functions from A to B, and define evaluation by `ev(k,a)=k(a)`. For every `eX:X × A → B`, set `h(x)(a)=eX(x,a)`. Then `ev(h(x),a)=eX(x,a)`. This equation specifies the value at every argument, so h is unique. This conversion is called **currying**. Check that every later input is admitted with every setting before using this argument. If only certain pairs are admitted, the equations on those pairs alone specify no values elsewhere. If at least one pair is left unspecified and there are at least two possible results, different total extensions exist. With no possible result even one extra input prevents a total extension. To pass on which inputs are available as well as their results, prepare for each setting the partial function with exactly that domain. Its domain and its specified values determine it. If the receiver can only use a total function, establish how it should treat the remaining inputs or show why none can occur in that use. If cost or the manner of obtaining an answer matters, recover that part of the procedure separately (MATH.17, CMP.12).

**Additional structure -- groups and topology.** Establish that the object and maps have the chosen structure. For groups, define product multiplication componentwise. If f and g preserve multiplication, then their paired map does too, because each coordinate does. For a pullback of group homomorphisms, the compatibility equation is preserved by multiplication and inverses. A construction with continuous maps requires the appropriate topology and continuity arguments.

Use a known applicable construction when available. For quotient and generator questions, MATH.2 and MATH.5 provide the detailed operations. If the required object cannot yet be constructed, identify the unresolved existence or construction question. An existence theorem may supply a result for reasoning while leaving an effective way to obtain its elements for further work.

#### MATH.16:4.4 - Derive the next map, comparison or operation

Use the universal property to build the map the question needs. For a product, give the two component maps. For a pullback, also establish their agreement in C. For a coproduct, give a processing rule for each input kind.

The property also supplies equality tests. Two maps into a product or pullback are equal when both their projections agree. Two maps out of a coproduct are equal when composing each with iA gives equal maps and composing each with iB gives equal maps. This lets you compare an entire map through its required parts.

It can compare different constructions of the same object. If P and P' satisfy the same product property for A and B, the projections of each determine a map to the other. Composing these maps preserves both projections. The identity does too, so uniqueness makes the composites identities. Thus the two constructions are isomorphic by the maps that preserve their projections. MATH.7 develops the transport of further structure when a usable bijection has been obtained.

A new operation on the components needs a compatibility test. Here take Q to be the pullback of sets and `u:A -> A`, `v:B -> B` to be functions proposing updates. They induce a function `(a,b) -> (u(a),v(b))` on Q exactly when:

`s(u(a))=t(v(b))` whenever `s(a)=t(b)`.

The original agreement does not ensure agreement after the update. For a failing pair, compare the two proposed images in C. If `u` is fixed, collect `s(u(a))` for all `a` paired with a given `b`. Two different values exclude any single choice for `v(b)`. For one value, look for an allowed `v(b)` that `t` sends to it. If no `a` is paired with `b`, the agreement imposes no restriction there, but a total `v` still needs an allowed value at `b`. Reverse the roles when `v` is fixed. Check whether one pair of allowed update functions can satisfy the equation for every pair in Q. If none can, report the conflict before proposing any change to the shared relation. This gives a way to work on operations themselves while keeping their required uses visible.

**Additional structure -- groups.** When the update must also be a homomorphism, establish preservation of the group operation. Agreement of the updated components alone establishes only a function on the set of compatible pairs.

#### MATH.16:4.5 - Use the result and return to a changed requirement

Return the construction with the maps and conditions needed by its consumer. A name such as “product” helps recognition; the projections, formation rule and applicable laws let the receiver use it.

For a mathematical question, stop with the required map, equality, usable construction or demonstrated obstruction. For computation, obtain the procedure and resources needed for the chosen representation through C.29.2. To finish listing a pullback by exhaustive pair testing, obtain finite lists covering the candidates, computable images and a terminating equality test. Finitely many matches alone give no stopping point.

For an application to another subject, C.29 supplies the correspondence that gives the mathematical objects and equations their subject meaning. To write a compatibility equation, express the shared quantity on both sides using the same reference, units and occasion. Derive the relation from the connection itself (§5.3). Check what each measurement can establish about those values. A pairing of functions on one input describes a different operation from two executions that modify a shared input. For the latter use, first specify which values each step reads and changes, and which intervening steps are permitted. Use that account to decide whether a function construction represents the work; the pairing alone leaves those interactions unspecified.

When the question changes, return to the affected mapping requirement. Adding agreement can turn a product question into a pullback question. Needing to accept either input can call for a coproduct. Needing only selected answers can call for a quotient. Retain the earlier construction while it still serves its question.

### MATH.16:5 - Archetypal Grounding

#### MATH.16:5.1 - Two classifications, then one shared integer

Two separately chosen integers have been classified. The first report gives its remainder modulo 2; the second gives its remainder modulo 4. The task is to combine the reports so that both can be recovered, and to add combined reports by adding their corresponding remainders. The two reports should determine the complete combined result.

Let `A={0,1}`, with addition reduced modulo 2, and `B={0,1,2,3}`, with addition reduced modulo 4. Adding the two reported numbers into one number loses recovery: reports `(0,1)` and `(1,0)` both give 1. Keeping a pair supplies both projections and requires no additional choice. All eight pairs are possible because the original integers may be chosen separately.

Now both reports must describe the same integer. The pair `(0,1)` fails: an integer with remainder 1 modulo 4 is odd. The modulo-4 report determines parity through `t(b)=b modulo 2`. Set s to the identity on A and construct the compatible pairs:

`Q={(0,0),(1,1),(0,2),(1,3)}`.

Every pair in Q comes from an integer. Adding two modulo-4 values and reducing the sum removes a multiple of four, preserving parity. So adding the parity reports modulo 2 still gives the parity of the second component. The sum stays in Q. A report determines the original integer only modulo 4.

**Additional structure -- groups.** With the stated modular additions, A and B are groups. The identity on A and the parity map t preserve addition, so Q with componentwise addition is also their pullback in groups.

The projection `(a,b) -> b` has inverse `b -> (t(b),b)`. If the next calculation is easier with one modulo-4 value, MATH.7 transports it through these maps. If the next question is which integers may be identified while retaining both reports, MATH.2 instead constructs their quotient modulo 4.

Returning to functions on the underlying sets, a proposed update exposes another choice. Incrementing the modulo-4 component alone sends `(0,0)` to `(0,1)`, outside Q. Add `(1,1)` instead. Closure under addition preserves agreement for every pair in Q. The intended change to the underlying integer determines which component updates belong together.

**Additional structure -- groups.** The joint increment is not a homomorphism: it takes the identity `(0,0)` to `(1,1)`. It is suitable for updating the represented integer, but fails a requirement to preserve the group operation.

#### MATH.16:5.2 - Process both results or either result

One calculation returns a count and another a text label. A product of the field types lets the report store both and lets a reader retrieve either. Which combinations can a source actually produce? Suppose the label is “release” for a zero count of unresolved items and “hold” for a positive count. A report with a positive count and “release” fits the field types but violates the reporting rule. Under this rule the count alone determines both fields. If the second field records a supervisor's separate decision, recover the decisions available to that supervisor before deciding which pairs are possible.

A different interface accepts either an integer count or a text label. It must display a count numerically and leave a text label as supplied. A tagged union, the coproduct of these sets, allows both handlers to determine one display function. An input tagged as a count follows the numeric handler; a text-tagged input follows the text handler.

The operations on the report select the construction. Project the two fields for retrieval, use their joint source to decide attainability, or dispatch on the tag to process either kind of input. For an execution claim, identify the evidence sufficient for the question. A receipt tied to the run can establish which fields it returned. To verify that a particular input produced that report, establish the connection to the input as well. If the calculations share state, their order can change what they return.

#### MATH.16:5.3 - Two views of one quantity

Let A and B be the sets of possible states of two component models. Each state supplies a value of the shared quantity through a map `u:A -> C` or `v:B -> C`. For two terminals joined by an ideal wire, these maps return terminal potentials measured from the same reference. Which pairs of component states meet the voltage condition?

The product `A × B` contains every pair. The pullback consists of the pairs `(a,b)` for which `u(a)=v(b)`. The projections return the complete states a and b, leaving their other quantities available to the next calculation.

If the connection imposes a 2 V drop from the first terminal to the second, model potentials of 5 V and 3 V now meet the condition. To use meter readings, account for reference levels and measurement error before inferring a drop. Use the maps `a ↦ u(a)−2 V` and `b ↦ v(b)` to select the new pairs. A drop that varies with current calls for its own voltage–current relation.

#### MATH.16:5.4 - Construct an object that can itself be applied

Take integers for X, A and B. For `eX(n,a)=n+a`, preparing at `n=3` gives `h(3)`, the function that adds 3. The recipient can use it at any input. Applying the evaluation rule of §4.3 gives `ev(h(3),6)=9`. A table could supply the same answers on a restricted domain. A finite table by itself leaves its values at other integers open.

### MATH.16:6 - Bias-Annotation

Recognizing a familiar construction can make its requirements seem inevitable. In :5.2 the same informal request to combine results leads to a product or a coproduct depending on the needed operation. Write that operation before naming the construction.

The set examples make existence easy to see. Other choices of objects and allowed maps can change existence or require additional structure. Carry that choice into the argument rather than relying on the appearance of paired entries.

### MATH.16:7 - Conformance Checklist

- The working question identifies what must be formed, recovered or compared.
- Each map has a domain, codomain and meaning; its direction matches the required operation.
- The permitted maps and their preservation conditions are stated.
- Fixed objects are separated from the allowed varying instances of use.
- When specifying a universal property, identify the supplied data, the comparison map for each allowed instance, its equations and the role of uniqueness.
- When an object is claimed, supply it by construction or an applicable existence result and establish the mapping property claimed for it. For a question about whether it exists, a proof of obstruction in the specified setting can complete the answer. A commission to distinguish two requirements can be met by the operation that separates them.
- A changed requirement is reflected in the construction or its admissible maps.
- Any computational or subject use obtains the additional operations and premises it needs.

### MATH.16:8 - Common Anti-Patterns and How to Avoid Them

**Recovery mistaken for full determination.** Take `A=B={0}`. Recovering both components from `A x B x {0,1}` works, but forming an element also requires choosing 0 or 1. If only A and B should determine the result, require the unique combining map. If the extra choice is useful, name it as part of the input.

**Compatible components processed incompatibly.** A map on each component need not preserve their agreement. Test the equation in :4.4; the one-component increment in :5.1 supplies a failing case and its repair.

**A familiar encoding chosen before its use.** A pair and a tagged alternative support different functions. Recover the intended formation and processing operations before selecting either.

### MATH.16:9 - Consequences

The result can be specified and compared through its permitted uses. Construction, extraction and equality arguments become connected, and a changed requirement identifies which mathematical work must be revisited.

The universal property leaves room for different implementations. Their mathematical correspondence can be established through the property, while their computational costs remain a separate reason for choosing one implementation.

### MATH.16:10 - Architectural Rationale

Organizing the choice around maps makes the required operations explicit before committing to an encoding. Including uniqueness expresses when the supplied data determine the whole result. It also gives reusable arguments for comparing maps and comparing realizations.

A direct representation remains economical for a single familiar calculation. The universal-property method earns its additional abstraction when several constructions are plausible, a representation must be changed, or later maps and arguments need to be derived. The product, pullback and coproduct cases expose different requirements. The prepared-function case shows how to formulate another requirement by varying its settings and behavior while keeping the input and output sets fixed.

Detailed quotient, generator-extension and structure-transport methods remain separately usable. They supply constructions and proofs after this method has identified the needed property.

### MATH.16:11 - SoTA-Echoing

For choosing an object through the maps it must support, the adopted line is universal construction in category theory. Riehl's [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf), §§2.3, 3.1 and 3.2, gives the general account and concrete set constructions. The present method uses that line to move from a working requirement to a construction, then to its derived maps and equality arguments.

Fong and Spivak's [Seven Sketches in Compositionality](https://arxiv.org/abs/1803.05316), especially the chapter on databases and categories, develops the use of these constructions across applications. Its contribution here is the attention to what transformations and queries the constructed object supports. Example 3.72 supplies the function-as-object construction through currying used in :5.4.

At comparable effort, a direct pair or tagged union is often enough when the operation is already settled. Use the universal account when the ambiguity or later reasoning makes it useful.

The elementary examples use ordinary equality and functions. If the work changes the permitted maps or the meaning of equality, reformulate the comparison and its equations in that setting. A requirement to compute the result can also reopen the choice of construction.

### MATH.16:12 - Relations

- **MATH.1** constructs composable paths when the required object retains generating steps and their order.
- **MATH.2** constructs quotients while preserving the selected operations and answers.
- **MATH.5** extends generator assignments to operation-preserving maps and proves their uniqueness.
- **MATH.7** transports structure through a bijection when a different representation is useful.
- **B.5.FM and B.5.TU** connect the working question, construction and use at the common reasoning level.
- **C.29 and C.29.2** supply subject correspondence and computational formulation.

### MATH.16:End
