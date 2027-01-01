## CUST.3 - Develop a Repeatable Offering Family

> **Type:** Method pattern
> **Status:** Stable

### CUST.3:1 - Problem frame

Use this method when several local solutions suggest a common contribution, when a current family has accumulated exceptions, or when a new offering needs a deliberate range of variation. The input may be completed cases, qualified component results or explicit prospective cases; their evidence status must remain distinguishable.

The first move is to compare the result and the conditions that make it obtainable, then propose what must remain invariant and what may vary. A list of similar requests or a shared codebase does not construct that family.

Keep a one-off solution local when there is no useful, supported common contribution. A known adequate family can be used directly through CUST.4.

### CUST.3:2 - Problem

A local solution contains necessary constraints mixed with accidental arrangements. Copying it exports accidents; abstracting it too quickly removes conditions that made it work. A common technical part can coexist with different service obligations, while different technical implementations can provide one repeatable service. The family must explain these distinctions before its members are admitted.

### CUST.3:3 - Forces

| Tension | Construction choice |
| --- | --- |
| Common preparation and distinctive value | Which elements can be shared without losing the result customers need. |
| Broad applicability and supportable variation | Whether a parameter, branch, extension or separate family is justified. |
| Early investment and uncertain repetition | Whether to develop a platform now or consolidate sufficient local results later. |
| Technical transfer and permitted use | Which source materials and derived contributions may serve the next purpose. |
| Common release and installed obligations | Whether a proposed invariant can be introduced without abandoning existing members. |

### CUST.3:4 - Solution

#### CUST.3:4.1 - Establish the result the family is meant to serve

State what the recipient must obtain and which choices of implementation the order leaves open. Is the customer specifying what the work must achieve or also what it must be performed on and how? Preserve each specified condition even when changing it could give an equivalent output ([§5](16-cust-3---develop-a-repeatable-offering-family.md#cust35---archetypal-grounding)). State who uses the result, over what interval, at what quality and where a different offer is needed.

Choose cases that expose consequential variation: different inputs, operating environments, levels of recipient capability, support arrangements or acceptance conditions. When the admission rule leaves the boundary in doubt, examine a case on which the proposed rules disagree. A construction valid for the entire permitted range can already settle admission. Similar sector or customer size can help locate candidates but does not prove commonality.

Do not require an arbitrary number of sales. A qualified design basis can support a prospective family; multiple unexamined deployments can fail to do so. Mark which claims rest on observation, analysis or an untested proposal.

#### CUST.3:4.2 - Recover the common causal and operating basis

Compare how each case obtains its result. Identify the common useful function, the work needed to perform it, and the information and capabilities that work requires. Then recover the conditions on which the function depends. Establish what a locally named element does in obtaining the result before replacing its name.

For apparently common operations compare what each receives and supplies, the time available, the permitted response to failure and the evidence required. If their conditions differ, look for a narrower operation that can serve both ([§5](16-cust-3---develop-a-repeatable-offering-family.md#cust35---archetypal-grounding)).

Build an initial account of the invariants: what must remain true for all proposed members. Include meaningful input conditions, operations on which the result depends, acceptance, support and continuing responsibilities where they determine the result. Explain why each invariant matters. Try a permitted substitution. If it works, trace how the next operation uses what both versions supply. Try changing that contribution too. Before treating it as indispensable, show why no permitted alternative can deliver the result without it. Keep any terms that apply to the family in their own right. Allow substitutions over the range you can support. If the order prescribes the implementation, retain it too. Membership answers whether a configuration satisfies the family rule. To plan delivery of that configuration, establish what preparation, components, work and support constitute its provision. Admission to the family alone leaves open how this order will be fulfilled.

#### CUST.3:4.3 - Construct variations and choose their home

For each observed or proposed difference, ask whether it changes only a value, selects an already understood alternative, changes an interface, requires a different method or defeats the common result. Among forms preserving the distinction, compare the work of provision and upkeep.

| Proposed form | Construct it by | Return or rejection condition |
| --- | --- | --- |
| Parameter or configuration | Define allowable values, their meaning and effects on other choices. | A permitted value changes the obtaining method or invalidates another condition. |
| Adapter or extension | State the stable receiving interface, which inputs or outputs need conversion, what each conversion must preserve, and who maintains the adapter or extension. | The extension changes an assumed invariant or requires unsupported access. |
| Separate supported profile | Name the distinct combination of assumptions, execution and support. | Profiles share only a label and no useful common basis. |
| Common component | Extract a function with qualified interfaces and replaceable local inputs. | Useful operation depends on unrepresented local judgement. |
| Repeatable service method | Explain the work, preparation, choices, help and acceptance that transfer. | Repetition still requires hidden invention or unavailable specialist effort. |
| Local residue | Bound the case, obligation and reason for not generalizing it. | The residue repeatedly changes the shared basis and is no longer isolated. |

Compare both directions of development. A top-down family starts from a deliberate platform or common service design and derives permitted members. A bottom-up family extracts a useful common basis from differing local solutions. Use the first when the expected variation and shared investment are sufficiently understood; use the second when actual differences are still teaching you what is common. They can meet as a prospective design is corrected by deployment evidence.

When later engineering change, platform development or interface evolution is the live technical problem, obtain the complete result from [SYSE.23 — Choose What to Change So Later System Changes Become Easier](../../engineering-dpf-suite/syse/37-syse-23---choose-what-to-change-so-later-system-changes-beco.md), [SYSE.25 — Decide Whether and How to Improve a Platform from Practitioner-Task Evidence](../../engineering-dpf-suite/syse/46-syse-25---decide-whether-and-how-to-improve-a-platform-from.md), [SYSE.26 — Design a Supported Platform-Use Path](../../engineering-dpf-suite/syse/47-syse-26---design-a-supported-platform-use-path.md) or [SYSE.27 — Evolve Platform Interfaces and Contribution Paths](../../engineering-dpf-suite/syse/48-syse-27---evolve-platform-interfaces-and-contribution-paths.md). Bring back the actual supported function, interface, use path and change restrictions. Use those engineering results to construct the offering family.

#### CUST.3:4.4 - Build a member and a boundary, not only a schema

Take a proposed member and assemble it from the common basis plus the selected variations. Follow input preparation, operation, delivery, acceptance and support. Explain any conversion between supplier results and the receiving work. Where the common module falls short, take a local job at the first step the module leaves undone. Which output could the next user already work with? [Find an operation that converts an available result into that input](../../../sections/09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv441---what-would-a-new-operation-have-to-do). If it works within the promised conditions, test it as a variation. Keep a case outside the supported family until a complete way of serving it is available. For a commission about the family, identify its permitted configurations and the service each must provide. Check compatibility across whole configurations.

**How far must a check reach?** Suppose each check rules out a selection of options wherever they occur together. First establish that no permitted configuration contains any selection ruled out. Checks on single options and pairs then suffice exactly when every inadmissible configuration under consideration contains at least one of those forbidden singles or pairs. Otherwise the offending configuration passes them all. Use the family’s promises and the means of delivery to judge whole configurations independently of the checks you are testing (§§4.1–2). To look for a failure that still passes, trace several options to a step they all rely on. Try exercising them together within the selection rules. Could they overrun what that step can provide? For a short, complete list, compare what the checks admit with what the family supports, configuration by configuration. Leave disputed cases open. Once you find a failure that passes, work back to the options that let it through. If a permitted configuration contains all its options, no ban on their presence alone can exclude this failure. Include relevant absences as explicit choices or change the test. Otherwise start with all its options. For a finite selection remove options one at a time while no permitted configuration contains the remainder. Stop when no further removal preserves that property. The remainder can be forbidden without losing a permitted configuration. This gives one sufficient exclusion for this failure. Other failures can need different exclusions. Continue until every remaining failure is caught or change what the checks can observe ([C.39.RQ §4.1.1](../../../sections/09-part-c---kernel-extension-specifications/120-c-39-rq---derive-criteria-for-a-method-in-use.md#c39rq411---what-do-the-tests-specify)). State any dependence on the surrounding conditions. If the same selection works elsewhere, include the conditions that make the difference or test the whole constraint directly ([§5](16-cust-3---develop-a-repeatable-offering-family.md#cust35---archetypal-grounding)).

Vary a condition where it can affect admission. A configuration may remain supported, require requalification or fall outside the family. For a recommendation about one member, establish its fit. For a claim about every admitted member, explain why the family rules and arrangements cover all permitted combinations. A rule can cover the entire stated domain without excluding a member from it.

Where customers make their own changes, distinguish membership from the [decision to approve a submission](22-cust-9---let-customers-adapt-what-you-supply.md#cust943---what-can-we-approve-on-the-evidence-we-will-have). If the provider guarantees suitability, it cannot approve on evidence that still fits an unsuitable submission at the deadline. Could it refuse and still keep every promised choice open? If approval is due or refusal would close the only route to a promised result, find a distinction in time, prevent the unsuitable submission by construction or revise the terms. Check what customers can still obtain.

For each excluded case, explain which condition fails and what alternative remains. When the supported method would have to change, identify what would need qualification before the offer could include the excluded work.

#### CUST.3:4.5 - Separate what can transfer from what may transfer

Identify the materials and knowledge proposed for reuse, the next recipient and the purpose. Permission to perform local work, access information, learn from a case, disclose an example and redistribute an artifact can differ. Use an established permission where it covers the new use. For evidence from a customer inquiry, check the permitted uses in [MKT.12 — Investigate a Customer or Market Question for a Decision](../mkt/27-mkt-12---investigate-a-customer-or-market-question-for-a-dec.md). For material shared across customer organisations, see [MKT.14 — Develop and Change a Programme for Selected Customer Organisations](../mkt/29-mkt-14---develop-and-change-a-programme-for-selected-custome.md). Obtain specialist advice where the right or obligation depends on it.

Construct the common contribution from permitted inputs. Options include a separately agreed use, a narrower explanation, independently obtained evidence or another allowed component. Removing customer names or calling derived data synthetic does not alone establish that the receiving use is allowed.

What distinctions must the recipient make to use the replacement? Trace each to what they can find in it and in the other material they can use in time. Where the replacement must stand alone, set those other sources aside. If cases they must tell apart still look the same, supply the missing clue from permitted material. If the original also supplied evidence, which findings can the next recipient still rely on? Establish any affected properties that still need support on a permitted basis. Without permission or an adequate replacement, preserve the local result and stop the affected transfer.

#### CUST.3:4.6 - Make provision part of the family

For each member class, identify who can choose it, perform delivery, obtain help, accept the result and maintain the common and local parts. A technically reusable primitive can be one input; a supported offering also needs the work required to obtain its result.

Use CUST.6 to provide the work needed for repeatable delivery, including transfer where the offer requires it. Use CUST.7 to compare common preparation, local adaptation, variation qualification, support and changes over the relevant horizon. A broader family can save setup while increasing interaction testing and support. Compare those costs and savings before widening the family.

For a changed delivery or outcome model, receive the integrated concept from [SYSE.8 — Develop an Integrated Offering and Provider Concept for Using an Engineered Result](../../engineering-dpf-suite/syse/29-syse-8---develop-an-integrated-offering-and-provider-concept.md) where its engineered-result conditions fit. Carry responsibility, evidence and risk boundaries into the proposed members. A family of technical configurations does not automatically support a family of outcome guarantees.

#### CUST.3:4.7 - Decide what becomes supported and keep the reason revisable

Admit the common contribution only when its result, applicable members, variations, provision, permissions and ongoing responsibilities fit together. The decision can instead require a narrower family, a separately funded investigation, a local service or no change.

Identify who is responsible for the common contribution and who is responsible for any local one. Check responsibility separately from repository access. Show how to apply the admission rule with the information users will have. If the same information fits both a supported configuration and an exception, give users a way to get the missing distinction or refer the case for a decision. CUST.4 provides the choice method and CUST.8 the change method.

When a case challenges the family, decide whether it exposes a local error, an omitted variation, a failed invariant or a mistaken general rule. Revise only the affected scope. Preserve existing supported members and their obligations while a broader claim is reconsidered.

### CUST.3:5 - Archetypal Grounding

The analytical provider compares three uses. One customer supplies a monthly batch; a second has the same decision cycle but requires private hosting; a third needs an immediate decision while disconnected. Work back from the use ([§4.1](16-cust-3---develop-a-repeatable-offering-family.md#cust341---establish-the-result-the-family-is-meant-to-serve)). For an eligibility decision the interface can vary if it preserves policy, inputs and service. For an inspection of a specified software version, substituting another version changes what is inspected.

The common result is a defensible monthly eligibility answer from records interpreted under an agreed policy. The proposed invariants are an explicit status meaning, a qualified input mapping, evidence of the monthly computation and an obtainable correction route. Hosting is a variation only if monitoring, updates and support remain achievable. The report layout is local and does not change the common computation. “Validate access” here means checking a file before monthly analysis. A live authorisation decision needs different timing, evidence and handling of failure. The two may share a check on a credential without sharing the whole service ([§4.2](16-cust-3---develop-a-repeatable-offering-family.md#cust342---recover-the-common-causal-and-operating-basis)).

The provider constructs two members: hosted batch service and supported private batch service. Both use the same eligibility operation, but their deployment and support procedures differ. The private member includes scheduled access and a named escalation route. The disconnected immediate-decision case fails both the timing and obtaining assumptions. It is not admitted by adding a “disconnected=true” parameter. To include it, qualify a way to decide locally in time and establish what synchronisation and support it would need.

A common primitive is extracted as the eligibility operation with explicit input meaning and output basis. A deployment method, not another primitive, carries preparation and private-site setup. A local report service remains separately funded. The offering family combines these different types of contribution.

If the provider cannot distribute the customer samples used for qualification, can the next team still verify the private profile on permitted evidence? Independently devised illustrations can help the team understand the procedure. The common offer still depends on the properties established.

For a physical test-bench family, a common base and interchangeable measurement modules offer another construction. Connector fit does not prove measurement compatibility. A new module combination needs the corresponding calibration and technical qualification before it becomes an offering member. Apply [§4.4](16-cust-3---develop-a-repeatable-offering-family.md#cust344---build-a-member-and-a-boundary-not-only-a-schema) to space. If three optional modules each need one of two identical places and have no further spatial constraint, any two fit. Forbidding a pair would remove a valid choice. Limit the total number of occupied places to two instead.

### CUST.3:6 - Bias-Annotation

Family construction can favor the provider's convenience over meaningful customer differences. Test invariants against the intended result, not only common implementation. Conversely, customer-specific wording can conceal a useful common method.

### CUST.3:7 - Conformance Checklist

- Is the shared result defined independently of one convenient artifact?
- Are invariants justified by the useful results and the conditions for obtaining them?
- Are permitted variations and their interactions explained?
- For a selected member, can the provider construct and support it? For a family-wide admission claim, do the construction and support rules cover the admitted combinations, including joint constraints? Can a recipient apply the boundary if a requested configuration falls outside it?
- Are technical and permission conditions both satisfied for the proposed reuse?
- Are delivery, assistance, support and change responsibilities obtainable?
- Can a narrower family or local residue be selected without treating it as failed productization?

### CUST.3:8 - Common Anti-Patterns and How to Avoid Them

**Commonality by request count.** Compare the result and the conditions for obtaining it; repeated wording is not a family.

**Everything becomes a parameter.** Use a separate profile or method where the operation changes, and exclude combinations whose conditions do not fit.

**The primitive is the offering.** Add the delivery, acceptance and continuing responsibilities needed to provide it.

**Admission fields instead of construction.** Establish how members satisfying the rule can be built and supported. Examine a boundary case when it settles an open question about admission.

### CUST.3:9 - Consequences

The method produces an offering family that can guide selection, delivery and change. It can reduce repeated invention while preserving meaningful differences.

It also creates a maintenance responsibility: invariants, variations and receiving methods must remain aligned. A narrower family may have greater practical value than a broad family with expensive qualification and uncertain support.

### CUST.3:10 - Architectural Rationale

The family is defined through common useful result and compatible provision, not one universal implementation layer. This allows technical components, service methods and local contributions to remain distinct while supporting the same customer use.

Constructing before qualifying makes the admission decision inspectable. Retaining local residue prevents the family from becoming a disguised catalogue of every historical customization.

### CUST.3:11 - SoTA-Echoing

Simpson, Siddique and Jiao's platform-development account supplies the useful top-down/bottom-up distinction and the commonality/differentiation trade-off. Salvador, de Holan and Piller supply solution-space development as a capability alongside process robustness and choice navigation. CUST draws on these earlier accounts when constructing a family.

The service-productization line adds that common provision can consist of a defined service and operating method rather than a manufactured component. CUST adopts that breadth and adds explicit permission, continuing obligation and local-residue decisions. The primary abstract of Bakås and colleagues' solution-space framework supports iterative frontend/backend learning.

The family description connects its common basis and permitted variations to a construction and support rule the provider can use. A worked member can teach the construction. Coverage of the whole family depends on what the rule allows in combination. Reopen the method when a new use falls beyond those grounds.

### CUST.3:12 - Relations

CUST.2 supplies explained differences, but CUST.3 can start from independently obtained cases. CUST.4 uses the admitted solution space; CUST.5 tests consequential unknowns; CUST.6 constructs repeatable provision; CUST.7 supplies the full resource comparison; CUST.8 governs changes affecting present members.

Use the results from the cited engineering and marketing Methods within their professional conditions when constructing the family.

### CUST.3:End
