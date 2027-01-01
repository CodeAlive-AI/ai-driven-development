## C.31.RSA - Reusable Structure Accounting

> **Type:** Characterization pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.31.RSA:1 - Problem frame

Use this pattern when planning another delivery or reviewing a claim of reuse. Work out which part came from a shared design, procedure or physical article, which work was specific to the delivery, and what the next use requires. A team can use the same procedure twice and still need new measurements each time.

Claim-use boundary: any use that relies on the RSA account to make a claim beyond reusable-structure accounting is outside RSA. Examples include comparison, publication, evidence validity, assurance or safety-case reliance, gate use, architecture scale preference, causal use, selected-set result declaration, candidate synthesis, and local decision.

Record with C.31.RSA only the reusable locus, bespoke residue, accounting basis, report-only share, repair direction, and source-return condition. Add another claim only after naming and applying the pattern that defines and tests it.

Start from the receiving reuse question and an adequate existing account, or recover reuse and residue from relevant instances as in :4.0. Explain any warranted repair or bounded exception. An adequate ordinary account can finish. `ReusableStructureTriage` can retain these distinctions:

```text
ReusableStructureTriage:
  describedHolonRef:
  reuseQuestion:
  deploymentBoundary?:
  intendedAccountingUse:
  claimScopeRef?: U.ClaimScope
  qualificationWindowRef?:
  architectureClaimRef?:
  structureRefs:
  structuralAspectRefs?:
  accountingRelationRefs:
  evidenceRefs:
  whereReusableStructureCurrentlyLives:
  whereBespokeResidueCurrentlyGrows:
  residueRefactoredInto?:
    template | interfaceSpecification | methodDescription |
    workStructure | evidencePackage | assuranceArgumentStructure | otherDeclared
  residueAcceptedAsBoundedException:
  sourceReturnCondition?:
  relatedClaimPatternsIfClaimed:
  stopCondition:
```

Use a fuller accounting description when the receiving question needs its structure references and accounting rule. Stop when the practitioner can answer the question asked. Locating a reusable part may suffice. For a proposed refactoring, identify the local work that would remain. Retaining or sharing that answer need not create another form.

What goes wrong if C.31.RSA is missed:

- a reusable share is treated as a proof of modularity;
- one-off work is hidden under a reuse label;
- evidence reuse is counted without validity context;
- hidden residual uncertainty is averaged with reusable templates; and
- "more reusable structure" is treated as always better.

What C.31.RSA buys in practice: the practitioner can state where structure is reusable, where it is bespoke, what source-side distinctions must remain reachable, and when the result is report-only accounting.

Not this pattern when the question under repair is source-label recovery, module-interface relation repair, modularity-characteristic selection, measurement or comparability admissibility, architecture scale preference, mathematical-lens use, or any outside-RSA use named above.

Use `C.30.STRAT`, `A.6.M`, `C.31`, `C.16`, `A.10`, `B.3`, `G.6`, `C.31.ASAP`, `C.29`, `G.5`, or `C.11` as appropriate; do not treat C.31.RSA as the synthesis or selector pattern.

### C.31.RSA:2 - Problem

Architecture teams often say that structure is reusable, repeated, templated, common, standardized, or bespoke. Those phrases are useful, but they do not say what is being counted, described, or compared.

Structure can be selected from functions, flows, control relations, module interfaces, work methods, evidence packages, regulatory arguments, data schemas, deployment constraints, or exception networks.

Functional, flow, control, module-interface, work, evidence, and assurance structures may be included only under their declared `accountingBasisRef`. Name any evidence, assurance, or source relation being claimed by value, and state any source-return condition relied on by the account.

The practical question is: which reusable loci matter, which bespoke residue remains, what source distinctions are lost by accounting, and what repair or source return follows?

### C.31.RSA:3 - Forces

| Force | Tension |
| --- | --- |
| Reuse visibility vs false proof | Reusable loci should be visible, but a share is not proof of quality, assurance, or architecture adequacy. |
| Accounting convenience vs heterogeneous structure | Templates, interface grammars, work methods, and evidence packages do not automatically share one unit. |
| Residue repair vs useful exception | Some bespoke residue should be refactored; some should remain a bounded exception. |
| Compression vs source return | Accounting can summarize structure, but downstream action may require return to source-side records. |
| Local triage vs cross-case comparison | A local report-only share can guide repair; comparison needs declared scale, unit interpretation, admissible comparability relation, and comparator admission named by value. |
| Reuse value vs reuse cost | More reusable structure can increase interface cost, evidence decay, or loss of needed variation. |

### C.31.RSA:4 - Solution

C.31.RSA governs reusable-structure accounting over declared structures and structural aspects. Use an adequate existing account directly. When reuse and residue have not yet been distinguished, recover them from the available instances below. The triage and accounting forms can retain the answer; a quantitative account still needs its declared basis.

#### C.31.RSA:4.0 - Recover reuse and residue from instances

What crossed from one delivery to another? For a past use, start with a feature of the delivery. Look for the operation that supplied it and the design, procedure, result or article that operation used. Compare with the earlier work and identify any local change. A common feature can suggest where to look. Establish actual use from the job instructions and the work as done, including which versions were available in time. Two products can meet the same test by independent designs. To credit a design choice, establish what was still open after the instructions, settings and assistance already supplied, who chose and on what grounds. Earlier completion can rule out a particular copy as a source. Check how else its content could have reached the work before excluding the design itself (§5.1). To commission another design, compare the choices and help involved with those for which the performer has demonstrated the necessary judgement (§5.1).

For a proposed reuse, follow the recipient’s task to the step the contribution would change. Compare what reaches them with what lets them carry out that step. If you have [acceptance tests](../../dpfs/engineering-dpf-suite/syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd), compare the situations and behaviour they cover with the intended use. Try continuing the task with exactly what would pass. If you still have to devise a test, take one intended use. Follow what the recipient would need to do or observe and work out what the part must supply then. Check whether the test would detect a shortfall. Which observations, expectations and grounds for using an earlier result still apply? A change can leave the procedure usable and call for another run. For each admitted delivery find which versions work with its interfaces and permitted adaptations, and what work those adaptations require. Separate demonstrated coverage, definite exclusions and the open cases. What observation would settle an open case that matters?

For one version across a nonempty family look for a version known to serve every member. Rule out that promise when every candidate fails somewhere. In between, try an unresolved combination that could save or eliminate a remaining candidate. If the version may vary, identify what stays common and when the permitted choice can be made. The person or system making it needs one workable choice across the deliveries it still cannot distinguish. Check shared commitments together. Keep the narrower uses even when the family claim fails (§5.1).

1. **Follow the same required result through the instances.** Use the available products, configurations, instructions, test and approval material, or actual work records to recover what supplies that result, what it receives, and the conditions of each connection. C.30.ASV helps recover the selected structure; C.32.MWA.PP:4.1 and :4.4 help trace performance and provision when those relations matter. Compare the relation or way of doing.
2. **Explain the differences that matter.** Which obligation, input, environment or local arrangement accounts for each difference? Where a step differs, try one delivery’s procedure in the other setting. If it fails, compare what it requires with what the performer had, could do and had to deliver. Where the original choice matters, establish who chose and why, even if only one procedure could succeed. For each competing explanation trace what it requires of the instructions, resources and work before delivery. Compare with the dated records or the provider’s account. The same operations and result can follow from an independent design or a supplied rule. Look for the proposed source and for evidence of its use before that choice (§4.0). Try a contrasting delivery or trial for a remaining question it can answer. A new trial may settle feasibility while leaving the original choice open. Preserve independently established reuse while investigating a difference.
3. **State the reusable rule and its permitted variation.** Try the same contribution in the next delivery. If a choice has to vary, find what each delivery allows. For deliveries still indistinguishable at that choice, look for one option they all permit (§4.0). Try using the differences you can detect in time to choose between options. Check the proposal back at the first site. Identify the shared steps, which values or operations may vary and under what conditions each variant can supply the result. For a claim about all deliveries check the full range (§4.0). A necessary customer-specific approval or local adaptation may remain bespoke. A repeated workaround may instead expose a missing parameter, interface condition or Method step. Actual substitution, evidence validity and assurance claims retain their subject rules; resemblance between instances does not establish those claims.
4. **Choose the next sufficient result.** The shared rule, its permitted changes and the remaining local work may finish the account. When considering a repair under :4.5, trace its consequences through an affected delivery, including who would take on the work moved elsewhere. C.32 can use the proposed change as a candidate. Record a relocation as accomplished when it has taken effect.
5. **Count when a count or share matters.** Select the population, unit and reuse test from the question (§§4.1–4.4). For a threshold, bound the result across the possible classifications. If both bounds settle the comparison in the same way, that answers the threshold question (§5.2). Keep any separate requirement to document the cases. If the comparison remains open, tighten the bounds or resolve the cases that could change it. Counted uses, valid evidence reuse and the ability to share a Method across deliveries require different grounds.

#### C.31.RSA:4.1 - Typed accounting description

```text
ReusableStructureAccountingDescription@Context:
  accountingBasisRef:
  structureRefs: FinSet(SelectedStructureReference)
  structuralAspectRefs: FinSet(StructuralAspectDescriptionRef)
  reusableStructureSlots:
  bespokeResidueSlots:
  hiddenOrResidualUncertaintySlots:
  slotBasisRefs?:
  admissibleAggregationRuleRef?:
  reportOnlyShares?:
  sourceReturnCondition?:
  admissibleUse:
  nonAdmissibleUse?:
```

`accountingBasisRef` states what counts as one unit, what qualifies and how overlaps and changes between deliveries affect the count (§§4.3–4.4).

Well-formedness: every slot is over declared `structureRefs`, declared `structuralAspectRefs`, and one declared accounting basis. Slot labels are explanatory; they are not root kinds and are not automatically commensurable.

#### C.31.RSA:4.2 - Explanatory slot labels

A local accounting description may use explanatory slot labels such as:

```text
S_function
S_flow
S_control
S_type
S_interface
S_scale
S_work
S_evidence
S_changePolicy
S_unique
S_crossScopeUnique
H_residual
```

These labels are local slots, not FPF ontology. `H_residual` is residual uncertainty or unmodelled variance under the accounting basis. Its value is not automatically commensurable with counts or other measures of interface grammars, work templates, evidence packages, or regulatory arguments.

#### C.31.RSA:4.3 - Report-only shares

```text
ReusableStructureShare:
  report-only share over declared structureRefs and structuralAspectRefs
  under accountingBasisRef; not an architecture amount

BespokeResidueShare:
  report-only share under accountingBasisRef

HiddenOrResidualShare:
  report-only uncertainty or residue interpretation under accountingBasisRef
```

For a share, identify the counted population, the scale and unit or unitless interpretation, the counting rule and a positive total. Count each eligible unit once or state how weights and overlaps are treated. For a count share, divide the qualifying count by the eligible count. For nonnegative weights additive on that basis (§4.4), divide the qualifying weight by the total eligible weight on the same basis.

A comparison or ranking additionally needs aligned bases, preference direction when relevant, and its applicable comparator, such as `CG-Spec`, `ComparatorSetRef` or a governing comparator reference. A gate or decision needs that comparator only if its rule relies on such a comparison; it retains its own other requirements.

A share with an established counting basis can remain a bounded local report when stronger reliance lacks grounds.

#### C.31.RSA:4.4 - Pseudo-sum boundary

An explanatory decomposition may be useful:

```text
total-described-structure under accountingBasisRef:
  reusable slots
  bespoke residue slots
  hidden or residual uncertainty slots
```

Add only contributions that the accounting rule makes additive. Trace entries in both views to the contributions being counted (§5.1). Establish what each identifier denotes and where it is unique. Match the contributions using evidence for the chosen unit, such as a work order and the performer’s time entries for hours of work. If both separate and shared work fit, bound the total over the possible matches. For ranking use the comparison rule in §4.3.

#### C.31.RSA:4.5 - Structure-relocation actions

RSA is useful because it points to relocation and repair actions:

| Situation | Repair direction |
| --- | --- |
| Repeated delivery work contains structure that is not explicit in the work or method description being used. | Identify who could reuse the rule and the work saved. Compare that gain with the cost of making it explicit, maintaining it and handling variations before changing a `MethodDescription` or work arrangement. |
| Repeated interface exceptions are handled one by one. | Trace what the two sides exchange in the affected installation. Identify what makes this exchange possible despite the mismatch. Trace what would fail without that local change, such as an adapter. Check any rules governing the connection. Keep a local adapter when it resolves the mismatch economically and its use is allowed. Consider a shared interface change when it would serve the affected configurations and its migration and conformance costs are justified. A.6.M governs the module-interface relation. |
| An undocumented dependency crosses module or view boundaries. | Try varying one choice. Trace which other parts or uses would then need a different choice, a fresh check or a change of work. Make the dependence explicit, move the boundary, relate the two descriptions or say when to return to the source. |
| Evidence is recreated for each instance. | Identify which claim, configuration and conditions the earlier evidence covers. Reuse the result where it still answers the question. Check separately which observations or trials are due for this instance. The same procedure may serve for these or for conditions the old evidence did not cover. |
| Regulatory or safety-case residue remains one-off. | Split reusable argument structure from context-specific exception; apply B.3 to the assurance claim, including a claim about safety-case support, and G.6 when a citable provenance path is needed. |
| Compression hides needed distinctions. | Take what the recipient has to establish or decide. Vary what the summary omits about the deliveries while keeping that summary fixed. If one choice suffices, look for a choice and justification that work across the remaining possibilities (§4.0). If the recipient needs the exact differences, or no such common choice will do, include the missing information or show how to retrieve it in time. Use C.29 when choosing or transferring the mathematical representation, or relying on its result, leaves an unresolved question. |
| Bespoke residue protects necessary local variation. | Keep it as a bounded exception with its use conditions and the limits on relying on it. |

Where would the work of accommodating a variation move, who would do it and what would that change for the recipient?

**What could we share when each user needs a different answer?** Trace the answers back to material prepared separately for each user. Do the preparations start from the same data? If so, try storing those data once. What work could we move to each request or do on the result that comes back? Derive how each user would still obtain an acceptable answer ([CMP.3 §4.2](../../dpfs/foundational-thinking-dpf-suite/cmp/11-cmp-3---share-and-schedule-repeated-subcomputations.md#cmp342---define-reuse-by-the-answer-the-continuation-needs)). Check which version each request would reach, who may see it and whether the shared supplier can serve the requests together in time. Compare storage and updates for the separate preparations with storage, transfers and work per request under the proposed arrangement across the intended range of use ([C.31.ASAP §4.3](78-c-31-asap---which-architecture-is-preferable-under-scale.md#c31asap43---architecture-scale-preference-rule)).

After a relocation or reuse move, ask what got worse:

| Reuse move may improve | Check what may worsen |
| --- | --- |
| Template reuse | Loss of needed variation, hidden local exception, or stale source-return condition. |
| Interface grammar | Interface relation cost, conformance work, change cost, migration cost, or substitution constraint. |
| Work-method reuse | Context mismatch, extra handoff cost, slower local response, or hidden work exception. |
| Evidence-package reuse | Evidence decay, validity-window mismatch, missing context witness, or assurance overread. |
| Assurance-argument reuse | Weakest-link dependency, certification-window mismatch, or unexamined regulatory exception. |
| Compression or lens-backed accounting | Lost source distinction, observer-budget dependency, or C.29 stop-condition breach. |
| Bespoke-residue reduction | Reduced resilience, local-fit loss, or new hidden coupling. |

An RSA move identifies the reusable and residual loci, the basis needed for its accounting claim, and the warranted repair or retention. Inspect the possible costs and losses above; state those supported by the case and any condition that could change admissibility. Preserve an unresolved consequence as a question rather than inventing a loss or return condition.

#### C.31.RSA:4.6 - Triage and accounting use boundary

A qualitative account can be sufficient when the practitioner needs to locate reuse, residue and the next warranted repair. Use the triage form if it helps retain that answer.

Develop the accounting rule and structure references when the question depends on a numeric share, comparison of aspects or distinctions hidden by summarization. The fuller description can organize that content. Preserve source-return conditions when they change use. Publication of an adequate account does not require a new form; assurance, scale preference and decisions need the additional grounds of their own claims.

#### C.31.RSA:4.7 - Reopen and lowering conditions

An RSA result retains its declared scope, structure edition and accounting basis, together with source-return and comparator conditions on which its use depends. Reopen the triage or lower the admissible use when any of the following changes:

- a hidden source distinction becomes action-relevant;
- the accounting basis changes or proves heterogeneous;
- the selected structure, structural aspect, interface grammar, evidence package, work method, or assurance argument changes edition;
- a comparator set, CG-Spec, or outside-RSA use is added after a report-only share was recorded;
- downstream reliance uses the RSA result for outside-RSA evidence, assurance, gate, causal-use, scale-preference, or decision work that the RSA note did not admit;
- evidence validity, assurance window, or source-return condition decays;
- recurrence changes a bounded exception's cost, conditions or justification;
- a reuse move improves one locus while worsening interface cost, variation loss, evidence decay, assurance work, source-return cost, or hidden bespoke residue.

Block the dependent comparison or ranking when its required comparator or aligned basis is missing; preserve a valid bounded report. For another gate or decision, recover the missing premise under its own rule.

If the accounting basis is unknown, retain only the qualitative or source-only meaning supported. If reuse and residue cannot be distinguished at one locus, mark that part unresolved while preserving independently established parts.

### C.31.RSA:5 - Archetypal Grounding

Account for structure at declared loci under a declared accounting basis.

In one architecture, reusable structure may be located in a template and interface grammar. In another, it may be located in a test package, regulatory argument, work method, or flow pattern. In a third, the reusable part may be small, but the bounded exception is what preserves safety or local fit.

A share can be useful as a local report. It becomes misleading when it hides which structure was counted, which structure was not counted, and when the reader must return to source records.

Holon and episteme: the structures being accounted over are selected architecture-relevant structures in context. The RSA description describes those structures; it records the local accounting slots, report-only share values, and any source-return condition.

#### C.31.RSA:5.1 - Worked case: reusable evidence package, bespoke delivery work

Situation:

```text
A regulated product line has reusable component templates and a reusable test package.
Each customer delivery still repeats approval work and bespoke integration exceptions.
```

Start with the delivery instructions, completed approval material and integration exceptions. The ordinary variants use the same component interfaces and test procedure within the package's stated operating envelope. One customer's approval adds an on-site witness required by its contract; another delivery repeats an adapter workaround because its input format falls outside the shared interface grammar.

Trace what each delivery involved back to the agreement, the test procedure and the fit of the interfaces. Three contributions emerge.

- a reusable test procedure within its conditions;
- a necessary customer-specific witness; and
- an unresolved design choice about accommodating the input format.

If the delivery record does not explain an extra step, compare the order, applicable rules and interfaces with the provider’s account where available. Leave the reason open if those sources do not settle it. Before dropping the step, check what still depends on it and whether anyone still owes it.

Apply §4.0 to the adapter. Suppose the first site can take versions A or B, the second B or C, the third A or C. Each pair could use one version. None serves all three. If the supplier may vary the version and can distinguish the third site in time, it can issue B to the first two and A to the third. Count the common interface design separately from the versions built. If engineering and delivery both record the same hour of adaptation, the work took one hour. After an interface change, check again where the work is actually done.

Who designed the adapter? An installation record can leave open who chose how to translate the input format. Recover what the supplier specified and what the installer still had to decide. A specification received after installation could not have guided the initial work through that copy. Check for earlier drafts or instructions before ruling out the supplier’s design. Credit the installer for the choices they made and justified. For a new assignment compare those choices with the ones still open (§4.0).

The next contract calls for the on-site witness. Keep the common test preparation and arrange the visit. Suppose the adapter changes an input signal. The old component test can still settle the response to the old signal. Compare the new signal with the range actually covered. If it falls outside, qualify the changed path or choose a covered configuration. If acceptance still calls for a trial at the site, run the service with the adapter in place. Return to §4.5 to compare changing the shared interface with retaining the local work.

`ReusableStructureTriage`:

```text
describedHolonRef: product-line delivery system
reuseQuestion: which selected structures are reused and where does bespoke residue grow?
deploymentBoundary: regulated customer deployments
intendedAccountingUse: decide the next reusable-structure repair
claimScopeRef: reusable-structure accounting for regulated delivery
qualificationWindowRef: 2026Q3 regulated-delivery review window
architectureClaimRef: C.30 architecture claim for the product-line delivery system and its selected delivery structures
structureRefs:
  component template structure
  interface grammar structure
  evidence package structure
  delivery work structure
accountingRelationRefs:
  reuse, exception, and bespoke-residue relations for the named deployments
evidenceRefs:
  deployment, approval, integration-exception, and reusable-test-package records
whereReusableStructureCurrentlyLives:
  component template structure
  reusable test package
  interface grammar for standard variants
whereBespokeResidueCurrentlyGrows:
  customer-specific approval work
  integration exceptions outside interface grammar
  local evidence witnesses not covered by reusable package
residueAcceptedAsBoundedException:
  on-site witness required by this customer’s contract
sourceReturnCondition:
  return to deployment evidence and regulatory exception record before assurance or gate use
relatedClaimPatternsIfClaimed:
  direct evidence-validity rule and its required source-to-use grounds; `A.10` when a replayable evidence account is needed; `G.6` for a needed citable provenance path; `B.3` for assurance reliance; `A.6.M` for an unresolved module-interface claim; `C.16` for measurement; `A.19.CPM` for a selected profile comparison
stopCondition:
  report-only accounting; establish comparison, evidence-validity or assurance grounds when that further use is made
```

The interface change is available for design and testing. Once it is implemented, use the affected deliveries to establish where the adapter work now occurs and what its cost is. Count one design per interface if the order concerns designs. To find the work that remains local, count the corresponding work items or hours. Neither the number of interface variants nor the length of their description determines that effort.

#### C.31.RSA:5.2 - Anti-case: high share hides a bad architecture move

Situation:

```text
A product line released 20 screens. Build records trace 17 to a shared template. Two were built from independent designs without the template and meet the same visual specification. The origin of the last screen is unknown.
Teams report local work on input and integration exceptions.
```

For an agreement requiring at least 85 percent of the released screens to use the template, the 17 traced uses suffice. Between 17 and 18 screens used it. An exact percentage, or a decision at a 90 percent threshold, depends on the origin of the remaining screen. Comparing screen appearance could establish conformity with a visual specification. It cannot recover that missing build history.

The same account leaves open whether to fund the template for the next release. Compare the cost of maintaining and adapting it with the cost of developing and maintaining the independent designs for the planned assortment. Include the local work on both alternatives. A common template can save production work while moving more work into integration.

Compare applicable offers, engineering estimates or work records for the planned assortment, including interface maintenance and local adaptations. Use observed costs when reporting work already done. An offer covering the full intended service can settle its quoted price while actual future expenditure is still open. Use A.6.M for a disputed interface interpretation, C.16 for a cost measure and C.11 for the local funding decision.

These grounds can support comparison of the existing variants before any interface is changed. A chosen repair changes the candidate and reopens the affected accounting and comparison.

Keep the release count when the next release changes the planned assortment or the cost comparison. Reopen only the answer that depends on the changed facts.

#### C.31.RSA:5.3 - Transfer case: neural-network block replacement

Situation:

```text
A model architecture replaces a repeated attention block with a hybrid SSM-attention block.
The benchmark improves, but cache placement, memory access, and ablation evidence change.
```

To transfer RSA from product-line architecture to neural-network architecture, use the already recovered reusable locus or first apply `C.30.STRAT` to treat `block`, `cache`, and related terms as source labels. Then RSA names the declared structures and accounting basis:

- trace which earlier topology, dataflow, cache rule or evaluation harness the team used. To credit a new design, establish which choice the team made beyond implementing the supplied architecture;
- check the target's memory layout, input distribution and tuning needs before offering the same change for another model;
- benchmark gain is not reusable-structure accounting by itself;
- establish evidence and causal claims under their direct rules; use `A.10` for a needed replayable source-to-use account, `G.6` for a needed citable provenance path, and `C.28` for causal-use recovery. Use `C.29` for an unresolved mathematical representation choice, transfer or reliance question.

Report what crossed from the previous design into this one. For example, if the team reused the test harness but changed the cache layout, count reuse of the harness on its own terms. Identify the change, what to look up again if another model is proposed and which rule tests each benchmark, evidence, causal or mathematical claim. A higher score alone leaves the reuse question open.

### C.31.RSA:6 - Bias-Annotation

| Bias risk | C.31.RSA repair |
| --- | --- |
| Reuse-good bias | Do not treat more reusable structure as automatically better. Ask what repair, cost, or source-return condition follows. |
| Share-proof bias | Do not let `ReusableStructureShare` prove modularity, quality, or any outside-RSA use named in the claim-use boundary. |
| Hidden-unit bias | Do not sum templates, interface variants, work items, and evidence packages unless the stated rule makes the contributions additive. |
| Residue-bad bias | Do not treat every bespoke exception as waste. Some residue is a bounded exception that preserves local fit or safety. |
| Evidence-reuse bias | Distinguish a count of repeated package uses from a claim that its evidence is valid for a new use. The latter retains the required validity conditions and any material source return. |
| Compression bias | Do not let accounting hide distinctions needed for action, assurance, causal use, law-domain review, regulatory review, or subsequent decision reopening. |

### C.31.RSA:7 - Conformance Checklist

| ID | Check |
| --- | --- |
| `CC-C31.RSA-1` | The account identifies reusable and bespoke loci and the intended use. For a past delivery, establish what it drew on. For a proposed reuse, check which versions can serve the intended deliveries and whether the required choices can still be made in time (§4.0). Reuse an adequate account; triage and full-description forms are optional. |
| `CC-C31.RSA-2` | An accounting description identifies its structures, aspects, accounting rule, reuse, residue and relevant uncertainty. It states the bounded use and what the figures or other evidence leave open. Numeric shares retain the counting and scale basis in section 4.3. |
| `CC-C31.RSA-3` | Report-only shares are marked report-only unless every outside-RSA use being made and named in the claim-use boundary meets the conditions defined by its applicable pattern. |
| `CC-C31.RSA-4` | No text treats RSA as proof of modularity, quality, or any outside-RSA use named in the claim-use boundary. |
| `CC-C31.RSA-5` | Heterogeneous slot labels are not summed unless a declared accounting basis and aggregation rule make the operation admissible. |
| `CC-C31.RSA-6` | Each bespoke residue interpretation states a repair direction, bounded-exception condition, source-return condition, or governing-pattern application. |
| `CC-C31.RSA-7` | For an evidence-validity claim, recover the grounds for this use. Apply `A.10` for a needed replayable source-to-use account and `G.6` when a citable provenance path is needed. Use `B.3` for an assurance claim, including one about safety-case support. |
| `CC-C31.RSA-8` | RSA does not duplicate the C.31 characteristic taxonomy; it uses C.31 only when a modularity characteristic under evaluation, such as bespoke residue, evidence reuse, or residual uncertainty, must govern the accounting interpretation. |
| `CC-C31.RSA-9` | Source-return condition is present when accounting hides action-relevant source distinctions. |
| `CC-C31.RSA-10` | Comparison or ranking uses aligned accounting bases and the applicable comparator. A gate or decision requires that comparator only when its own rule relies on the comparison; other missing grounds block only the dependent use. |
| `CC-C31.RSA-11` | The RSA note names reopen or lowering conditions for source distinction change, accounting-basis change, structure-edition change, implicit-interface change, comparator change, evidence or assurance decay, downstream reliance, repeated bounded exception, and reuse move side effects when those conditions are needed for the record. |
| `CC-C31.RSA-12` | Preserve clear source meanings; use C.30.STRAT when unresolved stratification or structure meaning changes the accounting use. |

### C.31.RSA:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| `ArchitectureAmount` | A reusable share is treated as an amount of architecture. | Restate as report-only share under one declared accounting basis. |
| `ResidueIsWaste` | All bespoke residue is marked bad. | Trace the local work to the condition it serves (§4.0). If a change is at issue, compare keeping that exception with meeting the same need through a shared arrangement, including the costs and the work each would move elsewhere (§4.5). State where the exception remains warranted. |
| `HeterogeneousPseudoSum` | Templates, interface variants, work items, evidence packages, and exceptions are summed as if they shared one unit. | Establish additivity, recover overlap or keep the contributions separate (§4.4). |
| `EvidenceReuseAsAssurance` | Evidence reuse share is treated as assurance. | Establish what the reused evidence covers here. For replay, citation or assurance use the relevant rule in CC-C31.RSA-7. |
| `RSAAsC31Duplicate` | RSA repeats every modularity characteristic. | Keep RSA to reusable loci, bespoke residue, residual uncertainty, report-only shares, and source-return conditions. |
| `NoSourceReturn` | Accounting hides source distinctions used by downstream action. | Vary what the account leaves open (§4.5). Where that changes the action or its grounds, restore the distinction, arrange a timely return to the source (`sourceReturnCondition`) or narrow the use. |

### C.31.RSA:9 - Consequences

Benefits:

- Reusable structure and bespoke residue become visible without a false architecture amount.
- Comparing what each delivery used with what the next one needs can reveal the remaining local work before anyone counts a share (§4.0).
- Report-only shares can guide repair without becoming proof.
- Evidence reuse, work repeatability, interface grammar, and bounded exceptions can be separated instead of averaged.

Costs:

- Some reuse reports remain report-only.
- Numeric shares require an explicit counting and scale basis. Comparison needs aligned bases and its comparator; each further claim adds only its own required grounds.
- The pattern raises a source-return question whenever accounting hides distinctions needed for the requested conclusion or action.

### C.31.RSA:10 - Rationale

C.31.RSA is separate from C.31 because accounting over reusable structure answers a different question from choosing modularity characteristics. C.31 asks which characteristic changes action. C.31.RSA asks where reusable structure and bespoke residue are located under a declared accounting basis.

C.30 distinguishes an architecture relation from its selected structure. RSA does not define `StructureAmount`. An accounting description can still report shares, but only under declared structure refs, structural aspects, and an accounting basis.

The pattern also keeps residue ethically and practically neutral until interpreted. Bespoke residue can be a defect, a local necessity, a safety boundary, a regulatory constraint, or a deliberately accepted exception. Trace that work to the local need or obligation it serves. Test what would be lost if the shared arrangement replaced it and what work would move elsewhere (§4.5).

### C.31.RSA:11 - SoTA-Echoing

| Question | Source and scope | What to use | What the alternative misses | When to return |
| --- | --- | --- | --- | --- |
| What does the reported share cover? | C.25 and C.16 | Keep the population, measure, period, mechanism and evidence for each quality claim separate (§4.3). | The same share can conceal different operating costs (§5.2). | Recount when the unit or population changes. Reopen the quality claim when the mechanism or operating conditions change. |
| Are the views counting the same thing? | [ISO/IEC/IEEE 42010:2022, scope](https://www.iso.org/standard/74393.html) and the [conceptual model](https://www.iso-architecture.org/ieee-1471/cm/) concern descriptions. | Use the viewpoints, model kinds and correspondences to locate the structures. Trace the contributions themselves before adding (§4.4). | Even conforming views can describe the same work twice. | Resolve a change of correspondence through C.30.AD, C.30.ASV and E.17.0. |
| Which substitutions does the common interface support? | [MOSA](https://www.cto.mil/sea/mosa/) [guide §§2.1, 3.2.3, Table D-1](https://www.cto.mil/wp-content/uploads/2025/03/MOSA-Implementation-Guidebook-27Feb2025-Cleared.pdf) and Android’s [Generic Kernel Image](https://source.android.com/docs/core/architecture/kernel/generic-kernel-image) | Take conformance checks from MOSA. Android separates the common kernel from vendor modules and [limits the interface guarantee](https://source.android.com/docs/core/architecture/kernel/stable-kmi) by branch and supported symbols. Apply those two questions together in §§4.0 and 4.5. | [Compatible releases](https://source.android.com/docs/core/architecture/kernel/gki-versioning) can differ as binaries. Counting interfaces as reused binaries overstates reuse. An open interface alone establishes no choice of supplier. | When the version or actual dependency changes, check substitution with A.6.M and retest affected uses. G.5 covers the supplier set and C.11 the purchase. |
| Does a repeated cluster represent reuse? | Eppinger and Browning, *Design Structure Matrix Methods and Applications*, product architecture | Trace typed dependencies through actual instances (§4.0). | Equal counts or similar partitions can come from independent implementations. | If the relation changes, revisit the modularity claim with C.31 and the count with C.16, A.18 and C.29. |
| Should we optimize the share? | Goodhart’s and Campbell’s warnings about targets | Compare gains with work displaced into integration (§§4.5, 5.2). | Rewarding the count alone can reward moving cost out of view. | When incentives change, check the work behind the reported count again. |
| Is the old boundary still useful? | Parnas’s information-hiding criterion as applied in C.31 §4.1.1 | Ask which change the boundary was meant to hide and trace actual dependencies (§§4.0, 4.5). Reconsider the result when they change (§4.7). | The public interface can stay fixed while a local workaround creates a new dependence. | Reopen affected uses when that dependence changes. |
| Should we share a design, a version or only the procedure? | Bachmann and Clements, [*Variability in Software Product Lines*, §§4–5](https://www.sei.cmu.edu/documents/753/2005_005_001_14600.pdf) | Adopt the distinction between the cost of providing variation and that of exercising it. For a family, recover when the variation can be chosen and with what information (§4.0). | Providing a choice per delivery fails if production commits earlier (§5.1). | Revisit the split when the assortment or the point of commitment changes. Use C.32 for redesign and C.31.ASAP for scale preference. |
| Can the evidence travel with the argument? | [GSN v3](https://scsc.uk/gsn) and [OntoGSN](https://arxiv.org/abs/2506.11023) | Follow the links from the claim to its evidence and context. Recheck coverage at the new site (§§4.5, 5.1). | Reusing a queryable argument can reproduce an expired premise. | Use A.10 and G.6 for replay and provenance and B.3 for assurance when the claim, context or validity period changes. |
| What survives replacement of a block? | GonzoML’s vocabulary of architecture operations, applied in §5.3 | Resolve what the names denote. Trace the topology, flows, memory placement and evaluation procedure separately (§4.0). | Repeated names and a better benchmark can hide a changed dependency. | Resolve changed meanings through C.30.STRAT, changed flows through C.30.TFS-REL, and causal attribution through C.28. |

A source can define the test for conformity while leaving open the origin of the article and the cost of reuse. Choose the evidence for the question actually asked.

If a new fact changes a reuse claim, return to §4.7. Keep independently supported historical counts.

### C.31.RSA:12 - Relations

| Pattern | Relation |
| --- | --- |
| `C.30.STRAT` | Recovers unresolved stratification or structure meanings when they change the reusable locus, residue, accounting basis or next action. |
| `C.31` | Supplies modularity characteristics under evaluation; RSA does not duplicate the characteristic taxonomy. |
| `A.6.M` | Supplies module-interface claim repair when reusable interface or platform-grammar wording carries such a claim. |
| `C.30`, `C.30.AD`, and `C.30.ASV` | Supply architecture-claim, architecture-description-use, and structural-view context, respectively, for the structures being accounted over. |
| `C.16`, `A.17`, `A.18`, `A.19`, `A.19.CPM` | When RSA shares are used beyond report-only, use C.16 for measurement construction, A.17 for Characteristics, A.18 for scale, unit, and operation legality, including any score used; A.19 for a CharacteristicSpace or reusable space predicate when current; and A.19.CPM for comparison of admitted profiles under a declared comparator. |
| `C.25` | Governs broader quality-family bundles when reusable structure is used in a quality claim. |
| `A.10`, `B.3`, `G.6` | A.10 supplies a replayable source-to-use account when needed; G.6 makes an established provenance path citable; B.3 governs assurance claims, including safety-case support. Reliance retains the grounds required by its claim. |
| `C.29` | Helps resolve mathematical representation choice, transfer or reliance when the accounting's ordinary mathematical treatment does not already answer that question. |
| `C.27`, `C.28`, `C.31.ASAP`, `C.18.1`, `C.19.1` | For claims arising from residue growth or reuse movement, use C.27 for temporal-claim adequacy, C.28 for causal use, C.31.ASAP for architecture alternatives under a declared scale variable and window, C.18.1 for scaling-law lens binding, and C.19.1 for scale-based preference or declared generality policy; a generality preference for architecture structure remains a declared local analogy or policy. |
| `C.32.P2S` | RSA rows may supply reusable structure, bespoke residue, evidence reuse, or source-return pressure to an architecturing flow. Candidate synthesis, selected-set result declaration, and architecture decisions remain outside RSA. |
| `G.5`, `E.17`, `E.24.PUB`, `C.11` | Use `G.5` for selected-set result declaration, `E.17` for a source-backed publication face and source return, `E.24.PUB` for the publication occurrence and audience availability, and `C.11` for local decision. Candidate synthesis stays with `C.32`; RSA defines or tests none of these uses. |

### C.31.RSA:End
