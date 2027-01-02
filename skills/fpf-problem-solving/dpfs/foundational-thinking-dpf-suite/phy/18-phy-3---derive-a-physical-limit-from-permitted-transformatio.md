## PHY.3 - Derive a Physical Limit from Permitted Transformations

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative within the stated use

### PHY.3:1 - Problem frame

Use this pattern when you need to determine what a physical process or device could accomplish before choosing its detailed mechanism, or when a familiar physical prohibition appears to rule out a proposed change. A device can perform perfectly once and fail on the next input. It may have an acceptable energy balance yet require an unavailable preparation, consume a resource that was omitted, or perform differently on inputs that one device is supposed to handle.

The first useful result is a necessary condition on the requested performance, a conditional exclusion of a class of proposals, or a changed premise that opens a different construction. You obtain it by describing the complete physical transformation and deriving the consequence of its physical laws. A balance can constrain the entire transformation directly. A comparison with another admissible operation can reveal a restriction that is hidden when the proposed transformation is considered alone. “Permitted” here means allowed under those physical premises.

You need a working description of the requested effect, the resources and surrounding systems it may use, and the physical principles relevant to that effect. A qualitative argument can suffice. A quantitative result also needs the quantities and mathematical operations in its chosen comparison. The two worked cases require different preparation: energy exchanges and elementary ratios in the first, state vectors and inner products in the second. Obtain an unfamiliar physical premise or calculation from a suitable source or collaborator and retain the conditions on which its answer depends.

When an established bound answers the same question under the same physical conditions, apply it directly. A measurement of a particular device, estimation of an unknown parameter and design of a mechanism have their own methods. Return here when their result changes the allowed transformation or the reach of a physical restriction.

### PHY.3:2 - Problem

A physical proposal usually names the desired effect more readily than the whole change needed to produce it. “Return the machine to service,” “copy an input” and “extract more work” can leave different resources, input families and end conditions implicit. Those differences determine which physical restrictions apply.

Detailed calculation of one design can reveal its failure while leaving other designs available. Conversely, a quoted limit can be applied outside its premises and suppress a useful construction. The difficulty is to derive a restriction whose physical description covers the proposals being considered, and then use it to decide what to change or investigate.

### PHY.3:3 - Forces

| Force | Tension |
| --- | --- |
| Reach across mechanisms | A bound can guide many designs, but its description must cover every design to which the conclusion is applied. |
| Complete physical change | Preparation, surroundings and restoration can determine the result; describing every microscopic detail would make the first inquiry unusable. |
| Admissible comparison | A simple reference can expose a strong limit, while a mathematically convenient inverse may require a physical operation that is unavailable. |
| Useful idealization | A larger class of ideal operations can yield a bound on real devices; an omitted physical contribution can invalidate that inference. |
| Continued construction | An obstruction can redirect work immediately, while removing that obstruction leaves further realization questions. |

### PHY.3:4 - Solution

Construct the complete proposed transformation, identify the physical restrictions shared by its candidate mechanisms, and derive their consequence for the complete transformation. Use an admissible comparison when the inference depends on what two transformations have in common or what their combination would do. Keep the requested performance and its physical conditions attached to the result. Revisit the premise that matters when the resources, input family or required performance changes.

#### PHY.3:4.1 - Specify the physical change and what must remain usable

Start with the proposed input and output. Use any specified input range and performance criterion. To derive a limit from use, follow the output to the next operation. Vary what arrives and when, and establish which changes would prevent that operation. Trace the inputs back to the preparations that can occur. Include any agreed limits separately. For a machine expected to handle an unknown input, ask whether one fixed arrangement must work throughout that range or whether the arrangement may be chosen after learning the input. For fluctuating processes, distinguish a guarantee on every run from an average or an allowed failure probability. Use MMP.8 to construct a rule when the available information limits what the operator can choose.

Follow the resources that can participate in the transformation: material, energy, prepared states, information about the input, external controls and connections to the surroundings. Describe their relevant initial and final conditions. A charged auxiliary, a memory that accumulates records and an initially correlated pair can be consumed resources even if the visible output is unchanged. Use the physical theory to decide which such differences matter to the proposed restriction.

**Can the device do it again?** Which [features of the state](../../../sections/05-part-a---kernel-architecture-cluster/34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr41---choose-the-state-step-and-inputs) determine whether the next use can succeed? Return to an identical state is needed only when the requested operation or the physical argument requires it. A changed device may still work. Restoring one measured quantity can leave another resource exhausted. Include the physical effects and cost of any reset. For a series of operations start each one with what the preceding one actually leaves, including any replenishment allowed between them. To guarantee repetition, check that the proposed method [finishes the job](../../../sections/05-part-a---kernel-architecture-cluster/34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr45---add-selection-progress-or-probability-only-when-needed) for each input still required from each reachable starting condition. For a fixed number of uses, work back from the last. Retain an earlier choice only if every possible outcome still permits the remaining work. At each choice the controller needs an action that works in all cases it cannot distinguish by then. For unrestricted repetition, show that the device starts and finishes each operation within [a set of conditions that suffices for the next](../../../sections/05-part-a---kernel-architecture-cluster/34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr44---derive-a-change-and-test-the-required-property).

The result is a physical transformation with its allowed side effects and input conditions. Keep an unspecified preparation visible as an unresolved premise. It can be useful to derive a conditional bound before that premise is settled.

#### PHY.3:4.2 - Establish which physical restrictions cover the candidate mechanisms

Follow the requested output back to its possible supplies. Try a balance if all mechanisms must draw on the same stores or exchanges. If that leaves the request open, look for a law restricting the direction of change or relating what one device can do to different inputs (§4.3). State its regime and the systems to which it applies. A local balance law can require a larger boundary when something crosses it; a law for a closed process can require explicit surroundings when the proposed device exchanges matter or information.

Explain why every process or device covered by the conclusion admits the chosen description. MMP.10:4.4 supplies this coverage requirement. Physically, it can mean including a reservoir and its controller, representing an unobserved auxiliary, or admitting all interactions allowed by the theory instead of only one circuit. Restrict the conclusion to the processes or devices described if this coverage remains incomplete.

An enlargement of the allowed class can make exclusion easier: if even a class with additional resources cannot realize the requested transformation, its contained class cannot do so. Show that containment. An approximation chosen because it is easy to calculate need not give such an enlargement; it can remove a coupling or noise source that changes what is possible. When only an approximate account is justified, propagate a suitable error allowance or retain a conditional result at that model's stated scope.

Use B.5.TU to recover the physical theory's premise and its consequence for the case. State the applicable restriction and why it covers the processes or devices to which the conclusion applies. Make any required measurements. For an optional measurement, weigh what it could establish about the premise, result or next choice against its cost (C.11.DUA §4.2).

#### PHY.3:4.3 - Construct a comparison that exposes the restriction

**Take the balance over the whole.** For a conserved additive quantity, choose a boundary and a period. Include every store inside, including any material still in transit. Each internal transfer leaves one store and enters another, so the terms cancel. The initial total plus inflow equals the final total plus delivery and all other outflow. Count each outflow once. From the initial total plus available inflow subtract the required final reserve and unavoidable other outflow to bound delivery ([§5](18-phy-3---derive-a-physical-limit-from-permitted-transformatio.md#phy35---archetypal-grounding)). If the flows depend on the design, which bounds on them hold across the whole class? Taking the greatest inflow and least loss separately can give an upper bound that no design attains. If each operation necessarily draws down a finite reserve, add lower bounds on the net draws over the proposed series and compare the sum with the usable reserve. What would have to be restored to repeat it ([§5.1](18-phy-3---derive-a-physical-limit-from-permitted-transformatio.md#phy351---bound-a-proposed-engine-without-designing-its-mechanism))? Use the comparisons below when the restriction depends on further relations.

**Compose with a reference and cancel selected changes.** Use this when an admitted reference process exchanges the relevant quantities or restores a needed condition. Choose the part of the proposal you want to eliminate from the combined account, then determine the reference's direction, amount and preparation that match it. Establish that the reference can perform that operation under the same connecting conditions. Check the form of delivery and the conditions each side requires at the point of transfer. If they differ, include whatever conversion or storage would connect them and account for its effects.

Combine the proposed and reference operations, including their auxiliaries. Cancel only the matched exchanges or restored states and keep all remaining changes. C.29.BB supplies the accounting for additive quantities. Apply the physical restriction to the composite. If it would have a prohibited net effect, derive the inequality or condition on the original proposal that avoids that effect. An ideal reference admitted by the theory suffices for the conditional argument. To run it backwards, show that the theory admits the reverse process and that the available resources suffice to start it. Reversing the equations can demand a special preparation unavailable at the output. For a reusable inverse, check what each reversal leaves for the next ([§5.1](18-phy-3---derive-a-physical-limit-from-permitted-transformatio.md#phy351---bound-a-proposed-engine-without-designing-its-mechanism)).

**Compare inputs of the same operation.** Use this when one device must perform the requested transformation on a family of inputs and a physical law relates its actions on different inputs. Hold the device and its input-independent preparation fixed. Write the relation the law requires between outputs for inputs still free to vary in the specified range. Substitute the output requirements, allowing every permitted auxiliary response. Derive the conditions this imposes on the inputs and look for an allowed combination that violates them. For a small finite family, try all combinations of the size the law relates. One violation shows that no single device obeying that law can meet the requirements for every admitted input.

An auxiliary output may depend on the input even when the initial preparation cannot. Allow that dependence in the comparison. Requiring the auxiliary to return to a fixed state when the proposal permits a changed state would prove a narrower restriction. Conversely, choosing a different apparatus separately for each input would answer a different question from the fixed-device requirement ([§5.2](18-phy-3---derive-a-physical-limit-from-permitted-transformatio.md#phy352---test-copying-across-inputs-while-allowing-auxiliary-outputs)).

These constructions can reveal a remaining physical premise rather than a bound. Name that premise and what supplying it would enable. Forcing either comparison when its connection conditions or input relation are absent adds no physical result.

#### PHY.3:4.4 - Derive the consequence with every remaining physical change included

Carry the quantities, signs, state conditions and input relations through the derivation. In a direct balance, identify the boundary at which exchanges enter or leave and the time over which the balance holds. When combining operations, cancel matched effects only under compatible units and conditions, then identify the remaining physical process.

Obtain the requested inequality, an excluded transformation, or the unresolved condition on which either result depends. When using a mathematical invariant, MATH.11 supplies the derivation from the admitted transformation rules. When a computational tool performs the algebra, retain the symbolic relation or a sufficient explanation that lets another participant inspect what the computation establishes. C.29.2 and C.29.3 govern a computation whose formulation or realization needs further work.

Distinguish a necessary bound from attainability. A proposed device can satisfy one physical restriction and still fail another, or approach a theoretical limit only as time or another resource grows. The useful output at this step says which candidates have been excluded, which remain under consideration, and which premise or construction controls the next question.

#### PHY.3:4.5 - Change the proposal at the premise that controls the result

Return the physical consequence in the terms of the working question. For a proposal outside the bound, trace the shortfall to the terms in the inequality or to the combination of inputs that violates the law. If the commission allows a change, try to supply a previously forbidden resource, allow a side effect, narrow the input family, relax precision or reliability, or change the condition for reuse. Derive the affected comparison again for the chosen change. Keep the original result for its original premises.

When the obstruction disappears, the next question may require a mechanism, an approximation or another limiting principle. PHY.2 can help construct a physical analogue for that inquiry; PHY.1 supplies physical similarity if transferring between regimes is the next difficulty. If the new question concerns an unfamiliar mathematical construction, obtain that contribution from Mathematical Thinking. B.5.MPC helps divide and reconnect those contributions among the contributors.

Stop the derivation when it supplies what the task requires. A bound may settle whether to reject a proposal. If a tighter limit is also required, derive it or identify what is missing. Judge an optional inquiry or trial by what remains unresolved. Meet any separate commitment to take a measurement or run a trial, even if the answer is already known (§4.2). A concise explanation of the compared transformation and controlling premise is enough when it allows the intended user to continue.

### PHY.3:5 - Archetypal Grounding

**What can two connected reservoirs deliver?** With no inflow or losses, subtract the mass that must remain from the initial mass of water in both reservoirs and their connection. Pumping water from one reservoir into the other adds nothing to that total. The resulting bound in [§4.3](18-phy-3---derive-a-physical-limit-from-permitted-transformatio.md#phy343---construct-a-comparison-that-exposes-the-restriction) leaves open how much can pass through the outlet in time.

#### PHY.3:5.1 - Bound a proposed engine without designing its mechanism

**Question.** A proposed cyclic machine takes 100 J from an ideal reservoir at 600 K and delivers 60 J as work. Its only other interaction is heat rejection to an ideal reservoir at 300 K. The machine returns to its initial state. Can a different mechanism make the proposal possible under these same conditions?

The physical preparation includes both reservoirs, the work store and restoration of the machine. It supplies no fuel, depleted auxiliary store or initially available nonthermal resource. The two temperatures are absolute thermodynamic temperatures. Energy balance gives 40 J rejected to the cold reservoir; that balance alone leaves the proposed output admissible.

Use the classical second-law account for these conditions. Its Clausius restriction excludes a composite process whose only net effect is transfer of heat from the colder reservoir to the hotter one. The theory admits a reversible reference between these reservoirs. It has `eta_ref = 1 - 300/600 = 1/2` and can run backward. The bound can be derived without constructing a finite-power laboratory device.

**Which exchange can we cancel?** An equal number of joules would be insufficient if one machine required heat at 600 K and the other supplied it at 300 K. For a fluid connection, check the pressure and phase as well. Here both machines can exchange work with the same store ([§4.3](18-phy-3---derive-a-physical-limit-from-permitted-transformatio.md#phy343---construct-a-comparison-that-exposes-the-restriction)). A backward reference consuming the proposed 60 J extracts 60 J from the cold reservoir and delivers 120 J to the hot reservoir. The compatible exchanges combine as follows; positive entries increase the named store.

| Store or component | Proposed engine | Backward reference | Net change |
| --- | --- | --- | --- |
| Hot reservoir | -100 J | +120 J | +20 J |
| Cold reservoir | +40 J | -60 J | -20 J |
| Work store | +60 J | -60 J | 0 |
| Both devices | Each completes its cycle | Each completes its cycle | Restored |

The net process transfers 20 J from cold to hot with no other change. It violates the selected restriction. The argument uses only the proposed exchanges and cyclic condition, so changing the candidate's internal mechanism cannot repair it within this class.

For a general positive requested work `W`, the backward reference requires `Q_hot_ref=W/eta_ref`. If `W > eta_ref*Q_hot`, then `Q_hot_ref > Q_hot`; canceling work again produces the prohibited cold-to-hot transfer. Therefore:

~~~text
W <= eta_ref*Q_hot = (1 - T_cold/T_hot)*Q_hot.
For the stated inputs: W <= 50 J.
~~~

The practical result redirects the design question to work at or below this bound or to a change in the stated resources. It does not supply the design that attains a chosen value, its power or its operating cost.

**Change the allowed physical operation.** Suppose the proposed device may also receive 20 J of external work. A forward reversible reference producing 40 J from 80 J of hot-reservoir heat, together with routing those 20 J through the work store, can supply 60 J gross output. The net work produced is 40 J. The denominator and net exchange must now reflect the actual question; this construction supplies no engine producing 60 J net work from the original 100 J alone. If exactly 100 J must still be taken from the hot reservoir, an admitted additional transfer of 20 J from hot to cold accounts for the remainder. The total cold-reservoir gain is 60 J, and both laws permit the resulting exchanges. The changed resource condition opens a construction rather than altering the earlier bound.

**How many times could we deliver 60 J?** Now allow just 20 J of stored work for the entire series, with no recharge from outside. Keep the 100 J of heat per cycle and restore the engine each time. The two reservoirs can contribute at most 50 J of net work per cycle. Each delivery therefore uses up at least 10 J of the store ([§4.3](18-phy-3---derive-a-physical-limit-from-permitted-transformatio.md#phy343---construct-a-comparison-that-exposes-the-restriction)). In the ideal model we can make two deliveries. Each time the forward reference delivers 50 J and the store supplies 10 J. A third delivery would require at least another 10 J. The earlier construction drawing 20 J at once would stop after one delivery. For a microscopic proposal with initial correlations or a nonthermal auxiliary, use the physical account appropriate to those resources. A reservoir-only calculation leaves their contribution out. The source comparison in :11 identifies a current treatment. It does not prescribe the same generalized formula for every macroscopic device.

#### PHY.3:5.2 - Test copying across inputs while allowing auxiliary outputs

**Question.** Can one device take one input qubit in an unknown pure state and produce two perfect copies on every run? The device can use an auxiliary prepared independently of the input, and its final auxiliary state may depend on that input. Discarding an auxiliary is allowed.

Use the standard quantum description of a deterministic operation. Include the device's environment and any measurement records in the description of the complete process. A fixed mixed auxiliary preparation can be purified by adding a reference system. The total evolution can then be represented by one isometry `V`, which preserves inner products. This includes deterministic operations obtained by interaction and later discarding part of the system; it does not impose that the visible two-qubit map itself be unitary. If both required output copies are pure, their joint output factors from the remaining pure total state.

Choose two distinct nonorthogonal input states `|a>` and `|b>`. Let `|0>` be the blank second qubit and `|e>` the fixed initial auxiliary. Perfect copying would require:

~~~text
V(|a>|0>|e>) = |a>|a>|e_a>
V(|b>|0>|e>) = |b>|b>|e_b>.
~~~

The final auxiliary states may differ. Define `s=abs(<a|b>)`, with `0<s<1`, and `r=abs(<e_a|e_b>)`, with `0<=r<=1`. Taking inner-product magnitudes before and after the same isometry gives:

~~~text
s = s*s*r.
Dividing by s>0 gives 1=s*r.
But s*r <= s < 1.
~~~

The requirements are inconsistent. For the concrete pair `|a>=|0>` and `|b>=(|0>+|1>)/sqrt(2)`, `s=1/sqrt(2)` would require `r=sqrt(2)`. That exceeds the allowed overlap of normalized auxiliary states. More unobserved auxiliary output cannot make this deterministic perfect copier possible under the stated account.

This is a physical restriction on one operation across its input family ([§4.3](18-phy-3---derive-a-physical-limit-from-permitted-transformatio.md#phy343---construct-a-comparison-that-exposes-the-restriction)). The mathematical step is preservation of an inner product; the physical work is establishing why the candidate devices admit that common description with the stated preparation. Showing failure of one guessed gate arrangement would leave this broader question unanswered.

**Change the input family.** Restrict it to the computational-basis states `|0>` and `|1>`, with a blank second qubit `|0>`. Controlled-NOT gives `|0>|0> -> |0>|0>` and `|1>|0> -> |1>|1>`. The same arrangement therefore copies every input in that restricted family. A different known orthogonal pair can first be mapped to that basis, copied, and mapped back on both outputs.

**Change the performance instead.** If failed runs may be discarded, the accepted operation is conditioned on an outcome and the all-runs argument no longer directly characterizes its normalized successful output. One must specify the allowed input set, success probability and failure output, then derive their restrictions. Allowing imperfect copies likewise changes the output relation and requires an accuracy question. Whether a particular success rate or accuracy is achievable requires an argument for that revised performance criterion.

### PHY.3:6 - Bias-Annotation

The method corrects two live errors: treating one device's failure as a prohibition on every mechanism, and applying a quoted prohibition after its resource or input conditions have changed. Its principal risk is selecting a convenient physical description that omits an allowed device or contribution. Keep the coverage argument next to the conclusion and use a changed-condition return to expose which premises the result depends on.

The worked proofs assume established classical thermodynamics and standard quantum operations in their stated regimes. Their conditional strength should remain visible when a research question concerns the adequacy of those theories themselves. A formal contradiction identifies incompatible premises; it does not choose by itself which empirical premise to revise.

### PHY.3:7 - Conformance Checklist

- [ ] The requested physical effect includes its input family, performance criterion and relevant preparation.
- [ ] Consumed resources, surrounding systems and any required restoration or continued capability are included where they affect the restriction.
- [ ] The selected physical account has a stated regime and a reason to cover every process or device to which the conclusion applies.
- [ ] The law gives the bound on the stated whole. Where the derivation needs a comparison, its reference operation or linked inputs meet the law’s conditions.
- [ ] The derivation retains uncanceled changes and allowed auxiliary outputs.
- [ ] The result states what the derivation excludes or what condition a proposed mechanism must satisfy. Any claim that a mechanism can deliver an allowed performance has its own grounds.
- [ ] The explanation shows which changed premise would require another derivation and what the current result enables next.

### PHY.3:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure in use | Repair |
| --- | --- | --- |
| A limit quoted without its physical preparation | A bound derived for two reservoirs is applied to a device consuming an additional resource. | Recover the complete transformation and derive the applicable restriction. |
| An algebraic inverse treated as an available apparatus | The comparison depends on a reverse process whose required preparation or control was never admitted. | Establish the physical reference operation before using its cancellation. |
| Failure of one construction promoted to impossibility | Another permitted coupling or auxiliary lies outside the calculation. | Give a covering physical description or restrict the conclusion to the analyzed class. |
| Input-specific devices hidden inside one-device wording | A calculation selects a separate operation after knowing each supposedly unknown input. | Hold the common device and allowed information fixed across the input comparison. |
| Reset or ancillary change omitted | Apparent cyclic performance consumes a stored resource or accumulates a consequential change. | Include that state change and the reset required by the actual repeatability condition. |

### PHY.3:9 - Consequences

A useful physical limit can be obtained before the internal mechanism is known. It can reduce unproductive design work, expose an omitted resource, or suggest a different input family or performance requirement. The derivation also gives collaborators a physical question to answer: a needed reference process, a covering law or an unsettled preparation.

The cost is obtaining a physical account whose reach matches the conclusion. Stronger exclusion usually needs broader coverage than failure of a candidate design. A conditional result is often sufficient to guide the next step while that coverage is developed. Near a limiting value, finite time, noise, size and implementation constraints can determine whether pursuing it is useful.

### PHY.3:10 - Architectural Rationale

The complete transformation is the shared object of the two comparison constructions. It makes hidden resources and restoration conditions available to reasoning, while leaving the internal mechanism open. Reference cancellation reduces a proposal to a constrained composite effect. Input comparison constrains what one operation can do across alternatives. These differences explain the choice in :4.3; neither construction is a compulsory stage of the other.

The physical premise gives the mathematical operation its bearing on a device. A conserved sum or preserved inner product can be studied mathematically without that interpretation. Conversely, knowing the name of a physical principle does not yet specify the permitted exchanges, preparation or input family. The method supplies this physical construction and uses the existing mathematical and common inquiry methods for their contributions.

An ideal reference helps bound real proposals when its admitted operations and the coverage relation are explicit. It serves a different purpose from a realistic simulation of one device. Both kinds of account can remain useful in the same inquiry: the bound directs construction, and the constructed mechanism reveals further practical restrictions. The explanation of a failed proposal can also generate the next problem by identifying a consequential change of premise.

### PHY.3:11 - SoTA-Echoing

**Reversible-reference comparison.** [David Tong, Statistical Physics, §4.3.1-4.3.2](https://davidtong.org/pdfs/teaching/statistical-physics/statphys4.pdf) gives the established Carnot comparison and the thermodynamic temperature ratio. It is a historical methodological anchor for composing processes and canceling exchanges. The pattern uses the construction beyond a particular working substance.

**Input comparison with auxiliaries.** [Peter Shor, Quantum Computation, lecture 5](https://math.mit.edu/~shor/18.435/oldlectures/lecture5.html) presents the no-cloning comparison and includes an input-dependent ancillary output. The present worked case spells out the total-process interpretation, overlap bound and changed-input return. The classical thermal and quantum arguments exemplify different physical restrictions and different comparison operations.

**Resource conditions in current thermodynamics.** [Aguilar and Lutz, Correlated quantum machines beyond the standard second law, version 2 (2025)](https://arxiv.org/html/2409.07899v2) analyzes initial correlations, nonthermal resources, interaction energy and changes remaining after a driving cycle. These contributions explain why a reservoir-only efficiency claim can need a different account. Its microscopic assumptions determine where its generalized expressions can be used.

**One occurrence and repeatable performance.** [Marletto, Deutsch and Vedral, Tests of constructor theory (2026), §1.4 and §3.2](https://arxiv.org/html/2606.07352v1) develops the distinction between an allowed evolution and a device able to repeat a specified transformation, including the difference between reversing dynamics and supplying a reusable inverse operation. The pattern adopts that problem distinction. The article's new constructor-theoretic principles are research proposals with their own tests; they are unnecessary premises for the two established arguments above.

First try a balance over the complete transformation. If another relation matters, choose the comparison that exposes it (§4.3). Compose with an admissible reference to cancel a matched exchange, or compare inputs when one operation must handle them all under a common law. A new account of the permitted operations, an omitted resource or a changed performance condition is a reason to revisit the affected argument and its source premises.

### PHY.3:12 - Relations

- **B.5.TU and B.5.MPC** supply theory-to-case use and division and reconnection of mathematical, physical and computational work. **B.5.QD** helps develop the next question from an obtained limit or obstruction.
- **A.3.3.TR** supplies a sufficient state description and representation of interacting changes. **C.29.BB** supplies boundary accounting and cancellation for additive quantities.
- **MMP.8 and MMP.10** supply information-conditioned choice, constraint formulation and the coverage requirement for a class-wide conclusion. **MATH.11** supplies mathematical invariant construction and use.
- **PHY.1** supplies physical similarity when the comparison must cross regimes; **PHY.2** constructs a physical analogue for the continuing mechanism question.
- **C.29.1-C.29.3** govern mathematical correspondence, computational formulation and realization where those are unresolved. **B.1.5.CM** develops a proposed composition of the work method using the physical result; **A.3.1.CC** checks the claims in that account and its description. **C.11.DUA** helps decide whether what a further inquiry could add to the finding or choice is worth the cost.

### PHY.3:End
