## B.3.3 — Assurance Subtypes & Levels

> **Status:** Stable

### B.3.3:1 - Problem Frame

**Use this when.** You need to assess a claim for a receiving use, interpret a published assurance level or design criteria for recurring decisions. Start with what the recipient needs to decide, the applicable conditions and the choices left to the assessor. A published profile may have settled some of those choices.

A performance test, a proof and a terminology comparison answer different questions. Treating their presence as a maturity recipe can approve a poorly supported performance claim while demanding an irrelevant proof from a well-supported empirical result.

**Practical gain.** Choose the assurance contribution that can change the receiving judgement, and retain a sufficient qualified result without purchasing evidence merely to raise its label.

**Ordinary boundary.** A source locator, permission, status report or direct domain result that makes no assurance claim needs no B.3.3 classification. An ordinary assurance judgement can use B.3's compact result without constructing a level scheme. A domain's required proof, study or assurance profile applies when its claim and use require it.

### B.3.3:2 - Problem

How can a recipient distinguish relevant conceptual, logical and empirical support without mistaking a link, evidence type, score or maturity label for an argument that the relied-on claim is adequately supported?

The tension is between comparable reporting and unlike assurance questions. Repeatable criteria help a shared use; a universal ladder hides differences in claim scope, consequences, assumptions and admissible evidence. Formal precision helps inspect an inference, but cannot compensate for an inapplicable premise.

### B.3.3:3 - Solution

Use B.3 to identify the target claim and receiving use. Ask what could make the proposed conclusion fail. Follow that possibility to the correspondence, inference or observation that can resolve it. A single applicable argument can settle the use. For a decision requiring several contributions, check that their subjects, conditions and conclusions fit together. A result can be given without an `AssuranceLevel`.

#### B.3.3:3.1 - Assurance subtypes answer different questions

| Subtype | Code | Question answered | Contribution and boundary |
| --- | --- | --- | --- |
| Concept-Bridge Assurance | CBA | Do the load-bearing terms and participants correspond across the descriptions being used? | Compare the meanings, referents and conditions that can change the argument. Use B.5.3 to interpret domain terms in an FPF claim and F.9 to test a bridge between distinct local meanings for the proposed use. A discovered or repaired mismatch can change the assurance conclusion. Performing a comparison does not itself improve a relation's congruence. |
| Verification Assurance | VA | Does the claimed consequence follow under the stated specification and assumptions? | Inspect the proof, logical argument or applicable construction. The result supports that consequence under those premises; it does not establish that a running system satisfies its environmental assumptions. |
| Validation Assurance | LA | Does the empirical basis support the claimed performance in the receiving conditions? | Examine relevance, coverage, measurement quality, limitations and contrary results. A simulation supports a claim about its modelled conditions; transfer to a system needs the applicable model-to-world warrant. |

A mathematical consequence may need a proof alone, a performance claim empirical support alone. A safety claim needs its protective argument and required evidence. Interpret `FV`, `EV` or `CL` only for the bearer and scale in the argument (B.3). Neither `FV ≥ threshold` nor `EV > 0` establishes adequacy. Follow a `verifiedBy` or `validatedBy` link to examine what it supports.

#### B.3.3:3.2 - Use a level only through its justified profile

Define a profile or levels for a recurring decision when comparison helps. Specify the claims, uses, conditions, meaning of levels, evidence rules, grounds for thresholds, measures, scales and grounds for reconsideration.

Work back from the conclusions or actions recipients must distinguish. For a first proposal, take one such conclusion. Work back to a sufficient argument and the findings it would need (§3.1). Try using the findings together as one sufficient basis for the level. Check how an assessor could obtain them for the next case and what another sufficient argument could establish without them. Group actual or possible findings by the conclusions they warrant, keeping alternative arguments where their grounds differ. Hold the proposed level fixed and change the subject, part tested or operating conditions. If that changes the warranted conclusion, its scope or the action, preserve the distinction in the criteria or limit their scope. Include alternative sufficient arguments where allowed. Try reaching the level while lacking grounds for the conclusion. Then try a sound argument for the conclusion that the rule would reject. A general argument may settle either question. Adjust the rule, retaining required exclusions.

Does one level support every use another allows? Establish the promised order across the applicable conditions. Better accuracy over a narrower range need not do so. State which uses each qualifies.

To endorse a level, show how the evidence meets its profile. To report a past assignment, identify the decision, designation or profile and scope. A mistaken assignment can still be a historical fact. The legacy names `Unsubstantiated`, `Substantiated` and `Axiomatic` supply no criteria. Axiomatic and constructive grounds concern a consequence or construction and imply no universal precedence over empirical support. Abduction alone assigns no level `L0`.

When proposing or reviewing a safeguard, trace what could go wrong without it and who would be affected. Weigh that protection against cost, delay and displaced work. Follow applicable rules and commitments even when the conclusion is already supported. If you seek a change or have a duty to refer a proposal, take it to those entitled to make the change. Rely on a change only once it takes effect. A one-off judgement can stop with the qualified result, without an `AssuranceLevel` or an explanation for its omission.

#### B.3.3:3.3 - Preserve scope and inspect the grounding

**What transfers to the receiving claim?** A design can establish a consequence under stated assumptions. To apply it to performed work, establish the steps and conditions that consequence depends on. A result for every member of a range applies to each subset. With a count or rate, first establish who was counted.

* **From a group to a subset.** If at most `f` members failed, a subset of `m` distinct members contains at most `min(m, f)` failures. With exactly two outcomes, at least `max(0, m − f)` passed. A pass rate for the whole can therefore leave a small subset entirely undecided.
* **From several groups to their union.** Under one criterion and one outcome per member, count distinct passes and distinct members. For each count, adding two group totals counts the overlap twice. Subtract the corresponding overlap once. If membership is uncertain, vary the shared passes and failures together within the possible memberships. Does the conclusion hold throughout? A weighted average by group size counts repeated appearances.
* **From components to a measured result.** Follow each contribution through the [measurement relation](../09-part-c---kernel-extension-specifications/27-c-16---measurement-metrics-characterization.md#c16531---construct-the-measurement-relation) to the quantity used in the decision. For additive errors on the same scale, the absolute error of the sum cannot exceed the sum of the absolute bounds valid together. For a difference, subtract the two error terms before bounding. An identical additive error cancels. A common error proportional to the input remains proportional to the input difference. A positive estimated advantage greater than the absolute bound on its error stays positive. For an upper limit, compare it with the highest value the evidence permits, or use a justified upper bound. With measurement error defined as measured value minus reference value ([VIM §2.16](https://jcgm.bipm.org/vim/en/2.16.html)), subtract the error from the measured value to recover the reference value. If the measured value is `m` and the error lies in `[l,u]`, the reference value lies in `[m − u, m − l]`. A bound above the limit can leave compliance open.

**What evidence would decide the question?** Which explanations fit the evidence? If none do, check the model and evidence. If they all give the same answer, that can settle the question. For an unresolved choice, retain every explanation still possible. To construct a test, follow each explanation from the inputs you can set to the reading or verdict you could receive. Compare what they predict at an available setting. If needed, try changing the input or what you ask the supplier to report. Can their difference exceed the uncertainty in distinguishing them? For each feasible test derive the reports each explanation permits, including uncertainty and what the recipient will actually get. Account for changes caused by testing when deriving the remaining explanations, choices and time. A report shared by opposing explanations leaves that test inconclusive on that branch. To secure a yes or no, choose one test whose every possible report settles the question or permits a further such choice in time. For a bounded number of tests, first suppose the chooser retains the reports and can use them in time. Start where no further test is possible. A possible final report history suffices exactly when all explanations still possible there give the same answer. Work back, keeping every available test whose branches all suffice. If the next choice or verdict is made with less information, bring together the histories still indistinguishable then. Can each participant follow a rule on that information that works with the others throughout (C.32.LCA §4.4)? Even if every opposing pair can be separated, check whether any one start works for all ([C.43 §4.3](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions)).

State structural claims as readable Working-Model relations. Where a rule, agreement or commission prescribes CT2R-LOG for an assertion or an authorised participant selects it (B.3.5 §4), use the grounding specified for that relation. Structural parthood uses the applicable C.13 `sum` or `slice` construction trace. Collection belonging uses the collection's `set` trace. These elected branches declare `validationMode=axiomatic`. Other permitted relation claims retain their applicable logical or empirical support. A level label alone does not elect this profile. A grounding account and the author's `validationMode` are inputs to inspect. Neither creates the relation, makes an empirical premise true, nor decides its currentness. Assurance publications remain downstream of the Working-Model surface under E.14.

#### B.3.3:3.4 - When could a fresh test settle the question?

Compare the reports the recipient could obtain under each explanation. A test can settle the question in one step if every report it could yield allows only one answer, even when it leaves several explanations open (§3.3). [Which available input and which form of report could distinguish the explanations?](18-b-3-3-assurance-subtypes-levels.md#b339---archetypal-grounding)

### B.3.3:9 - Archetypal Grounding

A team needs a converter for non-safety-critical measurements within given temperature and input ranges. Calibration, an error analysis and observations in use support error below the justified tolerance of 2% of full scale throughout those ranges. Limit support to that use. A boot test and glossary mapping alone would establish startup and term correspondence, leaving accuracy open. For an invariant inspect its proof. A protective function or new range calls for its own assessment.

**Which reading should we request next?** Apply §3.3 to a change in the quantity the recipient needs. The supplier can return either a reading or a verdict against the old tolerance.

For example, take inputs from 20 to 80 with full scale 100. Input 40 gave 40.4. The new use allows at most 0.2 error in the increase from 40 to 80. Suppose the readings are exact and the error is either a constant offset or a constant percentage of input. An offset of 0.4 cancels in the difference. A gain of 40.4/40 = 1.01 makes the increase 40.4, too large. The remaining rig goes only to 60. The offset stays at 0.4 while the gain adds one hundredth of the input. Raise the input to 60 and ask for the reading itself. A result of 60.4 identifies the offset and supports the use. A result of 60.6 identifies the gain and rules it out. Both pass the old tolerance. If the service returns only that verdict, even a fresh run leaves the choice open.

Now allow the response curve to bend above 60. Two curves agreeing through 60 can give 80.4 and 80.8 at 80. Even every reading the supplier can deliver would then leave the choice open. Seek a bound on that bend or access to a higher input. Include measurement uncertainty in the possible reports. Check who can select the input, obtain the reading and use it in time (B.3.4 §4.5). Use B.3 §4.9 to identify who chose the earlier test.

### B.3.3:4 - Conformance Checklist

A Target of Assurance (ToA) denotes the claim being assessed for the named use, not an undifferentiated score for its whole system.

- **CC-B3.3.1 (Relevant support):** A positive assurance conclusion MUST identify the relied-on claim and use and explain how the cited basis supports it. A `verifiedBy` or `validatedBy` link is insufficient.
- **CC-B3.3.2 (Needed correspondence):** Where differing terms or participants can change the argument, the assessor MUST resolve the load-bearing correspondence through the applicable bridge. Other judgements have no general term-mapping prerequisite.
- **CC-B3.3.3 (Qualified levels and thresholds):** An endorsed level MUST have an applicable profile and evidence meeting its criteria. Reporting a past assignment requires grounds for what the authority decided, including its scope. A commissioned profile explains how its criteria distinguish the intended decisions and what grounds justify the claims of ordering or coverage it makes. The target claim and receiving use determine which formal, empirical or constructive support is required.
- **CC-B3.3.4 (Bridge scope):** A required bridge MUST cover the differences on which the conclusion depends. It SHALL NOT demand mapping every mechanism term to FPF as the price of a sufficient ordinary judgement.
- **CC-B3.3.5 (Scope of support):** Design and performance claims MUST retain their subjects, evidence and conditions. An assurance conclusion transferred from a whole to a constituent, from constituents to a whole or from a design to an execution states what warrants that inference under the receiving conditions.
- **CC-B3.3.6 (CT2R-LOG grounding):** When B.3.5's profile is elected, the structural and collection branches MUST retain their distinct current construction traces and declared modes. A level assignment SHALL NOT replace the required grounding or impose the profile on unrelated claims.
- **CC-B3.3.7 (Downward-only dependence):** Assurance publications or records SHALL NOT impose vocabulary or layout back onto the Working-Model surface.

### B.3.3:5 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure in use | Repair |
| --- | --- | --- |
| Tested but referring to different things | The acceptance clause and the architecture description use “Sensor” for different participants; the test concerns only one. | Resolve that correspondence and re-examine affected claims; more test links do not fix it. |
| Perfect blueprint, unsupported operation | A proof assumes conditions that the actual system has not been shown to meet. | Obtain or use the needed empirical and assumption evidence for the claim, or narrow the conclusion. |
| Maturity by receipt | A fresh smoke test and a term mapping receive a positive performance label. | Judge the support for the requested performance, not the receipt count or type combination. |
| Proof as an admission toll | Sufficient empirical support is rejected because an unrelated formal proof is absent. | Apply the evidence rules for this claim. Retain any proof needed for the inference. Also supply any proof separately owed under a rule or agreement. |

### B.3.3:6 - Consequences

Recipients can inspect which claim and use an assurance result supports, its grounds and its limits. Teams direct effort towards relevant gaps and can reuse evidence that covers the claim.

Comparability becomes profile-specific. Defining a useful shared profile takes judgement about consequences, criteria and evidence; routine uses avoid that overhead.

### B.3.3:7 - Rationale

A claim, argument and evidence have different functions. Assurance improves when a contribution closes a relevant gap under applicable assumptions. Counting evidence types or increasing formality cannot guarantee that improvement.

B.3 supplies this claim-and-use structure and its source account. [ISO/IEC/IEEE 15026-2:2022](https://www.iso.org/standard/80625.html) concerns the structure and maintenance of assurance cases. This pattern adapts maintained, inspectable support to a receiving use; its subtype distinction and optional level profiles are FPF choices, not a level ladder attributed to that standard. Reconsider a local profile when its evidence model, receiving decision or threshold basis changes.

### B.3.3:8 - Relations

- **B.3, A.10 and C.2.1:** define the assurance result, evidence-use references and target claim.
- **B.5.3 and B.3.5/C.13:** supply needed concept correspondence and the elected, relation-specific construction account.
- **C.2.1 and E.14:** keep the identified Working-Model claim distinct from its assurance publication. A.4 supplies a System design/operation comparison only when that is the claim being assured.
- **B.3.4 and C.27.TA:** qualify currentness by the relied-on use, conditions and temporal reference.
- **C.11.DUA, C.19.2 and C.11:** appraise a proposed check, determine how much work the method warrants or choose among available options, respectively.
- **B.4 and Part D:** may consume a qualified assurance result in their transition or decision rules; this pattern supplies neither an automatic evolution gate nor risk-acceptance authority.

### B.3.3:End
