## MATH.Reference:3 - Solution - Connect constructions through what they supply

### MATH.Reference:3.1 - Form objects, operations and representations

[MATH.16](12-math-16---choose-a-mathematical-construction-from-its-requir.md) starts one step earlier, when several constructions seem plausible. Describe the maps the new object must support, then compare arbitrary allowed ways of supplying or processing its data. The resulting universal property distinguishes, for example, carrying both components from accepting either input, and arbitrary pairs from compatible pairs. It can also specify an object that represents a prepared function. A known construction can then supply the object and its maps.

[MATH.1](14-math-1---build-a-mathematical-structure-of-composable-paths.md) starts with permitted elementary connections and constructs finite paths, identities and composition. Retaining a path can preserve the order and history that its final effect forgets. [MATH.5](16-math-5---extend-a-generator-assignment-while-preserving-oper.md) starts with assigned values for generators and obtains values for their composites while preserving the operations.

When several descriptions should count as the same input, [MATH.2](15-math-2---treat-objects-as-the-same-while-preserving-operatio.md) tests whether the required operation is independent of the representative. For a partially available operation, its availability can matter as much as its output. Follow the further equalities forced by the operations. If they conflict with a required answer or with availability, trace the conflict back to the identifications that forced it. Separate the inputs and retest where you have that freedom. Otherwise show where the requested identification conflicts with an operation or answer that must be preserved. Establish which choice, if any, may be revised and by whom.

[MATH.7](17-math-7---transport-a-mathematical-structure-through-a-biject.md) addresses a reversible change of representation. It constructs the operations in the new representation and carries results back. Renaming the elements while keeping an unsuitable operation can change the problem; the transported operation supplies the repair.

[MATH.17](13-math-17---construct-mathematical-spaces-of-operations-and-op.md) makes the rules themselves available for construction and change. Select allowable operations, determine whether their composition stays allowable, then construct an operation that transforms them. Its required law follows the intended use: repeating a composite and repeating its stages separately can yield different answers.

[MATH.18](18-math-18---compare-mathematical-accounts-through-interpretati.md) compares descriptions with different primitives, allowed maps or equality. Construct the needed interpretations, establish what transfers, and inspect the return. A partial interpretation can be enough for one consequence; equivalence requires the corresponding comparisons in both directions.

These methods can be used separately. They also connect: form expressions from generators, interpret their operations, identify descriptions that preserve the desired answer, then choose a convenient representation for calculation. When the rule or the whole account changes, use MATH.17 or MATH.18 to construct and examine that change.

For a combined calculation, first identify what makes several inputs one admissible input in the original problem. Compare combining their summaries with summarizing the whole. For an exact value, the two routes must yield that value on the admitted inputs. For a threshold decision, a common bound may settle the question even when the values differ. For an operation to be used again, include the permitted continuations in the comparison. One argument from the composition law can cover every such grouping.

### MATH.Reference:3.2 - Obtain an argument and the object it supports

[MATH.19](19-math-19---construct-a-proof-through-intermediate-claims.md) constructs an argument when the premises and conclusion are known but the connecting steps are missing. Work backward to a sufficient claim and forward to available consequences, then prove a lemma joining them. An unsuccessful induction can require an extra parameter or a stronger intermediate statement. B.5.RA instead helps recover an argument already supplied in another description.


[MATH.4](20-math-4---construct-a-witness-by-induction.md) obtains a witness by following the construction of a finite input. A step may require a stronger intermediate result or another parameter. [MATH.12](21-math-12---extract-a-construction-from-a-proof.md) recovers functions, pairs, projections and branch information from proof steps, including non-inductive steps. It distinguishes the operations that produce data from a proof that some suitable data exists.

[MATH.6](22-math-6---refute-a-mathematical-claim-with-a-countermodel.md) constructs a case in which the assumptions hold and the proposed conclusion fails. Such a case can reveal a missing premise, a misplaced quantifier or an overly narrow search. [MATH.11](24-math-11---construct-an-invariant-from-transformation-rules.md) instead solves for a function preserved by the allowed transformations. Its value can exclude a target or determine an accumulated quantity. Equal values leave any required reachability construction to be supplied.

[MATH.20](23-math-20---bound-a-mathematical-unknown-by-comparable-constru.md) obtains a useful comparison before the whole unknown is available. A feasible path bounds a shortest length from above; inequalities covering all paths can bound it from below. The method constructs the comparison, propagates its direction through the needed operations and tightens the part that leaves a consequential gap. It can return enough for the next decision without completing an optimization.

An argument and an obtaining procedure can support each other. Given a finite list, a terminating test and a proof that some listed element passes, testing the entries obtains a witness. If the searched range becomes infinite, the finite-search argument must be reconsidered. The available result may remain a logical conclusion or a procedure for each finite portion.

### MATH.Reference:3.3 - Change a construction and develop its theory

[MATH.13](25-math-13---derive-a-consequence-from-a-symmetry.md) establishes how a transformation of the data relates to transformations of admissible candidates and answers. That relation can transfer a solution, constrain a unique answer or expose an impossible choice requirement. [MATH.8](26-math-8---generate-a-solution-family-by-symmetry.md) constructs the resulting orbit, removes repetitions and separates one orbit from all solutions. [MATH.9](27-math-9---determine-whether-and-how-a-choice-rule-can-respect.md) constructs a choice across an input orbit by finding an allowed answer fixed by the representative's own symmetries whose transforms are allowed at the corresponding inputs. If the full permitted-answer relation is already known to respect the symmetry, the last condition follows from that fact.

When candidates satisfy constraints, [MATH.10](28-math-10---improve-a-mathematical-candidate-or-derive-a-neces.md) constructs changes that stay within them and calculates what those changes do to a criterion. The result may be an improving candidate or a necessary condition. A minimum requires the corresponding additional argument. In a physical-action calculation the requested condition can be stationarity.

Symmetry and variation can simplify the same problem while answering different questions. One establishes a relation among transformed problems and solutions; the other investigates admissible changes and their effect on a criterion. Preserve the conclusion supplied by each.

[MATH.21](29-math-21---construct-an-object-through-convergent-approximati.md) constructs an object through converging or compatible approximations. The intended use selects what convergence must preserve: a finite prefix, function values, an integral or another observation. MATH.20 can provide the necessary error bound; MATH.19 can supply a missing limit or interchange argument. A limit's existence and an effective way to obtain the requested finite information require their respective constructions.

[MATH.22](30-math-22---change-axioms-and-trace-their-consequences.md) changes the permitted objects or reasoning by changing assumptions. Follow the affected proof steps and constructions, retaining a conclusion when its justification survives or can be repaired. MATH.18 supplies interpretations between accounts; MATH.6 can separate a claimed consequence from what the new assumptions allow.

[MATH.23](31-math-23---develop-a-conjecture-by-changing-a-construction.md) turns a variation, obstruction or unexplained regularity into a next mathematical claim and a proving or refuting operation. When each occurrence in a concatenated list counts once, its groups may have different sizes. Their sums and counts recover the pooled mean. For distinct subjects across overlapping groups, take the size of the union of their membership sets. With finite lists, start at zero. For each list add the number of distinct subjects on it and subtract the number it shares with the union already counted. Match records by the rule that identifies the same subject. If you have only summaries, hold them fixed and vary the memberships they allow (MATH.23 §4.4). Can the size of the union change? If the summaries give the number of distinct subjects on each list, it suffices to recover the total overlap correction to their sum. Which summaries suffice depends on how the inputs combine. Proof construction, countermodels and changed axioms then provide different continuations.

### MATH.Reference:3.4 - Return a construction to further work

Name what one construction returns and what the next one uses. A set of solutions, one chosen solution, a proof of existence and an executable selection support different continuations. Enter at a contribution already available and stop when the requested mathematical result has been supplied.

For a question about another subject, use FPF C.29. Trace a mathematical step back to the actions or events it represents. Check in the practice how they combine and how the result becomes observable. Try changing the conditions of that combination while keeping the notation. Carry the mathematical conclusion back only as far as the correspondence holds. C.29.2 develops a missing computational formulation; C.29.3 connects a computation with the arrangement that prepares its inputs, performs it and exposes an interpretable result. B.5.MPC coordinates mathematical, physical and computational reasoning when their contributions must be developed together.

### MATH.Reference:3.5 - Use this contribution within the wider repertoire

The [Foundational Thinking Suite Reference](../suite-reference/_index.md) explains where this mathematical contribution connects with model formulation, physical premises, computation, notation and Method Engineering. A result such as a function object or an interpreted path becomes useful through what the next operation can do with it. Its mathematical laws alone leave the subject interpretation and execution conditions to their respective methods.

The twenty bodies connect formation and interpretation with proof, comparison and continued theory development. MATH.17 makes operations available for change, MATH.18 compares interpretations, MATH.19 builds a missing proof, and MATH.20/.21 connect justified bounds with approximation. MATH.22/.23 develop changed theories and useful conjectures. Start with the contribution needed next and read the methods that supply its missing inputs.

For example, changing the order of a read and an update can preserve the final stored value but change the reading used by a later decision. MATH.1/.5 supply sequences and their interpretation, and MATH.2 tests the proposed identification. Method Engineering uses that distinction when deciding how work may be rearranged. The mathematical construction and its use in the working method remain separately inspectable.


### MATH.Reference:3.6 - Constituent actions in ongoing work

A symbolic rewrite can be part of proving a lemma while that lemma's proof is part of proving a larger claim. The required domain constrains the rewrite at that same moment: cancelling a factor is permissible only under the relevant algebraic conditions, and excluding zero would change a claim that is meant to include it. Knowing the symbols and the theorem goal can leave the intermediate reasoning unavailable. Recover or obtain that reasoning rather than treat the smaller calculation as proof of the whole.

FPF B.1.5.EW helps recover these constituent–whole connections; B.1.5.RS examines a proposed replacement. In the completed proof, identify the premises that license the disputed inference. A cited theorem may supply one of them. If you are asked to derive that theorem under weaker assumptions, its proof becomes part of your task. If the question is how a particular calculation was performed, establish which steps or outside results were actually used. The order of paragraphs in the proof leaves that history open.
