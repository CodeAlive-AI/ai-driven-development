## MMP.10 - Construct and Revise a Mathematical Constraint Formulation

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative within the stated use

### MMP.10:1 - Problem frame

Use this pattern to express mathematically which objects or situations are possible or which would serve the purpose. Start from the restrictions you know or trace how the result would be used to find the limits that matter (§4.1). You may be looking for an arrangement, a quantity, a shape or a rule of action. Representations such as a number for an amount, an ordered list, a set of members and an unknown function support different operations and possible answers.

Start with what the recipient needs to choose, establish or explain. Work out what would count as one candidate for that use. It might be an object, an arrangement of several objects, or a rule for choosing after information arrives. A sample candidate can help identify the variables. Even before you find a feasible instance, follow an operation the candidate must support. Repeated application to its own output, for example, suggests a rule whose outputs can serve as its inputs (§5.1). Separate the conditions for a representation to denote a candidate from the restrictions on the candidate itself.

The result consists of variables with their domains, joint conditions, the requested operation on their solutions and a way to interpret the answer. It can be enough to find one feasible case; another question may require all possible values, a preferred case or a count. The chosen representation must support the requested result.

Start with the original question and what you know of the objects it concerns. You will need elementary logic and the mathematics used to express the relations you find. A mathematical collaborator can construct the expressions while you resolve their intended meaning. When a suitable formulation already exists, use it. When the missing contribution is a physical relation, an observation law or a rule of change, obtain that relation through the relevant method before translating it. B.5.FM supplies the broader first-model construction; MMP.7 and MMP.9 develop observation and reduced-evolution constructions.

### MMP.10:2 - Problem

A convenient variable can leave out the possibility that matters. A single interval cannot represent an activity that may pause. A membership bit cannot record repeated membership. Coefficients of a straight line cannot describe every continuous curve. These restrictions may be useful, but they change which cases the formulation can answer for.

Representation can also add possibilities. A table intended to describe a function can allow two values for one argument unless its conditions exclude that case. Extra fields can create several records of the same object. A calculation over those records can then answer a different counting or probability question.

The difficulty is to construct the mathematical expression of the intended possibilities, including their joint restrictions and the requested result. Solving the resulting equations addresses the problem only after that construction has been made.

### MMP.10:3 - Forces

| Force | Consequence for the construction |
| --- | --- |
| Faithful possibilities and useful operations | A familiar representation may make calculation easy while excluding an intended case or hiding a useful relation. |
| Structured objects and scalar tools | A function, set or sequence may need several scalar variables and additional conditions to represent its structure. |
| Shared restrictions and local descriptions | Separate bounds on individual variables can lose a condition on their combination. |
| Simple answer and rich solution set | A single witness needs less from the representation than counting, sampling or claiming that no witness exists. |
| Reuse after a change | A constraint derived from a premise that no longer holds can exclude cases the revised problem admits. |

### MMP.10:4 - Solution

**Describe what can vary → choose a representation → determine which assignments make sense → express the restrictions on the objects and the question to answer → obtain and interpret the result → revisit the steps that a change affects.**

#### MMP.10:4.1 - Recover what varies and what the question asks

Use any restrictions the problem gives you. For an application, find where the recipient would use the result. Vary what could arrive or when, even before you know how to provide it. If that operation could fail, use the relations of the field to derive limits on what it can use. Check which outcomes the participants value and which rules or agreements apply. Keep proposed limits open to revision on those grounds. Try changing one assignment, moving a step or repeating an entry. Trace which other choices must move with it and whether the result changes. Use that comparison to decide what to represent together before choosing scalar variables. If membership matters, a set can suffice. Multiplicity can require a multiset, and order can require a sequence. For several recipients or periods, identify whether the question concerns each local allocation, one jointly feasible arrangement or a rule for later decisions. Establish which uses can coincide, what each would consume and which restrictions or observations the participants share. The resulting joint object can have properties that no separate allocation records.

Separate supplied quantities from unknowns. Among unknowns, distinguish what is to be inferred, what can be chosen and what can vary independently of that choice. If a choice uses an observation, specify when the observation becomes available; use MMP.8 to model which choices can depend on it and to check what a rule using that information can achieve. An unknown value does not become a freely selectable design variable merely by appearing in the same equation.

State the requested result. A mathematical existence question asks whether an admissible object exists. A theorem can settle it. Supplying a witness, computing it in time and identifying which object actually occurred require the corresponding construction or evidence. Inference asks what a quantity can be across admissible objects. Selection can require one permissible choice or a preference among them. Counting and sampling depend on how individual objects are distinguished.

#### MMP.10:4.2 - Construct variables that represent the object

Choose an expression suited to the result. When a candidate must be delivered, show how to recover one with the required properties. To decide a threshold, a summary or enclosure can suffice if its relation to the subject carries the decision. Give each variable a domain and any unit or reference point needed by its operations. Require a meaning for arithmetic on labels and distinguish counts from divisible amounts before restricting a domain (§5.3). State a finite bound when the task supplies one. Adding a bound solely to finish a search restricts the question to that bound.

For a structured object, compare representations by the operations they support. On a finite domain one variable per input gives direct access to a function’s value. Indicators for pairs expose relations among entries. For a partial function represent the absence of an output. If different expressions favor different representations of the same object, try using both (§4.3).

Keep shared quantities shared. Use one variable or enforce equality between the separate occurrences. Independent variation can introduce spurious possibilities. Equating quantities that can differ can remove real ones.

For a function or shape over an infinite domain, identify the family selected by a finite parameterization. Does it cover all intended candidates, preserve the particular answer, or deliberately restrict the search? A restricted family may supply a witness. Failure inside it leaves the larger problem open unless every solution would give one inside that family (§5.3).

#### MMP.10:4.3 - Derive the rules for assignments and express the constraints on the objects

State what a well-formed assignment represents. It may specify one complete candidate or retain properties shared by several. For a finite function with Boolean graph entries `r_ij`, totality and single-valuedness together require exactly one selected entry per row. For a partial function allow zero or one, with zero meaning no output. Injectivity adds at most one per column.

**Can we use both representations together?** Derive a condition that makes them refer to the same object. With output variables and indicators, require `r_ij=1` exactly when the output at i is defined and equals j. To retain the full set of objects, check both directions. Every intended object must still have a joint representation. Every joint representation must give consistent answers for that object under all operations needed. If you deliberately keep only part of the set, establish what the restricted formulation can answer (§§4.2, 4.4). Include the cost of keeping them consistent (§5.1).

Express the original constraints on that same assignment. Use conjunction for simultaneous conditions, disjunction for allowed alternatives and implication when one choice imposes a condition. An implication alone supplies no timing. Use time quantities or a sequence when order matters. Replacing a joint relation by bounds on its separate variables requires showing that the lost dependence cannot change the answer (§5.3).

For repeated use of a deterministic rule on a finite set with no other state, compose the unknown function with itself. If $p^k$ must be the identity for a positive integer $k$, then $p^{k-1}$ is an inverse. A cycle returns after $k$ steps exactly when its length divides $k$. Thus the elements must form cycles of those lengths. Conversely any such permutation works for that condition. Exclude one-element cycles if every step must change the element (§5.1).

When a bijection between representations is established, MATH.7 supplies transport of operations, relations and compound expressions. Several records may represent one object. Conversely, one record can express a property shared by several admissible objects. C.29.1 supplies the correspondence. Where the record, the conventions for reading it and the facts already established determine an object, apply the original restriction to the decoded object. Otherwise derive what holds over the compatible objects. To give the exact value of a property of the underlying object, establish that at least one object is possible and all give that value. To guarantee a choice on the strength of the record, first establish that some object fits. Look for an available action that secures the intended result for every compatible object and respects any binding terms. A probability of success or an expected gain needs the corresponding probability model and decision criterion (MMP.8:4.3–4.4). Where the requested result still depends on a hidden distinction, establish what further variable or timely observation could distinguish the relevant possibilities. If a condition is rewritten to fit the receiving notation, derive that expression from the original relation and the structural conditions. This is where a missing index, an undefined value or a lost alternative can change the formulation.

When counting or sampling objects through a finite collection of records, identify which records decode to each object. Their weights must sum to the weight required for that object, since any one of them returns it. With $m>0$ records for an object of weight $w$, giving each $w/m$ suffices. Use unit object weights for counting. Recheck coverage before weighting. No reweighting supplies a missing object.

Add a derived constraint when its consequence helps the solver. Try to satisfy the original conditions while violating the proposed addition. A solution shows that the added constraint rules out an assignment. Impossibility establishes that every old assignment satisfies it. If the aim is to keep every object and you can change its representation, take an arbitrary old object and find at least one record of it that meets the new conditions. To show a loss of objects, find one for which no such record remains. Check the weights again when they matter. Keep the premises of the proof so that a revision can reopen it (§4.5). Compare the work each formulation requires. Fewer variables or more constraints need not mean a faster solution.

#### MMP.10:4.4 - Make the answer correspond to the question

Choose the direction of the correspondence from the conclusion the recipient needs. To carry a bound or impossibility result from an enclosing model, cover every relevant subject case and justify how the property transfers. To characterize the possibilities exactly, establish inclusion and attainability. A single case can refute a direction (§5.3).

Match that reach to the requested result:

- To use a witness, recover the object and show that it meets the restrictions of the original problem.
- To infer impossibility from an inconsistent formulation, show that the existence of a solution to the original problem would imply a satisfying assignment. Start with an arbitrary solution. Represent it directly or show how it would yield a solution within the represented family (§4.2).
- To infer all possible values, translate the quantity as well as the admissible cases; C.16.IR supplies the projection question.
- To optimize, translate the objective and preference as well as feasibility. Distinguish a bound from a value attained by an object.
- To count or sample objects, account for multiple representations of the same object. One representation per object is one solution; weighting or grouping representations can be another.

For an auxiliary variable minimized subject to lower bounds, fix the other choices at an optimum. Can you lower the variable to the greatest of those bounds? If the maximum exists and the domain and remaining constraints permit that reduction, any larger value would contradict optimality. A merely feasible value can exceed it. Recover the requested quantity directly whenever equality is in doubt (§5.3).

Choose an obtaining method for the constructed question. Manual substitution may suffice; another problem needs a numerical method, symbolic derivation or search. C.29.2 separates the required mathematical result from the procedure and its execution. Use the conclusion the method supports: finding no case within a time budget differs from establishing inconsistency. Preserve any restriction or approximation when returning the result to the original question through C.29.1.

#### MMP.10:4.5 - Revise the formulation when the work or the question changes

Even if nobody has asked for a change, compare the previous model with the work as it now stands. If a solution is available, try using it. Locate any change in the participants, domain, relations or result sought. Check separately which restrictions in the statement of the problem still apply. Would changing a supplied amount suffice? If work can now be interrupted, can the present variables express its separate intervals of activity? Changing a function from total to partial relaxes the row condition and may require a way to record missing outputs. Dropping injectivity removes one reason for the column restriction. Changing existence to counting can make duplicate records material (§5.2).

Revisit each constraint derived from a changed premise. Keep a restriction that still follows on other grounds. Reconstruct the affected expressions and answer interpretation, retaining the unaffected ones. If a solving tool cannot support the needed object, construct a suitable representation or choose another obtaining method; keep any deliberate restriction visible in the returned conclusion.

Stop with a usable formulation and interpretation, an adequate answer, or a named missing relation or operation. Choose further derivation, observation or computation according to what it can change in the work and its cost; C.11.DUA supplies that decision. When the formulated object is itself a working method, use MMP.22 when the mathematical transformation still needs to be reconstructed as a working rule, then return the candidate to C.32.MWA.PP for practical comparison and A.3.1.MV where it changes a reusable Method. The mathematical model supplies a reason for the change; the working method still has to be performed under its stated conditions.

### MMP.10:5 - Archetypal Grounding

#### MMP.10:5.1 - Construct an unknown rule from requirements on its repetitions

A device has three labeled modes A, B and C. The required rule changes the mode on every use and returns to the starting mode after three uses. The question is to construct a deterministic rule, with no additional internal state. The rule itself is the unknown object.

Let `S={A,B,C}`. Choose one output variable `p_i in S` for each input i. The requirements become `p_i != i` and `p_(p_(p_i)) = i` for every i. Function composition gives the meaning of the repeated application. MATH.1 constructs composable paths; MATH.5 extends an interpretation of their elementary steps to the compounds.

To express the rule by selected pairs instead, choose `r_ij in {0,1}`. Add `sum_j r_ij=1` for each row, `r_ii=0`, and, for all i,j,k, `(r_ij=1 AND r_jk=1) implies r_ki=1`. The row condition makes a function. The implication expresses the return after three uses: the first two selected transitions determine a required third.

Recover p by taking the unique selected column in each row. Conversely, p creates the table by selecting exactly its output pair in each row. These constructions are inverse. The triple-application requirement is therefore the same in both formulations, with MATH.7 carrying that relation. A rule A→B→C→A and its reverse both satisfy it. To use both representations in one calculation, impose `r_ij=1` exactly when `p_i=j`. Without that link the two parts could select opposite cycles (§4.3).

There are precisely two such rules. From `p^3=id`, p is invertible with inverse `p^2`. Its cycles have lengths dividing three. Since a one-element cycle is forbidden, the three modes form one three-element cycle, with two possible orientations. The cycle argument rules out any further solutions.

Change to four modes, retaining the three-use return and no unchanged mode. Four elements cannot form cycles all of length three. Require a return after two uses instead. Now `p_(p_i)=i` and `p_i!=i`. The indicator table must be symmetric, `r_ij=r_ji`. The first mode can pair with any of three others, leaving one pair. Keeping the old three-use implication would exclude all three solutions. The column bound still follows, now from the new inverse (§4.5).

The result is a rule that can be implemented and its stated scope: deterministic changes of the visible mode without hidden state. A proposal with additional state describes a different device and needs a new account of its operation.

#### MMP.10:5.2 - Preserve existence while repairing a count

An optional assignment gives each of two named requests either no selected option or one of options 0 and 1. Different requests may select the same option. This is a partial function from the two requests to `{0,1}`. Each request has three possibilities, so there are nine assignments.

Suppose the storage format gives each request two bits: d says whether an option is defined, and q gives its value when defined. When `d=0`, q is ignored. All sixteen four-bit records denote valid partial assignments. Every assignment has a record. To ask whether a suitable assignment exists, test the decoded choices against the stated restrictions. Ignore q wherever d is zero.

It does not preserve the count. The empty assignment has four records, each of the four assignments defined on exactly one request has two records, and each of the four total assignments has one record. Thus `4 + 4*2 + 4 = 16`. Uniform selection among records gives probability `4/16` to the empty assignment and `1/16` to each total assignment, rather than the `1/9` obtained by uniform selection among assignments.

For a count or uniform assignment sample, one repair is the structural condition `d=0 implies q=0` for each request. There are now three admissible bit pairs per request and nine records, one per assignment. Another is a single variable with domain `{absent,0,1}` per request. If the sixteen-record storage representation must remain, group or weight its records using the multiplicities instead. To sample the nine assignments uniformly, give each record of an assignment with m records probability `1/(9*m)`. The probabilities of all m records then sum to `1/9` for that assignment. Thus each record of the empty assignment receives `1/36`, each record of a one-request assignment `1/18`, and each total-assignment record `1/9`. C.29.1 supplies the required correspondence. Use CMP.9 §§4.1–4.2 to draw from the chosen law. Use MMP.7 if you need to derive the law of the records an observation process produces.

#### MMP.10:5.3 - Keep quantities and domain restrictions together

A preparation requires one litre containing 35 percent solute by volume, using solutions A and B at 20 and 80 percent. Assume solute is conserved and component volumes add in this preparation. Those subject assumptions supply the relations. Let x and y be the respective volumes in litres; choose nonnegative real domains because the amounts can initially be divided freely.

The joint conditions are `x+y=1` and `0.2*x+0.8*y=0.35`. Substitution gives `x=0.75`, `y=0.25`. The mixture gives the specified total volume and amount of solute. Separate bounds `0<=x<=1` and `0<=y<=1` would admit volumes that do not add to one litre.

Now only whole half-litre doses may be used. Change the representation to `x=m/2`, `y=n/2`, with nonnegative integers m and n. The volume equation becomes `m+n=2`. Its possibilities `(m,n)=(2,0),(1,1),(0,2)` give solute amounts 0.2, 0.5 and 0.8 litre. None supplies 0.35 litre. No rounding to whole doses gives both one litre of mixture and 0.35 litre of solute.

For a different target of 50 percent, one dose of each solution works. The volume and conservation rules and the unit stay the same. The target and the set of feasible assignments change. If mixing changes volume or solute, obtain the replacement subject relation before revising its mathematical expression.

**When can a bound answer the question?** If demand never exceeds `U` and `U` is at most the capacity for the same resource and interval, demand stays within that capacity. A larger upper bound alone leaves this open. To refute the claim, exhibit an admissible overload. To decide whether the work can finish in time, locate when inputs become available and when the next operation must receive the results. Compare the work forced into the intervening time with the capacity available then. Eight bench-minutes fit within a total of ten, yet can exceed the seven available between preparation and assembly (MMP.21 §5.2). An unavoidable overload in that interval rules out finishing on time with that capacity. For fixed data, establish feasibility by giving a schedule or showing why one exists. For a guarantee when information arrives along the way, show how one policy can meet the deadline in every allowed case. At each choice it can use only what the person or system choosing can tell by then (MMP.21 §4.1). A maximum of machine numbers tells us nothing about the latest finish if the numbers merely name machines. When minimizing the latest finish, a real variable T used as the objective and constrained only by `T >= f_i` for a finite nonempty list of finish times takes their maximum at an optimum (§4.4). If the latest finish is half an hour and T must be a whole number of hours, its smallest possible value is one. Read the finish from the times themselves.

**What if the representation excludes every solution?** Consider continuous nonnegative functions on `[0,1]` with zero endpoints and integral one. An affine function passing through both endpoints must vanish everywhere. Give each required zero its own factor. On this interval both `t` and `1-t` are nonnegative, and their product has integral `1/2−1/3=1/6`. Multiply by six to obtain `f(t)=6*t*(1-t)` with integral one. This one witness defeats an impossibility claim based on the affine family (§4.2).

### MMP.10:6 - Bias-Annotation

Tool familiarity can make scalar variables appear inevitable and conceal a different object or useful operation. Before choosing variables, describe what would count as one candidate and how you would check it. If you have yet to find one, start from an operation it must support (§4.1). Compare representations when that comparison can change the answer or obtaining effort.

Compactness can hide duplicate records or omitted possibilities. Judge the representation by the requested result and the work needed to obtain it.

### MMP.10:7 - Conformance Checklist

- From the original question or the operation the result must support, describe what would count as one candidate before choosing variables. Separate what is supplied, what is to be inferred, what can be chosen and what can vary independently of that choice (§4.1).
- Do domains, units, shared quantities and definedness express the intended possibilities?
- Which assignments are meaningful? What objects do they represent? How do the facts, rules or assumptions in the original problem restrict those objects?
- Do conditions that must hold together refer to the same assignment? Are alternatives and conditional restrictions preserved?
- Does the correspondence support the direction of inference used here, including recovery of a subject witness, coverage for a bound or impossibility claim, or both directions for an exact feasible set?
- Does the requested value, preference, count or probability survive the representation, including auxiliary values and duplicate records?
- What does the method used to obtain the answer establish? If a premise or the result sought changes, which parts of the formulation and its interpretation need revisiting?

### MMP.10:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Why it changes the result | Repair |
| --- | --- | --- |
| Use separate bounds in place of a joint relation. | The same assignment can violate the lost total or coupling. | Retain the relation with its shared variables. |
| Number labels and use their arithmetic as a subject law. | Addition or order on the labels may describe no operation on the labeled objects. | Supply the intended operation or use names as names. |
| Read an empty restricted search as absence in the original problem. | Intended cases may lie outside the chosen bound or family. | Return the restricted conclusion or extend the representation. |
| Count records as objects after adding auxiliary fields. | Multiple records can describe one object and alter the count or sampling law. | Canonicalize, group or weight by the needed correspondence. |
| Keep a constraint solely because it followed from a rule that has changed. | It can remove the newly allowed cases, as in the changed rule in :5.1. | Re-derive the affected constraints. |

### MMP.10:9 - Consequences

The mathematical problem becomes available for reasoning, computation and revision without leaving the interpretation of its variables implicit. A solver result can be returned as the arrangement, quantity or unresolved distinction that the work needs.

Constructing and maintaining a second representation has a cost. Direct formulation is often sufficient when the objects and their restrictions already have a clear expression. A structured intermediate formulation becomes useful when it preserves meaning across several receiving notations, reveals which constraints depend on a changed premise or exposes a calculation that the first representation hid. Any efficiency advantage depends on the resulting obtaining method.

### MMP.10:10 - Architectural Rationale

Mathematical modeling often starts with choosing how possible objects will be expressed. The choice determines which restrictions must be added and which results can be recovered. Distinguish the rules for representing a candidate, the relations that hold in the subject, the restrictions imposed on the choice and the operation on solutions. A new target can leave the representation usable. A new representation can leave the intended possibilities unchanged.

An operation can itself be the unknown object. The finite-rule case therefore treats repeated action as a requirement on a function and uses composition to express it. The same organization applies to other structured objects, while their mathematics supplies the needed constructions and proofs. MATH.7 explains reversible transport after the maps are available; this pattern develops the modeling choice and construction of those expressions, including cases that need a many-to-one correspondence.

The connection to computation runs in both directions. A mathematical formulation supplies the problem a procedure must answer. The operations supported by a procedure can suggest a different expression of that problem. Meaning is retained through the representation conditions and answer interpretation, while performance is judged on the resulting work.

### MMP.10:11 - SoTA-Echoing

The [MiniZinc Handbook](https://docs.minizinc.org/en/stable/efficient.html) compares derived constraints, alternative models and their joint use. **Adapt** [§§2.7.3–5 of edition 2.10.1](https://docs.minizinc.org/en/2.10.1/efficient.html) in §§4.3 and 4.5. A single scalar formulation can be cheaper. Additional variables and constraints can save search, at the expense of maintaining consistency and revisiting each derivation after change.

[Akgün and colleagues, Conjure (2023), §§2–4](https://www.ijcai.org/proceedings/2023/0765.pdf) separate representation selection from expression refinement and generate structural constraints. **Adopt** that separation in §§4.2–3 when structured objects would otherwise disappear into unexplained scalar choices. The finite combinatorial scope and model-selection heuristic belong to Conjure.

**Adapt** the [Essence distinction between partial and total functions](https://conjure.readthedocs.io/en/latest/essence.html) and its separate cardinality and relation attributes. Check the default. Treating an optional assignment as total would lose the empty assignment in §5.2. The same distinctions apply with ordinary mathematical notation.

**Limit of the comparison.** When a finite family of coefficients restricts the shapes available, obtain a larger family or show why the restriction is harmless for the intended use. Use C.29.1 and §4.4 to decide whether coverage, approximation or one witness suffices (§5.3).

For another practice, find how practitioners would check whether a proposed result will serve. If they have no settled test, follow the next use and vary what it receives to find where it could fail (§4.1). Check the proposed limits against the way the work is done and any binding terms. Choose variables to represent the participants, quantities, choices or relations the checks depend on (§§4.1–4.2). Show how to read the needed distinctions from their values together. Explain what remains open and what any auxiliary variables do. Derive the constraints from the checks. If the same choice admits several records, check whether those extra records would change the answer. Derive any rules needed for the representation separately (§4.3). Explain any approximation. If the correspondence is in doubt, look for a discrepancy, trying both a case that passes the check and one that fails where possible. Establish the direction of transfer the job calls for (§4.4). Reconsider the representation when a change to the test, the answer sought or the way to obtain it affects what you must distinguish or can afford to compute.

### MMP.10:12 - Relations

MMP.21 uses the formulation to compare connected operations, preserved observations and shared capacity. MMP.22 uses a mathematical transformation to construct the changed reusable working rule and its necessary conditions.

- **B.5.FM and B.5.TU:** construct a first account and connect a subject theory to the encountered problem. This pattern translates its candidate objects and conditions into a mathematical formulation.
- **MATH.1 and MATH.5:** construct composable paths and extend an assignment on elementary steps to compounds while preserving operations and equations. MATH.16 chooses a mathematical construction from the maps it must support. MATH.7 transports structure when the required bijections have been constructed.
- **C.29.1 and C.29.2:** supply correspondence, answer recovery and the separation of a mathematical result from its obtaining procedure and execution.
- **C.16.IR:** determines what a compatible set permits one to infer through projection and constancy of the requested quantity.
- **MMP.7 and MMP.8:** construct observation probabilities and information-dependent choices. A formulation's variables retain those probabilistic and temporal meanings.
- **MMP.9:** derives a reduced evolution law when retained quantities depend on eliminated contributions. The resulting law can supply relations used here.
- **C.11.DUA, E.22 and E.23:** choose worthwhile further inquiry and organize evaluation and improvement of a formulation or its obtaining work.
- **MMP.22** constructs a working-rule candidate from a mathematical transformation; **C.32.MWA.PP** compares practical arrangements and **A.3.1.MV** maintains a consequential Method variant. Its performance in the subject remains distinct from the formal properties of its description.

### MMP.10:End
