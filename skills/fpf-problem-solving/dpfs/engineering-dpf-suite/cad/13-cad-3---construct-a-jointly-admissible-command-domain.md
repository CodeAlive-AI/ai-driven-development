## CAD.3 - Construct a Jointly Admissible Command Domain

> **Type:** Method pattern
> **Status:** Stable

### CAD.3:1 - Problem frame

**Use this when** a connected controller must respect state, output or actuator limits while following commands from another computation. The upper plan may be feasible in its own model while leaving too little authority for correction below.

Start with the connected dynamics and the limit or limits the proposed command domain must respect. For each consequential limit, derive how deviation consumes its margin. Establish that the admitted commands and corrections meet the required limits together. One inequality can certify all the required limits when its satisfaction entails them. A command fails the required guarantee if it violates a necessary condition or an admissible realization violates a limit. A loose sufficient bound can leave a feasible command undecided. For continuing operation, construct a command domain with an invariant error bound and an admissible continuation. For a finite duty, bound the errors through the last required instant and establish the terminal or handover conditions in :4.4. A demonstrated incompatibility returns the design for revision.

A simulation establishes the behaviour of its modeled run. To extend that conclusion, show why the simulated cases or a bound cover the commands and disturbances admitted throughout the duty.

### CAD.3:2 - Problem

The layers can make mutually inconsistent promises. The tracker guarantees a small error only for modest commands, while the planner assumes that error before restricting its commands. Tightening an upper constraint by an arbitrary tolerance conceals that circular dependence. A feasible first command can also lead to a state from which no later command is feasible.

Establish simultaneous compatibility and the continuation required up to the task's stated endpoint.

### CAD.3:3 - Forces

| Force | Consequential tension |
| --- | --- |
| Planning freedom and correction authority | Aggressive nominal commands consume input needed for error rejection. |
| Tight bounds and defensible bounds | A smaller assumed error enlarges the command domain but can invalidate its own premise. |
| One feasible step and continued operation | Current feasibility does not ensure a viable successor. |
| Sampled evidence and continuous constraints | A bound at update instants can miss a violation between them. |

### CAD.3:4 - Solution

#### CAD.3:4.1 - Construct an invariant error set

For the linear interface of CAD.2, write

$$
e^+=Fe+Hz+Gv+w.
$$

To propose a command set S, trace the motions requested by the task through the planning update in CAD.2. Collect the nominal states and commands they require as pairs $(z,v)$ in S. Include any choices the planner may make on its own. Bound the remaining mismatch or disturbance from the plant, actuator and timing assumptions by a bounded set W. Use the initialization and reset rules to obtain the errors that E must contain at startup. A sufficient one-step condition is

$$
FE\ \oplus\ \lbrace Hz+Gv:(z,v)\in S\rbrace\ \oplus\ W\ \subseteq E.
$$

Here $\oplus$ is addition of sets. Once the displayed inclusion is established, substitution and induction keep the error in E for every permitted command sequence. Preserve correlations between z and v when they materially reduce conservatism; replacing S by a Cartesian product can enlarge the forcing unnecessarily.

One usable construction takes a positive-definite M and the norm $\lVert e\rVert_M=\sqrt{e^\mathsf{T}Me}$. Verify

$$
q=\lVert M^{1/2}FM^{-1/2}\rVert_2<1,\qquad
d\geq\sup_{(z,v)\in S,\ w\in W}\lVert Hz+Gv+w\rVert_M.
$$

The triangle inequality gives $\lVert e^+\rVert_M\leq q\lVert e\rVert_M+d$. Therefore

$$
E=\lbrace e:\lVert e\rVert_M\leq\varepsilon\rbrace,\qquad
\varepsilon\geq\max\lbrace\lVert e_0\rVert_M,d/(1-q)\rbrace
$$

is invariant. For a range of initial errors use the supremum of their norms. For a stable fixed F, a positive-definite solution of a discrete Lyapunov equation is a candidate M; verify the displayed norm inequality for the values used. Failure of this sufficient construction does not prove that no controller or invariant set exists.

For multiple timing modes, one sufficient condition for arbitrary admissible switching is a common set E containing the initial error and preserved by every admitted mode and reset map. This includes resets caused by a changed reference or error coordinate. Each step then starts in the same E, so induction covers any admitted sequence.

Separate invariant sets for the frozen modes are not sufficient by themselves. With mode-dependent or within-period phase sets $E_i$, prove that every allowed transition from mode or phase i to j, including its reset, sends the admitted part of $E_i$ into $E_j$ for all admitted commands and disturbances. Include initialization and the evolution within each phase. A boundary-map proof can use this construction, but a bound only at period boundaries leaves the intermediate phases uncovered.

#### CAD.3:4.2 - Translate error into planner and actuator constraints

The inclusions below use $x=Pz+e$ and applied input $u=Qz+Rv+Ke$. If the law gives a request instead, allow for execution error in the error dynamics and in every affected input limit (CAD.5 §4.6). For the stated applied input require

$$
Pz+E\subseteq X,\qquad Qz+Rv+KE\subseteq U.
$$

These constraints reserve physical room and actuator authority for correction. For an output constraint use the actual output map, including the mismatch term in CAD.2:4.1.

To find the correction needed in a row with error term $he$, put $p=M^{1/2}e$. Then $\lVert p\rVert_2\le\varepsilon$ and $he=hM^{-1/2}p$. Its largest value over that ball is $\varepsilon\lVert hM^{-1/2}\rVert_2$. Cauchy–Schwarz gives the bound. For a nonzero row and positive radius, take $p$ of length $\varepsilon$ along $(hM^{-1/2})^\mathsf{T}$. A zero row needs no allowance. This worst value is exact for the ball, which may include unreachable errors. For example, if $X=\lbrace x:Lx\leq b\rbrace$ and E is the ellipsoid above, each row must satisfy

$$
L_iPz+\varepsilon\sqrt{L_iM^{-1}L_i^\mathsf{T}}\leq b_i.
$$

If $U=\lbrace u:Du\leq f\rbrace$, the input row becomes

$$
D_i(Qz+Rv)+
\varepsilon\sqrt{D_iKM^{-1}K^\mathsf{T}D_i^\mathsf{T}}\leq f_i.
$$

Thus the amount of tightening comes from the connected dynamics and geometry. It is not a universal safety percentage.

Enforce these conditions at every instant covered by the claim. If z evolves between slow updates, an upper constraint checked only at those updates does not bound $Qz$ at every fast instant. Propagate the nominal trajectory or bound its intermediate states. Continuous-time constraints require a continuous evolution argument, not denser-looking sampled plots.

#### CAD.3:4.3 - Close the dependence between commands and error

The proposed command domain determines d, while the resulting E restricts the command domain. Solve for a compatible pair. Start with a desired command envelope, construct a valid E, then test the state and input inclusions. If these sufficient tests fail, try a tighter joint bound or revise the envelope, interface, gains, model or timing. Check which of the originally required operations remain achievable. Obtain a decision from the mission holder if the proposed revision changes what the system must deliver.

For a finite list of nested nonempty bounded sets $S$ of permitted pairs $(z,v)$, suppose you can evaluate the finite suprema in §4.1 and check the rows in §4.2 throughout each set. Keep the model, gain, initial set, disturbance set and norm in §4.1 fixed, with $q<1$. Start with the smallest set. For each set take the least radius given by that formula, using the supremum for $d$. Try the row tests in §4.2. Enlarging the set cannot reduce this radius or remove a command that failed a row, so stop at the first failure of these tests. Check the duty and continuation separately on the candidates you kept. A later candidate might still work under a sharper argument. A more direct formulation searches for S and E satisfying the error inclusion and the physical constraints together. For finite-dimensional parameterizations this can be an optimization or feasibility problem. No generic solver or convergence guarantee follows from writing that problem.

Do not treat repeated tightening as automatic convergence. A mapping that sends candidate planning sets to newly permitted sets can reverse inclusion: larger commands produce larger errors and smaller permitted commands. Alternating bounds may remain separated. Establish a nonempty self-consistent pair and its inclusions; do not use a numerically stationary iteration as the proof.

When a bound is conservative, try retaining command correlation, phase-dependent sets or a better model while keeping the hard constraints in force. For a fixed qualified loop, compare a joint state-command admissible set with the separate command and error envelopes used here. [CAD.Reference:4.5.1](04-cad-reference-4---the-layered-planning-and-feedback-branch.md#cadreference451---keep-a-qualified-loop-and-govern-its-commands) gives the governor entry, and :11 identifies a construction using time-dependent estimation bounds. Establish its successor conditions for the actual command rule before replacing this sufficient construction. If an actuator cannot deliver the proposed input and the choice of command is open, look for another admissible way to produce the effect. Allow later commands to depend on the information available when each is chosen (§4.4). If you establish that no permitted policy can do it, or the impossible input itself is prescribed, take the incompatibility to those who can change the plant, the architecture or the terms of operation (CAD.Reference §4.3).

#### CAD.3:4.4 - Construct a continuation, not only one permitted command

For a finite duty, show that a permitted policy reaches the agreed terminal condition by its deadline and satisfies the constraints required along the way. If the policy is still to be designed, work back from the terminal condition. At each earlier choice seek a command that respects the current limits and leaves a feasible continuation after every allowed outcome. Group histories by the information available then and require one such command for each whole group (§4.4 below and CAD.5 §4.6). Start the forward check with the admitted initial errors and bound the errors reachable at each successive instant under that policy. Check the applicable command and physical limits using the corresponding bound at each instant. The final bound may be sufficient even when it cannot be preserved for another step. Include a safe handover or shutdown if the duty requires one. Work may finish at a terminal state with no successor in the previous operating mode. For continuing operation, each decision must leave an admissible continuation. For the nominal update $z^+=A_pz+B_pv$, seek a set Z such that every admitted z has at least one permitted v with $z^+\in Z$.

Start with a set $Z_0$ of nominal states. To retain all feasible continuations, start for instance with all states appearing in $S$. Repeatedly remove states without such a successor:

$$
Z_{n+1}=
\lbrace z\in Z_n:\exists v,\ (z,v)\in S,\ A_pz+B_pv\in Z_n\rbrace.
$$

At an exact fixed point $Z$, check initialization in $Z$. At each step restrict the planner to commands $v$ satisfying both $(z,v)\in S$ and $A_pz+B_pv\in Z$. Choosing among them preserves a next choice by induction. A finite iteration gives an outer candidate. Check the successor condition before relying on it. Gridding requires an error bound.

**Which differences must reach the planner?** Let $\mathcal C(z)$ contain exactly the commands that pass both tests at $z$. Suppose the planner must choose using only a report. For each possible report take the intersection of $\mathcal C(z)$ over all states in $Z$ that could give it. Any command in that intersection keeps the next nominal state in $Z$. A command outside it loses this justification in at least one possible state. A conservative domain can exclude commands that a sharper argument would admit.

* For **one command**, a nonempty intersection suffices at this decision. Which commands leave a common choice after **each** possible next report? Repeat for as long as required. For indefinite operation exhibit a family of information sets covering initialization. In each, give a common command that returns to the family after every possible report. If a device instead leaves several commands available, [check the choices actually left open](../../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca46---construct-the-exchange-that-makes-the-parts-work-together).
* For **every command in the original set** to remain available without admitting others, states sharing the report must have identical sets. Otherwise a command in just one set would have to be both offered and withheld. Reporting which set applies suffices at this decision. Can the source obtain and deliver that distinction in time?
* **What if we have to update that report ourselves?** Suppose the nominal states and commands are finite, any of those states can be the known starting state and the only new information is the command applied to the nominal model. Start by grouping states with the same command set. If one command from a group leads to different groups, [split the original group by destination and repeat](../../foundational-thinking-dpf-suite/math/15-math-2---treat-objects-as-the-same-while-preserving-operatio.md#math2431---find-the-coarsest-classes-that-preserve-answers-after-every-change). Members separated by a split need different answers after that command or a further common sequence. Keep the final group as the report. It gives both the present command set and the next group for each offered command.

With observations arriving during operation, use [CAD.5 §4.4](10-cad-5---choose-observations-and-internal-state-for-control.md#cad544---preserve-the-information-needed-by-the-next-update) to recover what the planner can tell after each update. Before ruling out a design from initialization, [check whether earlier choices could prevent the conflict](10-cad-5---choose-observations-and-internal-state-for-control.md#cad546---establish-control-under-that-information).

An alternative is to exhibit a smaller terminal set T and an explicit admissible terminal law. A finite plan ending in T then has a feasible continuation by appending that law. For receding-horizon use, the standard shift argument also needs the actual next nominal state, retained feasible tail, modeled uncertainty and implementation to match the argument. A measurement-based reset must preserve the initialization and feasibility conditions or use an independently qualified recovery.

If a new optimization fails or misses its deadline, continuing a previously feasible tail can be legitimate only while its assumptions hold. “Use the previous plan” is not a universal fallback.

#### CAD.3:4.5 - Use a continuous-time branch only with its stronger premises

Let D be the domain of the connected continuous state on which the model and the bounds below apply, including the reference and any controller state on which the argument depends. Start the trajectory in D and suppose a differentiable function V satisfies, throughout D under the admitted input law,

$$
V\geq c_e\lVert x-Pz\rVert^2,\qquad
\dot V\leq-\alpha V+\beta\lVert w\rVert^2,
$$

with positive $c_e,\alpha$, nonnegative $\beta$, and $\lVert w(t)\rVert\leq\bar w$. Let $\tau_D$ be the first exit time from D, with $\tau_D=\infty$ if there is no exit. For every $0\leq t<\tau_D$ on which the solution exists, integration gives

$$
V(t)\leq e^{-\alpha t}V(0)
+\frac{\beta\bar w^2}{\alpha}(1-e^{-\alpha t}).
$$

Consequently $\lVert x-Pz\rVert\leq\varepsilon$ on that interval, where
$\varepsilon^2=\max\lbrace V(0),\beta\bar w^2/\alpha\rbrace/c_e$.
If h is Lipschitz with constant $L_h$ on a state domain containing both x(t) and Pz(t), requiring
$h(Pz(t))\geq L_h\varepsilon$ implies $h(x(t))\geq0$ on the same interval.

To claim the conclusion for all future time, separately establish continued existence and containment of the connected trajectory in D under the allowed reference evolution and disturbances, for example through a forward-invariant subset of D containing the admitted initial states. A tracking-error bound alone does not prevent the reference and plant from leaving the region where the derivative or Lipschitz bound is valid.

This is a sufficient construction for the stated connected dynamics and admissible input law. For example, if $e=x-Pz$ obeys $\dot e=Fe+Gw$ with stable (Hurwitz) $F$, solve $F^\mathsf{T}M+MF=-I$ for positive definite $M$ and try $V=e^\mathsf{T}Me$. Use $2e^\mathsf{T}MGw\leq\lVert e\rVert^2/2+2\lVert MGw\rVert^2$ and the extreme eigenvalues of $M$ to obtain the constants. For any proposed $V$, check the derivative, domain, actuator feasibility and treatment of the moving reference. Sampling, estimation, saturation and delay must either occur in that dynamics or be covered by its perturbation bound.

#### CAD.3:4.6 - Separate recognition, mathematical assurance and physical reliance

An engineer can recognize a promising design from a shrinking error trace or a plausible margin. The invariance and continuation arguments establish conditional properties of a mathematical model. For the installation, bound each constrained quantity using measurements with their errors and timing, justified physical limits or both. Compare actual resets, execution delays and excursions with those admitted in the proof. A physical test can expose a mismatch. Extending the guarantee to untested runs also needs grounds for the model, parameter and disturbance limits and execution bounds over that duty.

A decrease condition that applies only outside a threshold does not, in discrete time, prevent a jump from inside to outside. Verify an invariant-set inclusion or use a one-step bound valid on the entire proposed set. Likewise, a small average error is not a worst-case constraint bound.

### CAD.3:5 - Archetypal Grounding

For the held-reference case of CAD.2, $a=1/2,N=4,\delta=0.1$ give $E=8/75$. Since $|u|=(1-a)|e|$, a sufficient input bound is $4/75\approx0.05333<0.06$. Requiring $|r|\leq1-E=67/75$ also suffices for $|x|\leq1$. This position tightening is conservative: the scalar convex update can support less restrictive position arguments. It is not claimed to be the maximal command domain.

Now allow the reference to jump by up to 0.2 in either direction at the start of each four-tick block. Hold it constant for the rest of the block. This permits an average change of 0.05 per fast tick within each block. Then $\delta=0.2$, $E=16/75$, and the sufficient input bound is $8/75\approx0.10667$. An initial jump from $x=r=0$ to $r=0.2$ commands $u=0.1$, which violates the limit. Saturating u changes the error dynamics and requires a new analysis.

For continuous joined segments with $|d_k|\leq0.05$, $E=0.1$ and $|u|\leq0.05$. Choose $|r_k|\leq0.9$ and initialize $|x_0-r_0|\leq0.1$. Then the stated state and input limits hold at every fast sample. Generate the next reference by clipping $r_k+d_k$ to the interval $[-0.9,0.9]$, with $|d_k|\leq0.05$. The choice $d=0$ is always available, so the reference domain has an explicit continuation. This proves model feasibility even at a boundary; it does not promise arrival at every requested target or continuous physical safety between samples.

### CAD.3:6 - Bias-Annotation

Robust envelopes can be unnecessarily restrictive, especially when correlations are discarded. Conversely, nominal examples can make the operating domain look larger than the evidence warrants. Keep sufficiency, necessity, conservatism and empirical observation distinct.

### CAD.3:7 - Conformance Checklist

- The bound covers the actual initial condition, command class, mismatch and timing modes.
- Switching uses a common invariant set or proved transitions between the admitted mode or phase sets.
- A continuous-time claim ends at the first exit from its proof domain unless continued existence and containment in that domain are established.
- Every claimed constraint is tied to the instants or continuous intervals covered by the bound.
- Nominal commands leave justified correction authority.
- The command/error dependence closes without a circular assumption.
- The permitted choices and information available at each update support the required continuation or an explicit limit on the duration of the claim.
- Physical reliance is no broader than the model and implementation evidence.

### CAD.3:8 - Common Anti-Patterns and How to Avoid Them

A tolerance selected first and justified afterward can consume imaginary authority; derive it with the command domain. A nonempty feasible set can contain dead ends; test successors. A sampled safe plan is not a continuous safety argument. A stable controller plus actuator saturation is a different closed loop from the unsaturated proof.

### CAD.3:9 - Consequences

The designer obtains commands that the whole architecture can support under stated conditions, or a precise reason to revise it. Some planning freedom is exchanged for dependable correction. The result may be conservative and computationally expensive; those costs belong in CAD.4.

### CAD.3:10 - Architectural Rationale

The lower guarantee and upper assumption concern the same connected behavior. Error propagation and constraint propagation therefore form one coupled construction. Adding continuation prevents a one-step solution from being mistaken for an operating strategy.

### CAD.3:11 - SoTA-Echoing

**How can a command domain support continued constrained operation?** Sections :4.1–4.4 combine robust error containment, constraint tightening and a separate continuation argument. This construction adapts [Stamouli and colleagues' constraint-propagation construction, §§4–5](https://arxiv.org/html/2504.10461). Their Proposition 1 establishes output and input limits at the slow samples. To extend the input guarantee to every fast sample in (16), they set $Q=0$, eliminating the feedforward term $Q\bar{x}_\ell$ in (11). The state of the planning model still enters the tracking error. Here each claimed time interval is explicit, and direct set inclusion establishes invariance without extending a decrease-only condition into a global bound. The price is a sufficient domain that may exclude useful commands.

An alternative for a fixed qualified loop is a governor's joint state-command admissible set ([CAD.Reference:4.5.1](04-cad-reference-4---the-layered-planning-and-feedback-branch.md#cadreference451---keep-a-qualified-loop-and-govern-its-commands)). It can retain relations discarded by one common error envelope. [Castroviejo-Fernandez and colleagues, §§4–6, especially Proposition 2](https://arxiv.org/html/2401.02054v1) further use observer-error bounds and a sequence of admissible sets with a proved successor relation. Adapt that idea when a worst-case constant disturbance envelope is unnecessarily restrictive; the extra assumptions on estimation and disturbance variation, and the set computation, must be worth the enlarged domain. This motivates the return in :4.3 rather than weakening a hard constraint.

A predictive safety filter is another alternative when the requested object is a plant input and a finite backup trajectory can be computed. [Milios, Wabersich, Berkel and Schwenkel, §§II–IV](https://arxiv.org/html/2404.05496v2) distinguish recursive constraint satisfaction from additional stability guarantees and supply separate stabilizing conditions. Adopt that distinction in :4.4 and CAD.4:4.2. Such a filter needs its model, terminal ingredients and online computation; inserting it after the tracker changes the law analyzed in CAD.2.

For continuous dynamics, the [Matni–Ames–Doyle treatment, §4.5](https://arxiv.org/html/2401.15185) supplies a distinct safety-transfer line. Section :4.5 adapts the connection through an explicit error margin, conditional on remaining in the derivative and Lipschitz domains; it does not assume that every nonlinear controller supplies those premises. Reopen the selected containment construction when conservatism prevents the task, the admitted switching or disturbance changes, or the intended claim changes from constraint satisfaction to convergence or completion.

### CAD.3:12 - Relations

CAD.2 supplies the connected dynamics for the chosen interface and timing. CAD.1 is the return when no useful command domain exists for the selected split. CAD.4 uses the size and cost of the feasible domain in whole-candidate comparison. MMP.18 supplies general compatibility reasoning; this pattern supplies the control-specific invariance, margin and continuation construction.

For feedback on an estimated state, CAD.5:4.7 supplies the extra forcing and input allowance. Use its run-wide error bound, including startup and allowed delivery modes, before qualifying the resulting command domain.

### CAD.3:End
