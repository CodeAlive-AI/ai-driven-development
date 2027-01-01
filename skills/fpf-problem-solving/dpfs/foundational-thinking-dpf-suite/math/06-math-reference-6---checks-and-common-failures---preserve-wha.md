## MATH.Reference:6 - Checks and common failures - Preserve what the next construction needs

For a use spanning several patterns, check the following relations at the joins:

1. The original use determines the objects, allowed combinations and answer at each join. Each next operation receives an input in its domain. A fixed exercise can supply those choices. A request to construct a method calls for the choices that the problem leaves open and the reasons for them.
2. An identification retains the operation or answer that will be applied to the classes.
3. A change of representation carries the relevant operations and quantities, including the rule for returning the answer.
4. A consequence has the scope supplied by its argument: for example, impossibility, a necessary condition, a constructed witness or a minimum.
5. A computation has the data, branch decisions and termination properties claimed for its use.
6. A changed premise is followed through the constructions that depend on it.

Use the corresponding local pattern's argument where it already answers the question. A small direct use needs only its relevant conditions. A larger claim can require more: obtaining a minimum over one orbit does not by itself settle a minimum over every solution, and a physical conservation statement requires the dynamics under which the quantity is conserved.

When you identify inputs, hold the retained information fixed and vary what was discarded. Check whether the answer or the availability or result of a later operation can change (MATH.2). For example, the same start and displacement fix the cart’s final position but can leave a visit to an intermediate point open. In symmetry-dependent choice, MATH.8 and MATH.9 ask how the answer must change with the data; an invariant quantity and a choice that transforms with the input need different constructions.

Another failure arises when mathematical equality is used to reorganize work without examining execution. Splitting and rejoining the calculation of a fixed function (MATH.12) preserves values but can repeat work. If a call changes hidden state, repeated calls can also return different values. Restore the relevant state and use C.29.3 for the execution correspondence before transferring that mathematical transformation.
