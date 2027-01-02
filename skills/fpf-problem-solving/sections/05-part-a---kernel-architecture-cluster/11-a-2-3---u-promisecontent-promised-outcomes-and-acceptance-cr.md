## A.2.3 - `U.PromiseContent` — Promised Outcomes and Acceptance Criteria
> **Type:** Definitional promise-content episteme pattern
> **Status:** Stable

### A.2.3:0 - Use This When

Use this pattern when a project needs to state what is promised to a consumer before asking who is obligated, what work occurred, which system exposes access, or which evaluation method and A.10 evidence relations support a fulfilment assertion.

Typical moments:

- an SLA publication, service catalog, product offer, public API promise, utility offer, or government-service description contains a statement about what a consumer may rely on;
- a team says "the service" but might mean promise content, provider organization, API, access point, delivery system, method, ticket, or performed work;
- an acceptance decision turns on whether the promise concerns one delivery, a population of requests or readiness over time (§8.2).

**Primary EntityOfConcern.** The EntityOfConcern of this pattern is `U.PromiseContent`: a consumer-facing promise-content episteme. For each PromiseContent episteme, the exact C.2.1 EntityOfConcern is the A.2.3:4.1.1 `OutcomeSpec` episteme designated by `promisedOutcomeSpecRef`. Its claim graph states the promised outcome, any eligibility predicate, and acceptance claims; `accessSpec` separately describes the access method when that description is current.

**First useful move.** For an existing promise, recover the terms that apply. When drafting a promise, start from what the consumer needs to do or have assured, by when or for how long. Which activity, state or choice must the consumer be able to rely on? Follow the proposed use to what the provider would have to do, deliver or maintain. State how to tell whether that outcome was achieved. Take a case your criterion would accept, close to a limit if there is one. Vary what the criterion leaves open. Could the provider pass while the consumer still cannot proceed or lacks the assurance sought? Distinguish any proposed change from the terms in force.

Write a clause stating the promised outcome, the effective `ReferenceScheme` and `U.ClaimScope`, who or what is eligible, how access works when relevant and what would count as satisfying the promise. For a service measure, derive the unit, eligible population and period from the promise before selecting delivery records. To judge fulfilment distinguish testing the acceptance criterion from attributing delivery to particular Work (§8.1). Identify the evaluation Method, supporting evidence and A.10 relations separately. Use `U.Commitment` only for an actual duty bearer after the applicable constitutive rule and its required instituting basis obtain.

**What goes wrong if missed.** The word "service" starts naming provider, API, method, ticket, work, department, and promise at once. Teams then judge work against an implicit promise, treat access systems as obligations, or count performed work without knowing which promised outcome it was meant to satisfy.

**What this buys.** One consumer-facing promise-content episteme with explicit outcome and acceptance claims. Each neighboring claim keeps its named `EntityOfConcern` and direct relation, defined or tested by its own pattern.

**Not this pattern when.** If the current `EntityOfConcern` is an individual deontic relation, use `A.2.8`; if it is performed delivery Work, use `A.15.1`; if service or access wording hides its concrete subject or direct relation, start with A.6.P:4.11a. A bearer or access-providing arrangement is only one possible recovered reading; code or another episteme, Method, Work occurrence, participation, promise, permission, status, and direct relations keep their own readings. Use A.1 or A.1.SCR only when a separate repaired claim depends on that entity being a system. If source agreement or SLA wording combines several objects, use `A.6.C` to unpack them.

### A.2.3:1 - Problem frame

Across domains the word **service** is used for many different things: a server or **provider**, an **API**, a **procedure**, a **run**, a **department**, even a **product bundle**. Such polysemy is productive in everyday speech. In a normative model, the current claim must identify which referent is meant.

Here `U.PromiseContent` designates the consumer-facing promise. Resolve what a speaker means by *service* before using their claim (E.10 `L-SERV`, A.6.P §4.11a). A desk, what its staff promise and what they did for one caller can have different histories.

**Plain reading.** A promise content says what a consumer may rely on. A provider System can be classified under a local provider system-role kind. When a claim needs exact delivery Work, use A.13 to identify the System that did it. A.15.1 then admits the dated occurrence as Work from its Method, history, extent, and containing System, without relying on F.6.

If the current use also needs to say exactly under which assignment that Work was performed, F.6 checks the separate relation against the same assignment used by A.13. A `U.MethodDescription` describes the Method.

For `PromiseContentUse` establish which edition guided that delivery and when. A later evaluation against an edition cannot by itself establish that use. Work-participation, affected-referent, change, delivery, and acceptance relations state what happened.

A reader can determine that the declared predicate is satisfied from existing delivery facts. If the predicate requires an evaluation to have taken place, establish that performance as well. For a claim about a performed evaluation, its operation applies the declared rule and its result binding states the value. If another use needs a verdict episteme, use C.2.1 to identify it and A.15.PROD to state any applicable entity-identity-inception claim. Evidence relations support the relied-on assertions.

Use §6 to read a service diagram or agreement. Resolve the defining or constraining `ClaimGraph` where the conclusion depends on a particular rule edition. The pattern ID locates the rule.

### A.2.3:2 - Problem

Without a first-class `U.PromiseContent`, a project description tends to make five recurring category errors:

1. **Provider = Service.** Calling the provider **system** or team “the service” collapses that provider referent with the promise-content episteme.
2. **API = Service.** Treating an **interface or endpoint** as the service hides the promised consumer-side outcome and its acceptance criteria.
3. **Method or plan = promise content.** Treating a semantic method, a method-description episteme, or a work plan as the promise content hides the consumer-facing outcome and acceptance claims.
4. **Run = Service.** Logging **Work** as "a service" erases the promise-content episteme and acceptance specification needed for SLA reasoning.
5. **Business ontology lock-in.** Large domain schemes are imported wholesale, losing FPF universality and comparability across projects and domains.

### A.2.3:3 - Forces

| Force                                       | Tension                                                                                                       |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| **Consumer promise vs provider ability** | Promise content states the consumer-side outcome; capability states what the provider System can do under declared conditions. |
| **Specification vs execution** | Promise content remains an episteme; evaluate each predicate on the Work, referent, state at the agreed time or direct relation it actually requires. The evaluation operation's result binding and any verdict episteme remain distinct from those subject facts. |
| **Universality vs domain richness**         | One kernel meaning must cover IT, utilities, healthcare, public services—without absorbing domain taxonomies. |
| **Reviewable acceptance vs method choice** | Identify what the consumer can count on and how to establish delivery under the proposed or agreed terms. State the predicates and criteria for accepting the promised work, result or both. Where acceptance depends on measurement, name the characteristics, scales and target values. The provider selects a delivery Method within those constraints and any applicable commitments; an individual deontic duty enters only through an independently obtaining `U.Commitment`. |
| **Stability vs evolution** | Changing what is promised changes the promise-content episteme. Establish any succession between editions separately. Earlier work occurrences and evidence relations retain their own identities. |

### A.2.3:4 - Solution - Define `U.PromiseContent` as the promise-content episteme

**Definition (normative).**
A **`U.PromiseContent`** is an externally oriented promise-content episteme. Its claim content states a promised consumer-side outcome, any eligibility predicate, and acceptance criteria by which fulfilment is evaluated. Its optional `accessSpec` describes the access method. Interpretation is fixed by its effective `ReferenceScheme`; `U.ClaimScope` states where the claims hold.

`U.PromiseContent` is not a deontic commitment relation. One or more explicit `U.Commitment` occurrences under A.2.8 may have the promise content in their referents position; the promise-content episteme does not obligate an actor by itself.

In normative prose, the head phrase is **promise content**. **Service offering clause** and **service promise clause** are admissible Plain twins for that promise-content use; bare *service* does not identify a promise-content episteme.

Species-level identity follows C.2.1:

```text
PromiseContentIdentity = <
  content,
  resolve(promisedOutcomeSpecRef),
  effectiveReferenceScheme
>
```

`promisedOutcomeSpecRef` is a `U.EpistemeRef` field that designates the exact A.2.3:4.1.1 `OutcomeSpec` episteme about which the promise claims are made; that episteme is the exact EntityOfConcern of this PromiseContent episteme. The field is not `EntityOfConcernSlot`: that SlotKind names the participant meaning only inside the reusable C.2.1 constitution `RelationSignature`. `OutcomeSpec` is a specification-use episteme form, not a separately admitted U-kind. The exact `claimScope` qualifies where the promise-content claims hold and remains outside the identity tuple.

* **FPF kind:** `U.Episteme`.
* **Time stance:** the promise content can be authored before delivery; apply its outcome and acceptance predicates to the eligible unit at the specified time. For an individual case, use the state, Work facts and direct relations called for by its criteria. A period or population criterion calls for the eligible cases or service conditions it covers (§8.2). Evaluation work and the actual operation-result binding remain separate; when a verdict episteme is constituted, C.2.1 and A.15.PROD govern its identity and inception, while A.10 evidence relations support the relied-on assertions.
* **Orientation:** consumer-facing promise claims, not provider capability claims.
* **Publication boundary:** The selected promise-content `U.Episteme` may participate in an exact `EpistemePublicationRelation` for a declared audience and bounded use. `PublicationExpressionRelation` relates that selected edition, an independently identified expression, and the bounded-use declaration; `PublicationExpressionBearingRelation` relates an independently identified carrier to that expression. A selected reusable form constrains the expression through `PublicationFormConformanceRelation`; E.24.PUB's form-mediated expression and bearing claims require that same expression as witness when used together for availability.

  Promise-content identity follows the C.2.1 episteme identity rule; no publication-relation occurrence, expression, form, or carrier enters that rule.

#### A.2.3:4.1 - Promise-content schema

```text
U.PromiseContent : U.Episteme {
  content                  : NonemptyClaimContent,
  promisedOutcomeSpecRef   : U.EpistemeRef, resolving to OutcomeSpec,
  effectiveReferenceScheme: EpistemeInterpretationScheme,
  providerSystemRoleKindRef : U.KindRef,
  consumerSystemRoleKindRef?: U.KindRef,
  claimScope               : U.ClaimScope,
  accessSpec?              : U.MethodDescription,
  acceptanceSpec           : U.Episteme,
  unitOfDelivery?          : U.Episteme
}
```

* `content` is the complete interpreted promise content: promised-outcome, eligibility, and acceptance claims together with the optional `accessSpec` value when an access-method description is current. It satisfies `NonemptyClaimContent` under C.2.1:4.1.2; a graph representation or document supplies it only through a recoverable interpretation.
* `providerSystemRoleKindRef` and `consumerSystemRoleKindRef` are promise-content fields typed by the existing `U.KindRef`; each resolves to one exact local system-role kind. `accessSpec`, `acceptanceSpec`, and `unitOfDelivery` are episteme values carried by value in the claim graph; a publication or other declared representation may express them through `U.EpistemeRef` values that resolve to those same epistemes without changing their kinds. Changing one of these content values or resolved kind references changes `content` and therefore the promise-content identity.
* `promisedOutcomeSpecRef` resolves to the A.2.3:4.1.1 `OutcomeSpec` episteme.
* `effectiveReferenceScheme` is a C.2.1:4.1.2 `EpistemeInterpretationScheme` value whose rules and domains interpret this complete claim content and its references. Establish that it covers every acceptance criterion used; then apply the stated evaluation Method to the Work, states or relations the promise requires.
* `providerSystemRoleKindRef` and `consumerSystemRoleKindRef` identify local work-facing kinds, not particular providers or consumers. When an actual assignment is claimed, identify its occurrence and directly declared species under `U.SystemRoleAssignment`.
* `claimScope` is the exact `U.ClaimScope` over which the promise claims hold; it states the applicable operating conditions, populations, locales, and other admitted slices instead of leaving extent implicit.
* `accessSpec` describes the access Method for an eligible consumer. Actual requests follow the performer-and-Work conditions in §4.3; an access-point system remains separate.
* `acceptanceSpec` states the acceptance criteria and selects the exact evaluation Method. It cites a MethodDescription edition only when the acceptance claim depends on that episteme's claims. Evidence-admissibility conditions may be stated there; actual evidence-use relations remain separate.
* `unitOfDelivery` specifies the unit, selection and quantity rule when the accepted service is to be counted or measured.
* There is no generic `modelUseStructureRef` field. When an independently selected `BoundedModelUseStructure` changes one model-local receiving interpretation, the receiving assertion or use designates that structure separately; the structure neither identifies the promise content nor becomes an optional participant of `PromiseContentUse`. A structure-dependent relation species would require its own direct pattern, mandatory structure participant, stronger predicate, and occurrence-identity rule.
* An internal delivery method remains `U.Method`. An already identified episteme is a `U.MethodDescription` only when its exact `EntityOfConcern` resolves to that Method and at least one claim says how that Method is done. A promise-content or acceptance claim may cite that episteme for one named use; Method-selection work, performed work, and `PromiseContentUse` remain separately governed.

##### A.2.3:4.1.1 - OutcomeSpec - promised Work, a state at an agreed time, or both?

A promise can require Work, a state at an agreed time, or both. The required state may already hold. If the promise links it to particular Work, evaluate that connection as well. The promise-facing `OutcomeSpec` below specifies what to check. A.7 distinguishes this specification from an occurrence of Work, the referent and its state, the counting rule and the evidence.

`promisedOutcomeSpecRef` resolves to an independently identified specification-use episteme that says **what is promised**. `OutcomeSpec` is a specification-use episteme form, not a separately admitted U-kind.

```text
OutcomeSpec : U.Episteme ::= {
  mode: WorkOnly | ResultOnly | Composite,

  workSpec?: {
    methodConstraintRef?: U.MethodRef,            // resolves directly to an admitted U.Method
    methodDescriptionRef?: U.EpistemeRef,         // only when exact claims in one A.3.2-admitted edition are used
    workPredicateRef: U.EpistemeRef                // predicate on selected facts about delivery Work
  },

  resultSpec?: {
    entityOfConcernRef?: U.EntityRef,              // promised affected referent or its declared kind
    statePlaneRef?: StatePlaneRef,                 // where the post-condition is interpreted, when current
    postConditionRef: U.EpistemeRef                // predicate on the state required at the time specified in the promise
  }
}
```

The modes have these completeness requirements:

* `WorkOnly` requires `workSpec` and omits `resultSpec`;
* `ResultOnly` requires `resultSpec` and omits `workSpec`; and
* `Composite` requires both.

`workSpec` constrains selected facts about delivery Work. A Method constraint resolves directly to the Method; a separate MethodDescription reference is optional and edition-specific. `resultSpec` constrains the referent and the state required at the time specified in the promise. It can require a post-work state when the promise relates that state to Work. At fulfilment time, state any actual-change, production, delivery, acceptance, or receiving-use relation under its own predicate. An optional mathematical Delta expression remains a separate lens only when a named comparison uses it; no `U.Work.Delta` field or universal change record is required.

In ordinary agreement wording, *outcome* may designate an activity, a required state, or both. The intended mode determines what the agreement requires. A downstream bundling, invoicing or dispute claim cites the Work, entities, states, direct relations and evidence on which that claim depends.

**Who gets to choose, and until when?** A provider may promise to deliver any one of several acceptable results at its own discretion. If the recipient gets to choose, name the options, how and when the choice takes effect, and what is due for each choice or if none is made. If keeping the selection available is itself promised, describe in `resultSpec` what the recipient can still obtain and for how long. Express any separately promised preparation in `workSpec`. Establish the actual grant of permission under A.2.8.PER where it matters. To check whether the provider can keep that choice open, use A.2.2:3 and C.39:4.3.4. To establish whether it did, use F.12:4.

**Examples.** `Work for at least five minutes` is WorkOnly. `A hole at least one metre deep exists at the stated site` is ResultOnly. If a reliable existing survey establishes the required depth at the agreed site and time, it can settle that condition. A claim that a contractor dug the hole needs evidence of the contractor's work. `Cut and style the client's hair within twenty minutes, with the resulting hairstyle satisfying the evening-style condition` is Composite.

The head noun *outcome* is broad. When the passage means Work, the relevant entity or its required state, name that object directly. Counting is not part of OutcomeSpec; A.2.3:4.1.2 governs `unitOfDelivery`.

##### A.2.3:4.1.2 - Unit-of-delivery counting

Use `unitOfDelivery` when a receiving use needs a quantity of accepted service. It is a specification-use episteme in the promise content. The agreement determines what a unit is, which units qualify and when the criterion applies.

An ordinary rule may say: `Count one accepted delivery per appointment; rework under the same appointment does not add another unit.` When replay or measurement needs a structured representation, use only the fields that rule requires:

```text
UnitOfDeliverySpec : U.Episteme ::= {
  unitDesignator: U.NameToken,
  countingRule: {
    selectorRef: U.EpistemeRef,                   // selects accepted instances of the agreed unit under the applicable criterion
    quantityRuleRef: U.EpistemeRef,               // maps selected facts to the count or measured quantity
    aggregationRef?: U.EpistemeRef,
    dedupeKeyRef?: U.EpistemeRef,
    countingPolicyRef?: U.EpistemeRef,
    measurementMethodRef?: U.MethodRef,
    measurementMethodDescriptionRef?: U.EpistemeRef,
    evidenceAdmissibilityRef?: U.EpistemeRef
  }
}
```

For a count of performed deliveries, select Work occurrences whose delivery and acceptance predicates hold. For a count of eligible appointments, sites, recipients or intervals meeting a condition, identify those units and apply the agreement’s acceptance criterion to them. A state promised at a site can already hold when the period starts. Its acceptance requires evidence of that state at the agreed time or throughout the agreed interval. If work on a site was separately promised, establish that work too. For a cross-promise total or repeated observations of one unit, state when two records represent the same counted unit. If the agreement counts a measured quantity, apply its quantity and aggregation rules.

When the count depends on a measurement reading, identify the measurement Method and the specification values needed to interpret that reading. Cite a MethodDescription only when the calculation or interpretation uses claims in that edition. Retain the evidence-admissibility conditions, evidence epistemes and evidence-use relations required for reliance on the count.

When the agreed unit is a fulfilled delivery-work occurrence and `unitOfDelivery` is absent, the local default counts one per obtaining `PromiseContentFulfilmentRelation`. For another unit, use the agreement’s stated counting rule. A separately governed charging relation can consume the resulting quantity.

##### A.2.3:4.1.3 - Recommended `acceptanceSpec` mini-schema *(informative, non-kernel)*

Projects may express `acceptanceSpec` with the following small schema when downstream evaluation work requires replayable criteria and verdict semantics. Here `SC` denotes the promise-content episteme containing that acceptance specification:

```
AcceptanceSpec (recommended) ::= {
  targetOutcomeSpecRef?: U.EpistemeRef,          // resolves to OutcomeSpec; default is SC.promisedOutcomeSpecRef
  criterionRefs: [U.EpistemeRef],                // each resolves to one evaluation-criterion episteme
  evaluationMethodRef: U.MethodRef,               // resolves directly to the evaluation Method
  evaluationMethodDescriptionRef?: U.EpistemeRef, // only when exact claims in one A.3.2-admitted edition are used
  verdictScaleDescriptionRef: U.EpistemeRef,     // resolves to one declared scale description
  GammaTimePolicyRef?: U.EpistemeRef             // resolves to the policy selecting the evaluation window
}
```

* **`targetOutcomeSpecRef`** makes explicit *which* promised outcome is being judged; if omitted, it is the containing promise content’s `promisedOutcomeSpecRef`.
* **`criterionRefs`** resolve to evaluation-criterion epistemes. Apply each predicate to its subject under the targeted `OutcomeSpec`. For an individual case, test the required state at the agreed time and any promised Work under its own conditions. For a population or period, establish the agreed eligibility, time boundary and threshold or state over that interval. Records of requests, resources, service state or coverage may determine the answer even when there was no request or delivery. Direct evidence relations separately support the assertions.
* **`evaluationMethodRef`** resolves directly to the evaluation Method. **`evaluationMethodDescriptionRef`**, when present, cites one A.3.2-admitted episteme edition whose claims constrain or explain that Method; the description is neither the Method nor the evaluation Work.
* **`verdictScaleDescriptionRef`** resolves to one scale-description episteme governed by the characteristic and scale patterns. That description states the admitted verdict values and how non-delivery is represented. Informative examples include Boolean `pass/fail`, trichotomy `pass/partial/fail`, or named graded values, with non-delivery represented as `fail`, `N/A`, or `Inconclusive`; these values are examples, not defaults.
* **`GammaTimePolicyRef`** keeps temporal selection explicit and non-retroactive (F.10 and F.12): it resolves to the policy stating whether judgement is per work occurrence, reporting window, or another named temporal selection. Population and locale remain in `U.ClaimScope`; they are not temporal-policy values.

This mini-schema is a recommendation only: it does not admit another U-kind. An acceptance-specification episteme may contain these declared schema fields by value or refer to their values through the declared RefKinds.

#### A.2.3:4.2 - What `U.PromiseContent` is **not**

* **Not a provider:** identify the provider; when the current claim is its system-role assignment, use an assignment occurrence and its declared species under `U.SystemRoleAssignment`. The occurrence identifies the provider System and assigned local kind; the species defines those participant meanings and the assigned-kind domain.
* **Not an individual deontic commitment:** that is one obtaining `U.Commitment` under A.2.8 whose actual duty bearer, exact referents, constitutive rule, instituting basis, scope, and validity are established independently.
* **Not an access point or bearer:** addressable *service*, server, desk, endpoint, process, component, application, host, or cluster wording first goes to A.6.P:4.11a. Recover whether it denotes code or another episteme, a Method, a Work occurrence or ordinary run, a bearer or access-providing arrangement, or another directly governed object; apply A.1 or A.1.SCR only when a separate repaired claim depends on a recovered entity being a system.
* **Not a method or method description:** the semantic way of doing is `U.Method`; a recipe or other episteme describing that way is `U.MethodDescription`.
* **Not delivery work or its description:** performed delivery is `U.Work`; a ticket, case description, or incident description is a separately governed episteme about planned or performed work.
* **Not a work schedule:** use `U.WorkPlan` under A.15.2 when the content coordinates intended Work.
* **Not a capability:** capability is the provider System's ability to perform a work family or produce a result class under declared conditions to a stated performance criterion. Give attained bounds for a quantitative criterion. A.2.2 separates that proposition from its assertion, qualification and fit. Delivery may depend on several qualified ability claims about the provider or other holders.
* **Not its scope or use interval:** `U.ClaimScope` states where the promise claims hold, `U.WorkScope` states the work conditions covered by the provider's capability claim, and `PromiseUseIntervalSlot` states when one `PromiseContentUse` occurrence obtains. These are three different values.

#### A.2.3:4.3 - Promise content, delivery work, and evaluation work

* **Before delivery work:**
  The promise-content episteme declares its effective `ReferenceScheme`, named `U.ClaimScope`, promised outcome specification, access specification when current, and acceptance specification. A.2.2 states the provider System's qualified ability. A separate capability-fit predicate compares what the provider can do under the stated conditions with what the planned delivery requires. For a quantitative criterion compare attained bounds with the required thresholds, including any set by the chosen method description.

  Method-selection work may yield a C.11 `ChoiceResult`. A relied-on episteme is a `U.MethodDescription` only when it meets A.3.2 membership, and the promise-content or acceptance claim may cite it for the named use.

* **Run‑time:**
  For request or visit Work, establish who acted and for whom. Use A.13 to identify the acting System `S` and A.15.1 to establish the occurrence independently. For example, a dispatcher may request a repair on behalf of the customer entitled to it. If the claim is that the consumer made the request (`requestWork`) under `consumerRA`, check `performedUnderAssignment(requestWork, consumerRA)` under F.6. If a representative made it, check any attribution against that representative’s assignment. Establish any required authority to act for the consumer.

  For delivery, identify the System `S` that performed the work under examination (A.13) and establish `deliveryWork` independently under A.15.1. Establish which `U.Method` the delivery actually followed (`enactsMethod`). When attributing that Work to `providerRA`, use F.6 to check `performedUnderAssignment(deliveryWork, providerRA)` against the same assignment used by A.13, including the match of `S` to `providerRA.HolderSystemSlot`. If a provider engaged another party, check which contribution the promise requires of the provider itself. Trace how the other party’s work contributed to the delivery (B.1.5.EW).

  When the criterion requires a particular evaluation or the claim concerns how it was performed, use A.13 to identify the actual evaluator and A.15.1 to establish the dated occurrence. Check whether the evaluator used the Method selected by `acceptanceSpec`. Add F.6 only if the current use must also state under which assignment the evaluation was performed. Cite the optional MethodDescription only when the evaluation claim depends on that edition. The actual evaluation-operation application carries its argument bindings and result value. When another use needs a durable verdict episteme, C.2.1 governs that episteme and A.15.PROD governs any current identity-inception claim. For a quantity of accepted service, apply §4.1.2 to the unit named by the agreement.

  For a period or population judgement, start from its criterion. For example, if a staffed desk was promised throughout a shift with no requests, establish from the records whether the authorised desk and staff were actually available throughout the agreed hours. A complete record of zero requests establishes that request count. Readiness needs evidence about the service. For a response-rate threshold, use the eligible requests and the agreed treatment of an empty population (§8.2). A sufficient bound can settle the threshold. To accept all the service promised for the period, apply the other applicable conditions too. A verdict episteme can carry the resulting assertion. When an obtaining `U.Commitment` has this `U.PromiseContent` among its referents, the assertion concerns content also referred to by the obligation. The evaluation result, any verdict episteme and the commitment each keep their own identity.

  When a separate F.6 `performedUnderAssignment(W, RA)` claim is made, `W` is already admitted and `RA` is the same assignment used by A.13. F.6 compares that assignment's holder with the actual performer already identified through A.13 and used by A.15.1. A missing or failed F.6 check alone leaves independently admitted Work intact. If the same finding invalidates a premise consumed by A.13/A.15.1 admission, recheck that premise and its dependent conclusions under F.6:4.2.

> **Memory hook.** *Read the promise for what must be done or hold, for whom and when. Apply the agreed criterion to the unit, population or period it covers. A Method constrains possible work. For a claim about performance, establish which system did the work. An evaluation gives a result. A verdict episteme can state it and evidence can support that assertion.*

#### A.2.3:4.4 - Didactic card: Relations around one service-delivery evaluation

> **One delivery under review.** The diagram shows an evaluation of Work against the promise used for that delivery. Find the acceptance clause. What must hold, for whom and when? Follow only the relations needed to answer that question. Here the reviewer also needs attribution to a provider assignment. An agreement may instead require evidence of a state at a given time (§8.1).
```mermaid
flowchart LR
  SC["Promise content<br/>(U.PromiseContent episteme)"]
  C["Commitment<br/>(deontic relation, when current)"]
  RA["Provider system-role assignment<br/>(A.2.1 direct relation occurrence)"]
  W["Delivery work<br/>(U.Work occurrence)"]
  EV["Evidence epistemes<br/>(observations used as evidence)"]
  EW["Acceptance evaluation<br/>(U.Work occurrence)"]
  R["Result value of the evaluation application"]
  ER["Verdict episteme, when issued<br/>(U.Episteme stating the result)"]

  C -->|"refers to"| SC
  %% The actual duty-bearer position of the commitment is filled directly; no universal commitment-to-assignment relation is asserted.
  W -->|"PromiseContentUse during the established interval"| SC
  W -->|"performedUnderAssignment"| RA
  EW -->|"evaluates selected facts about"| W
  EW -->|"criteria from"| SC
  EW -->|"includes evaluation application with this result binding"| R
  ER -->|"states"| R
  EV -->|"A.10 evidence relation supports verdict assertion in"| ER
```
**How to read the arrows.** Establish use of the edition and performance under the assignment separately (§4.3). The evaluator may later compare the same delivery with another edition. That changes the comparison and leaves the original use intact. For a claim about the assignment, distinguish the holder, assigned kind and any other participants from what qualifies the assertion about them (its scope, slice, rule edition, window or operating conditions). Use §6 to identify them and the duty bearer.

An order in a method description, dates in a WorkPlan and dependencies in a TransformationFlowStructure answer different questions. Find the actual evaluation, its result and any verdict issued from the corresponding records. For a claim about when the verdict first came into existence use A.15.PROD.

**Litmus rule (addressability).**
If the current claim is about invocation, connection, visitation, restart, or scaling, first use A.6.P:4.11a to recover the process, deployed component, endpoint, application, host, cluster, desk, or other bearer. That cue establishes neither `U.System` nor a whole delivery-system boundary. Apply A.1 or A.1.SCR only when the repaired claim depends on systemhood; after recognition, call the entity a **service access point** or **service delivery system** only when that boundary claim is current. Otherwise keep the bearer and keep promise content separate.

### A.2.3:5 - Archetypal grounding (engineer‑manager friendly)

Use the three offers below to read the acceptance clause. Storage availability can concern a population of requests, air pressure is promised at a particular place, and the passport deadline concerns one eligible application.

**Worked-case premise.** `E.24.UK` has already admitted the public `U.System` kind. Every entity named as a system in the rows below independently satisfies the complete A.1 criterion, including acting eligibility. If that premise cannot be established, keep the entity without system membership and stop only the provider-assignment, access-point, delivery-system, or Work-attribution claim that depends on it; other direct claims may continue under their subject patterns.

| Domain | Promise-content episteme | Provider and consumer assignments | Access specification | Delivery work | Evidence and evaluation |
| --- | --- | --- | --- | --- | --- |
| Cloud storage | Store and retrieve blobs up to 5 TB under declared criteria—for example, 99.9% availability and 99.999999999% durability (eleven nines); these values illustrate targets and are not defaults. | `CloudStoragePlatformSystem` holds `StorageProviderSystemRole`; `BackupControllerSystem` holds `StorageConsumerSystemRole`, each through an A.2.1 assignment occurrence and its declared species. | `S3ApiDescription-vX`, a `U.MethodDescription`; the endpoint is a separate bearer, treated as a `U.System` under the worked-case premise. | Dated PUT, GET, replication, and integrity-check Work occurrences participating in `PromiseContentUse`. | Suppose availability means the share of eligible retrievals that succeed during the month. Then 9,990 successes out of 10,000 meet the 99.9% target. For the separate durability target, inspect the object-loss measure over its stated period and the basis for the claimed probability. |
| Manufacturing utility | Deliver compressed air at 8 bar in Zone B under stated pressure, flow, and purity criteria. | `CompressedAirPlantSystem` holds `UtilityProviderSystemRole`; `LineBSystem` holds `UtilityConsumerSystemRole`, each through an A.2.1 assignment occurrence and its declared species. | `ZoneBManifoldAccessDescription`, a `U.MethodDescription`; the manifold is a separate bearer, treated as a `U.System` under the worked-case premise. | Dated compression and delivery Work occurrences. | Check the pressure at the Zone B delivery point under the promised flow. If the available reading is taken at the compressor, establish the delivery-point pressure from a local reading or a warranted pressure-drop calculation. Apply the purity criterion to the air delivered there. |
| Public passport service | Issue an admissible passport within 20 days under declared defect and eligibility criteria—for example, a limit of 1% on passports with defects. | `IssuingAgencySystem` holds `PassportIssuerSystemRole`; `ApplicantPersonSystem` holds `PassportApplicantSystemRole`, each through an A.2.1 assignment occurrence and its declared species. | `PassportApplicationAccessDescription`, a `U.MethodDescription`; portal and service-desk bearers are access-point `U.System` values under the worked-case premise when that boundary claim obtains. | Dated application-handling and passport-issuance Work occurrences. | The dates of this eligible application and its issuance settle whether the agency issued this passport by the applicant’s deadline. For the period target divide the number of eligible passports issued with at least one qualifying defect by all eligible passports issued in the period. Count each once. If none were issued, apply the agreed empty-period rule. |

**Key takeaway.** To test the promise, first find what the consumer may rely on. An individual delivery, a state at a specified place and time, and a proportion of eligible requests call for different evidence. Start from the promised unit and include eligible cases with no recorded delivery (§8.2). A claim about who did the work or which edition guided it needs separate grounds. Assignment, `PromiseContentUse`, evaluation, evidence, acceptance and publication retain their own participants. Any evaluation performed is itself `U.Work`.

**Locality replay.** In the cloud-storage row, identify `CloudStoragePromiseContent-v3`, `CloudStorageOfferScheme-2026`, and `EligibleStorageAccounts-EU-2026Q3` as the exact promise-content edition, its effective scheme, and its `U.ClaimScope`. The delivery record ties this account's PUT to the v3 offer during the stated interval. Another subscription could use the same endpoint under the v2 offer. With that delivery link, `PromiseContentUse(PUT-2026-07-14-1042, CloudStoragePromiseContent-v3, Interval-PUT-1042)` ties one dated delivery-work occurrence to that edition.

Name a selected model-use structure only in a receiving assertion or use that is model-local. If another catalog scheme is consumed, add the exact obtaining F.9 Bridge, the separate claim that it suits this bounded use, and the A.10 evidence-provenance relation with `RelianceDisposition=pass`. Use B.3 only if a named assurance claim about this use is current.

### A.2.3:5.1 - Bias-Annotation

A.2.3 repairs the collapse of several service-related referents into one service label. A visible service name often denotes provider, access point, method, work, commitment, ticket, evidence, and promised outcome without saying which claim is current. A.2.3 governs the promise-content episteme. For neighboring claims that are current, use A.2.8 for commitment, A.2.1 for a provider's system-role assignment, A.3.2 for an access description admitted as `U.MethodDescription`, A.15.1 for delivery Work, A.10 for evidence relations, and the direct outcome and acceptance patterns for their respective relations.

In an agreement or SLA, an A.2.8 `U.Commitment` may have promise content in its referents position. An agreement publication, service catalog, API page, or offer publication may provide a physical or digital carrier whose actual state or realization yields an expression of selected `U.Episteme` values about the agreement, promise content, commitment, or fulfilment work. Identify the expression independently and any reusable form whose rules it follows. An exact `EpistemePublicationRelation` may make each selected episteme available to its declared audience for its bounded use. These commitments, epistemes, expressions, forms, publication occurrences, and carriers retain separate identities.

### A.2.3:6 - Mapping the common “service” picture to FPF (didactic bridge)

A common service diagram is a representation. What does the legend or construction rule make a line mean? For example, did the diagram join a delivery to the edition used to arrange it, or to an edition used only for a later assessment? For use in delivery, follow the applicable instruction to the actual performer, including any subcontractor (§4.3). Use the order, the performance history or other available evidence to establish which terms guided that work. Leave use open where the evidence does not settle it. Recover the represented systems, epistemes, work occurrences, and relation occurrences as follows:

* **Provider participation** -> when this mapping needs the provider's assignment, name its occurrence and declared species under `U.SystemRoleAssignment`. The occurrence supplies its holder System, assigned local kind, and any other participants; the species defines their meanings. For each selected delivery-work occurrence, follow the §4.3 route to identify the actual performer and admit the Work independently. Use F.6 for attribution to a particular assignment. If the check fails, apply §4.3 to see which grounds for identifying the performer and the Work still hold.
* **Acceptance criterion** -> an evaluation-criterion episteme in `U.PromiseContent.acceptanceSpec`; its target values, verdict scale, and `GammaTimePolicyRef` remain explicit. A `U.WorkPlan` is added only when planned delivery or evaluation work is current.
* **SLA obligation** -> one A.2.8 `U.Commitment` occurrence whose actual duty bearer is explicit and whose referents include the relevant `U.PromiseContent`; assert it only after the applicable constitutive rule and required instituting basis obtain. Use A.6.C when one SLA publication combines wording about commitment, promise content, evidence specification, and publication relations.
* **Published SLA terms** -> the selected `U.PromiseContent` / `U.Episteme`, the exact expression that expresses it for the bounded use, any selected reusable publication form whose rules that expression follows, the independently identified carrier bearing that expression, and the obtaining `EpistemePublicationRelation` occurrence that makes the selected edition available to the declared audience.

  When publication work also communicates or institutes a commitment, add the named A.2.9 speech-act and A.2.8 commitment relation occurrences; publication alone neither creates the commitment nor establishes fulfilment.
* **Operating conditions** -> the named `U.ClaimScope` under A.2.6. The acceptance specification may cite that scope; it does not replace it.
* **Promised subject** -> resolve `promisedOutcomeSpecRef` and follow the declared mode. Use `workSpec` for promised Work conditions and, when `resultSpec` is present, use its state predicate and any `entityOfConcernRef` to identify the referent and the condition that must hold for it at the agreed time. State only the direct delivery or acceptance relations required by the current claim.
* **Customer material—“ours versus theirs.”** -> If the current claim depends on who owns or has custody of data, an asset, or a case, name the exact obtaining system-role assignment when work-facing assignment matters, and name the ownership or custody relation with its actual participants when that is the claim. Neither relation substitutes for the other, and neither becomes a kernel-global property of `U.PromiseContent`.
* **Access** -> When required, `accessSpec : U.MethodDescription` describes how to request access for an eligible consumer (§7, CC‑A2.3‑5). For an actual request, use §4.3 to establish what the requester did. Recover the endpoint, desk, manifold, or other bearer through A.6.P:4.11a. Its label and addressability establish no `U.System` membership. Apply A.1 or A.1.SCR only when a current access-point, delivery-system, performer, or assignment claim depends on systemhood; otherwise keep the bearer claim separate.
* **One `PromiseContentUse` occurrence** -> identify the delivery Work, the promise-content edition and the interval of use (`PromiseUseIntervalSlot`, §8.1). A scheduled delivery can take place without a request. Where there was a request, distinguish the Work of making it from the Work of delivering. Apply §4.3 to each occurrence and to any claim about the assignment under which it was performed.

  If the claim depends on the requester following the particular description in `accessSpec`, establish that use. The A.15.1 `methodDescriptionRef` then resolves to that same `U.MethodDescription`. A request alone establishes no `PromiseContentUse` for a delivery.
* **Consumer-side changed entity or relation** -> recover the exact affected-referent and actual-transformation facts, plus any local entity-identity-inception, delivery, acceptance, or receiving-use claim that the current promise evaluation needs. If the changed entity is a holder system and its post-work state changes the truth of a qualified ability claim, use A.2.2 to restate that claim and reassess its support and currentness.
* **Service-enabled consumer-side capability or activity** -> If the question is about ability, identify the consumer holder and state its qualified ability, support and currentness under A.2.2. If the question is about activity, identify the consumer-side dated `U.Work` under A.15.1. If the claim also says that delivery changed the consumer or was used by that Work, state only the exact actual-change or receiving-use relation that currently obtains; otherwise keep the objects separate. Do not create another U-kind or a generic capability-use relation.

When a domain claim concerns catalog entries, exposure relations, charging relations, or entitlement relations, govern those entries, participants, and relations directly. Relate them to `U.PromiseContent` only through named relations; do not treat them as components of `U.PromiseContent` or replace their direct relations with a locally minted context relation.

### A.2.3:7 - Conformance Checklist (normative)

**CC‑A2.3‑0 (Prose head phrase).**
In normative prose, an instance of `U.PromiseContent` SHALL be referred to as a **promise content** (or **service offering clause** or **service promise clause**) and SHALL NOT be referenced by the bare head noun *service*. For the conditional L-SERV recovery rule, see CC-A2.3-10.

**CC‑A2.3‑1 (Type).**
`U.PromiseContent` **IS** a consumer-facing promise-content `U.Episteme`. One or more exact `EpistemePublicationRelation` occurrences may make the same selected promise-content edition available through separately identified expressions and carriers without changing its episteme identity. Identify reusable forms when their rules matter. No expression, publication form, or presentation carrier is the promise content. `U.PromiseContent` is not a `U.System`, `U.Method`, `U.MethodDescription`, `U.Work`, or `U.WorkPlan`.

**CC-A2.3-2 (Semantic locality).**
Every promise content names its effective `ReferenceScheme`, `promisedOutcomeSpecRef`, and exact `U.ClaimScope`. A selected `BoundedModelUseStructure` may be designated only by the receiving assertion or use when it changes one model-local interpretation; it is neither a promise-content field nor an optional participant or identity discriminator of `PromiseContentUse`.

**CC-A2.3-3 (System-role kinds stay distinct from holders and assignments).**
`providerSystemRoleKindRef` and, when present, `consumerSystemRoleKindRef` are promise-content fields typed by `U.KindRef` and resolve to local system-role kinds. When actual provider or consumer assignments are claimed, their species are declared under `U.SystemRoleAssignment`; a kind label or reference alone identifies neither a holder nor a performer.

**CC-A2.3-4 (Acceptance).**
`acceptanceSpec` **MUST** be present and **MUST** define what unit and eligible population the promise covers and how to judge the outcome as pass, fail or a declared grade against named criteria and target values. When the unit is a performed job, the criterion assesses that Work. A criterion about requests, recipients or a period also accounts for eligible cases for which no Work occurred. Any SLA deontics are represented through `U.Commitment`. The promise content **MUST** declare **Claim scope (G)** where operating conditions, populations, locales, or another claim extent matter. Every verdict cites an explicit **Gamma_time** window.

If the acceptance criteria mention measurable characteristics such as availability, latency, accuracy, cost, or safety, each characteristic MUST be introduced through C.16 with its scale, unit when applicable, and measurement specification under C.16:5.2. A relied-on measured verdict additionally names its supporting evidence and direct evidence relations. When a quality-family label hides several possible contributors, use C.25 to retain the one characteristic or structured bundle that the acceptance claim needs. If the reading depends on a particular measurement Method, identify that Method. Cite its `U.MethodDescription` only when the acceptance claim depends on that edition's claims. The characteristic is referenced by its exact identifier rather than by an unqualified KPI label.

**CC‑A2.3‑5 (Access).**
When the promised use relies on a request-facing access Method, `accessSpec` **MUST** identify the A.3.2-admitted `U.MethodDescription` that describes it. Separately recover the endpoint, desk, manifold, or other exact bearer through A.6.P:4.11a. Apply A.1 or A.1.SCR only when a current claim depends on that bearer being an access-point `U.System`; otherwise keep the bearer without the stronger claim. If no access-method description is current because access is ambient, `accessSpec` may be omitted. In either branch, keep an eligibility predicate in the promise content when eligibility is promised; when eligibility depends on a separately obtaining admission relation, identify that relation and use the pattern that defines or tests it.

**CC‑A2.3‑6 (Unit of delivery + counting rule).**
For a receiving use that counts or measures accepted service, derive the unit from the promise. Use the one-per-fulfilment default for a count of fulfilled delivery-work occurrences. For another unit or boundary, state the applicable `unitOfDelivery` rule, including how it treats rework or aggregation across promises. The resulting quantity may enter a separately governed charging relation.
The rule identifies the instances that count under the agreed criterion and how their quantities combine. Several visits to one eligible site can establish one accepted site or several performed visits, depending on the promise. The counting rule must distinguish those uses when their quantities differ.

**CC‑A2.3‑7 (No actuals on Promise Content).**
Resource and time actuals belong to the performed `U.Work` occurrence under A.15.1. An incident-log episteme may describe that occurrence and may separately participate in an evidence relation for a stated claim; neither the log nor its participation in that evidence relation fills a `U.PromiseContent` slot.

**CC-A2.3-8 (Provider capability stays separate).**
When delivery depends on provider ability, use the A.2.2 qualified ability claim about the provider System and the separate capability-fit predicate for the planned delivery work. Do not insert capability into promise-content identity or infer capability or fit from a system-role designation or assignment alone. Check any claim that the rule for that designation or appointment entails the relevant ability under the conditions of the job (A.2 §4.5).

**CC-A2.3-9 (Edition and promise-use interval).**
A change to `content`, the `OutcomeSpec` designated by `promisedOutcomeSpecRef`, or `effectiveReferenceScheme` identifies another promise-content episteme under C.2.1. To claim a successor edition, establish the historical link too. Each `PromiseContentUse` occurrence has one promise-content edition and one delivery-work occurrence as participants and `PromiseUseIntervalSlot` as its temporal qualifier; an untyped `version` or `timespan` entry fills none of those positions.

**CC‑A2.3‑10 (Lexical rule).**
Apply E.10 **L-SERV** and **A.6.P:4.11a** only when *service* or access-like wording occurs in a relied-on FPF claim, recommendation, decision, gate, assurance, publication, or reuse and hides the concrete subject, participant, predicate, kind, permission, Work occurrence, or next route. The author **MUST** name that hidden choice or stop the relied-on use; quoted, historical, illustrative, and harmless ordinary wording is outside this rule.

**CC‑A2.3‑11 (Promise clauses and the whole they belong to).**
A promise content clause is an episteme. Do **not** list it in a system’s PBS or SBS as a component of the system, including a system that provides access or delivery. To decide whether the clause is part of a larger episteme, apply that episteme’s rule for incorporating claims (A.1 §§4.3, 4.5). For hidden service referents, see CC-A2.3-10.

**CC-A2.3-12 (Plan, work, and evidence stay distinct).**
Planned-work windows and calendars are content of `U.WorkPlan` (A.15.2). Performed delivery belongs to `U.Work` (A.15.1). Exact affected referents, pre-work and post-work states, and direct actual-change, production, delivery, or acceptance relations remain separate. Evidence epistemes and evidence-use relations support assertions about those facts; they are not slots or parts of the Work occurrence.

**CC-A2.3-13 (Claim scope, work scope, and promise-use interval).**
The promise-content episteme names one exact `U.ClaimScope`; an intended maximal extent is stated as that scope rather than represented by omission. The qualified ability claim about the provider separately designates its `U.WorkScope`; this work-condition basis is distinct from the episteme's ClaimScope. `PromiseUseIntervalSlot` is the temporal qualifier of each `PromiseContentUse` occurrence.

The `ScopeCoverage` predicate is satisfied only when the selected context slice belongs to the claim scope. When membership depends on time, name an explicit `Gamma_time` selector and its membership boundary; retain every selector already declared in the slice even when this predicate does not inspect it. Neither temporal extent nor capability scope replaces claim scope.

**CC-A2.3-14 (Scheme and scope bridges).**
Cross-scheme reuse first names the exact obtaining F.9 Bridge occurrence. A separate current C.2.1 claim with affirmative polarity must say that this Bridge suits the named bounded promise-content use, in the stated direction, under the use-specific correspondence rule, and within the permitted-loss tolerance. Ordinary reliance requires the exact A.10 evidence-provenance relation with `RelianceDisposition=pass` for that use. Use B.3 only when a named assurance claim is current; its result supports, narrows, or blocks only that bounded assurance use. Cross-scope reuse separately names the mapped `U.ClaimScope` and its A.2.6 relations.

**CC-A2.3-15 (OutcomeSpec typing).**
`promisedOutcomeSpecRef` MUST be a `U.EpistemeRef` resolving to an A.2.3:4.1.1 `OutcomeSpec` specification-use episteme. It MUST NOT point at a concrete `U.Work` occurrence, affected or delivered entity, actual operation-result binding, verdict episteme, or downstream effect, and `OutcomeSpec` MUST NOT be written as an independently admitted `U.OutcomeSpec`.

**CC-A2.3-16 (OutcomeSpec is explicit and mode‑complete).**
`promisedOutcomeSpecRef` MUST be present and MUST reference an `OutcomeSpec` that declares `mode in {WorkOnly, ResultOnly, Composite}` and satisfies A.2.3:4.1.1 mode completeness:
* `WorkOnly` → `workSpec` present, `resultSpec` absent
* `ResultOnly` → `resultSpec` present, `workSpec` absent
* `Composite` → both `workSpec` and `resultSpec` present

**CC-A2.3-17 (OutcomeSpec predicates and delivery-work relations).**
To determine whether a `U.Work` occurrence participating in `PromiseContentUse` delivers the promised outcome, resolve `OS` as the A.2.3:4.1.1 `OutcomeSpec` from `SC.promisedOutcomeSpecRef` and test the following applicable conditions.

* If `OS.workSpec` is present, the selected facts about the work occurrence satisfy `OS.workSpec.workPredicateRef`; when `methodConstraintRef` is present, the enacted method is compatible with that constraint.
* If `OS.resultSpec` is present, the exact affected referent and state at the specified time, with any required link to the Work, satisfy `OS.resultSpec.postConditionRef` on its declared state plane. Any actual-change, production, delivery, acceptance, receiving-use, or optional mathematical Delta-lens claim remains separately governed.
* For reliance on a claim that these conditions hold, establish the A.10 evidence relations between each relied-on assertion and its supporting evidence epistemes.

Assert delivery only after these mode-specific conditions are established. Explicitly individuate `PromisedOutcomeDeliveryRelation` only when a downstream relation or claim must refer to its occurrence identity; otherwise retain the readable `deliversPromisedOutcome(W, OS)` assertion.

**CC-A2.3-18 (Acceptance evaluation supports rather than constitutes fulfilment).**
For an acceptance judgement, select the evidence for the unit, interval and condition the promise covers (§§4.3, 8.2). A claim about which Work delivered the result requires its Work facts and the stipulated states or relations. Acceptance of a state alone can need only evidence for that state at the agreed time (§8.1). A readiness or population judgement may be supported by service-state or coverage records. If the claim concerns a particular evaluation Work or the agreement requires one, use A.13 to identify its actual evaluator and A.15.1 to admit its occurrence. Check which Method was used against `acceptanceSpec`. Add F.6 for an exact assignment-bound attribution. Cite a MethodDescription when the claim depends on that edition.

The actual operation application carries its argument and result bindings. Any durable verdict episteme, any identity-inception claim, and evidence-use relations remain separate. Independently established A.10 evidence relations support reliance on the fulfilment assertion; they do not constitute fulfilment.

**CC-A2.3-19 (OutcomeSpec ↔ unitOfDelivery coherence).**
When `unitOfDelivery` is present, its `selectorRef` identifies the agreed units that satisfy `SC.promisedOutcomeSpecRef` and the applicable acceptance criterion. For performed deliveries it may select the Work occurrences in `FulfilmentWorkOccurrenceSlot` of obtaining `PromiseContentFulfilmentRelation` occurrences. For a state promised of an entity or throughout an interval, it selects qualifying entities or intervals on the stated grounds. A cross-promise aggregate using the same unit requires a `dedupeKeyRef` or a counting policy specifying when to count it again.

**CC-A2.3-20 (Unit of delivery is computable from the facts its criterion requires).**
If `unitOfDelivery` is present, it follows A.2.3:4.1.2. For a pure count, identify its selector, quantity rule and any deduplication boundary. When the count depends on a measurement reading, identify its Method and required specification values; cite a MethodDescription only when the calculation or interpretation uses claims in that edition. Retain the evidence-admissibility conditions, evidence epistemes and evidence-use relations required for reliance on the count.

### A.2.3:8 - Promise-content use, delivery, evaluation, and evidence

Keep `PromiseContentUse`, `PromisedOutcomeDeliveryRelation`, evaluation `U.Work`, the actual evaluation-operation application and result binding, any verdict episteme, and A.10 evidence relations separate. A direct relation may obtain even when the current episteme about it is unresolved; evidence supports the claim and does not become the relation.

#### A.2.3:8.1 - Core relations

**`PromiseContentUse : U.Relation`.** This direct use relation obtains between one delivery-work occurrence and one promise-content edition during one named promise-use interval; it makes no fulfilment claim.

```text
PromiseContentUse : U.Relation
  DeliveryWorkOccurrenceSlot: U.Work, U.EntityRef
  PromiseContentSlot: U.PromiseContent, U.EpistemeRef
  PromiseUseIntervalSlot: temporal interval, byValue
```

Its occurrence key is `<DeliveryWorkOccurrenceSlot, PromiseContentSlot, PromiseUseIntervalSlot>`.

**`PromisedOutcomeDeliveryRelation : U.Relation`.** This derived relation obtains between one delivery-work occurrence and the A.2.3:4.1.1 `OutcomeSpec` resolved from the `PromiseContentUse` occurrence in which that work participates, when the conditions below hold.

```text
PromisedOutcomeDeliveryRelation : U.Relation
  DeliveryWorkOccurrenceSlot: U.Work, U.EntityRef
  PromisedOutcomeSpecificationSlot: U.Episteme, U.EpistemeRef constrained to A.2.3:4.1.1 OutcomeSpec
```

The relation requires `PromiseContentUse` with this Work and an edition that resolves this `OutcomeSpec`. Apply the delivery test in CC-A2.3-17 for the selected mode and check both specifications in `Composite`. For `resultSpec` use the state at the promised time, including any required connection to that Work.

Its occurrence key is `<DeliveryWorkOccurrenceSlot, PromisedOutcomeSpecificationSlot>`. The readable predicate is `deliversPromisedOutcome(W, OS)`. An episteme may assert that this relation obtains and evidence may support the assertion; neither makes the underlying facts satisfy the specification.

**Acceptance evaluation result.** Apply the criterion to the required state, delivery, population or period (§8.2). For actual evaluation Work use §4.3 and CC-A2.3-18. The result belongs to the operation application. A verdict episteme may state it separately.

A.10's descriptive evidence-provenance account cites the relevant facts and records reliance for the bounded assertion use; a passing disposition requires the evidence demanded by that claim and its direct acceptance rule. The account and verdict do not make fulfilment obtain.

**`PromiseContentFulfilmentRelation : U.Relation`.** This derived relation obtains between one delivery-work occurrence and one promise-content edition when the conditions below hold.

```text
PromiseContentFulfilmentRelation : U.Relation
  FulfilmentWorkOccurrenceSlot: U.Work, U.EntityRef
  FulfilledPromiseContentSlot: U.PromiseContent, U.EpistemeRef
```

The semantic predicate for this relation is satisfied only when `PromiseContentUse` obtains for the same work and promise-content participants, `PromisedOutcomeDeliveryRelation` obtains for that work and the `OutcomeSpec` resolved from that promise content, and the acceptance predicate declared by `acceptanceSpec` is satisfied for the exact delivery-work facts, affected or delivered entities, state at the time specified, and any direct delivery or acceptance relation required by the criterion. `PromiseContentFulfilmentRelation` obtains for the declared participants when that semantic predicate is satisfied. Its occurrence key is `<FulfilmentWorkOccurrenceSlot, FulfilledPromiseContentSlot>`. The readable predicate is `fulfilsPromiseContent(W, SC)`.

A later evaluation may change the supported assertion about whether the relation obtains; it does not change relation identity. When satisfaction of any required predicate is unresolved, no positive fulfilment assertion is available for reliance.

Expose a relation-occurrence reference only when a downstream relation or claim needs that identity, such as a unit-of-delivery selector or a fulfilment measure. Otherwise use the readable predicate. For one `ResultOnly` promise, evidence establishing the required state for the specified referent and time can satisfy its acceptance criterion. Apply any additional acceptance conditions, including a new inspection if expressly required. Identifying Work becomes necessary when the claim concerns which Work fulfilled the promise or when the accepted terms require it. A period or population verdict may rely on these individual relations where the criterion counts them. It may instead be settled by a warranted tally, bound or service-state record. A positive readiness verdict during a shift without callers produces no individual `fulfilsPromiseContent(W, SC)` for a call.

> **Invariant:** `fulfilsPromiseContent(W, SC)` implies that `PromiseContentUse(W, SC, T)` obtains for some declared interval `T`, that `deliversPromisedOutcome(W, resolve(SC.promisedOutcomeSpecRef))` obtains, and that the acceptance criteria declared in `SC.acceptanceSpec` are satisfied. An exact evaluation-result episteme may support the corresponding assertion through independently established evidence-use relations cited in A.10's descriptive account; neither that episteme nor the account becomes a fulfilment-relation participant.
>
> **Counting rule:** Separate per-promise counts of performed deliveries may each use the one-per-fulfilment default. When combining quantities across promises, declare whether the same Work, site or other agreed unit contributes once or separately to the total. Use `dedupeKeyRef` or the counting-policy episteme to express that boundary.

#### A.2.3:8.2 - Promise-content delivery measures

Read the promise before choosing what to count. Does it cover each performed job, each eligible request or recipient, or provision throughout a period? Apply the eligibility rule and the promised time boundary to that unit. For a measure of performed jobs, let `W(SC, T)` be the delivery-work occurrences for which `PromiseContentUse` obtains with `SC` during interval `T`, and `W✓(SC, T)` its subset for which `PromiseContentFulfilmentRelation` obtains. For a measure of requests, identify the eligible requests, use the terms for each request to establish what was due and what counted by its deadline. Check the matches together where deliveries cannot be reused (§4.1.2). Keep requests without qualifying delivery in the population. One request can generate several jobs. A readiness promise can apply even during an interval without requests.

With incomplete records, trace where eligible requests or deliveries might have gone unrecorded. Check how requests were matched to deliveries. Vary missing cases and uncertain matches together within the available constraints. For each possible account recompute the number due and the number satisfied, or bound the rate. Apply the agreed rule to any possibility of an empty population. A bound that settles the agreed threshold can support that decision while the exact rate remains open.

For example, suppose the complete request register shows ten eligible requests due this week. The job register covers the same period and shows nine jobs, each for a different request. Eight met their deadlines, one was late and the tenth request received no work by its deadline. Eight of ten met the request promise. Eight of the nine performed jobs were timely. Choose the population that answers the consumer’s question.

**When the provider changes its admission check**, find the event that makes a response due. Does it occur before the check, on admission or later? If an attempted submission counts, trace it from the sender’s side through the check. If the promise covers only admitted requests, establish which were admitted and check any separate undertaking to keep access open. To evaluate a change using the records you can obtain, see F.12 §6.1.

* **Accepted units:** Compute `delivered(SC, T)` for the units and period selected under §4.1.2. With delivery Work as the unit and the default rule, `delivered(SC, T) = |W✓(SC, T)|`. Suppose instead that an agreement counts each of three rooms available at 18:00. If two were available and the third was closed, the count is two, even on a day with no delivery Work. Two observations of one room still establish one room under this rule.
* **Nonfulfilment among performed jobs:** for nonempty `W(SC,T)`, `rejectRate(SC, T) = 1 − |W✓(SC,T)| / |W(SC,T)|` for a binary criterion when both counts are known. If `partial` is possible, state how it counts. For a job without a recorded judgment apply the criterion to the available facts (§4.3). Leave its outcome open if they do not settle it. A complete tally may still establish the aggregate. When `W(SC,T)` is empty, declare a reporting rule before returning a value; this formula has a zero denominator.
* **Lead time:** Define the time for one request separately from the rule for combining times. Under the promise, which events start and stop the clock? Match them for the same eligible job or request. Waiting before work begins can count towards request-to-completion time. When the record lacks a completion time, check separately whether the request is still open, whether it has already missed the deadline and which facts the records leave unknown. Apply the agreed treatment of each before taking the specified mean or percentile. For an upper limit on the time at ascending rank k, at least k eligible times must meet that limit ([F.12 §7.2](../12-part-f---the-unification-suite-concept-sets-sensecells-and-system-role/18-f-12-evaluate-promise-fulfilment-from-work-evidence.md#f1272---latency-percentile)).
* **Availability and uptime claims:** select one declared characteristic instead of treating the labels as synonyms. Use observations that cover the required hours and service conditions, applying the C.16 measurement template, `Gamma_time` policy and relevant evidence relations. Work records contribute when they establish a fact the measure uses. Identify any measurement Method that changes the interpretation; cite a `U.MethodDescription` only when this claim uses that edition's claims.
* **Cost to serve:** Identify the work the cost question covers (A.15.1). For the cost attributable to fulfilled jobs, start with `W✓`. Which preparations or resources did those jobs share with one another or with other jobs? Trace the charges to the uses they cover. Count a common charge once in the total and apply the agreed allocation for any share you report. If no split is settled, give the joint amount and leave the shares open. Combine each resource on its own accounting basis ([B.1.6 §5](../08-part-b---trans-disciplinary-reasoning-cluster/10-b-1-6---work-resource-aggregation.md#b165---aggregation-rules), `Γ_work`). Include failed attempts and standby work where the operating cost calls for them.

Support each measurement-result claim with the records that cover its unit and period, its C.16 measurement template and the relevant A.10 evidence relations. Work records give resource and time actuals for the Work performed. Request records or grounds for service availability may supply facts that those work records cannot establish. Make the measurement Method explicit where it affects interpretation and cite a `U.MethodDescription` when the result depends on that edition’s claims.

Aggregation across time uses the `Gamma_time` policy referenced by the named C.16 measurement template or acceptance specification; an unqualified KPI label does not select that policy.

When a measure needs a B.1.4 temporal-phase aggregation of one carrier, recover the selected policy—for example, union of covered intervals or their convex hull—together with carrier identity, time window, the coverage and overlap conditions consumed by that policy, and admissible use. An adequate ordinary account can state the result; use a separate `ContextTemporalAggregation@Context` record when the receiving use needs it. If those one-carrier conditions do not hold, this example is inapplicable; state the aggregation required and apply its defining rule. If two intervals leave a gap, the hull includes that gap and the union does not. Does the promise concern elapsed time between extremes or actual time covered? Check the applicable rule. Union and convex hull are policy choices, not defaults; `Gamma_time` does not select either by itself.

### A.2.3:9 - Common misclassification repairs

* **A microservice label is being used for the whole service claim.** Use A.6.P:4.11a to recover whether the source word denotes service-provision Work, a Method, PromiseContent, provider participation, or a deployed process, component, endpoint, application, host, or cluster. Apply A.1 or A.1.SCR only when a repaired bearer claim depends on systemhood. Deployment and the label establish neither membership nor a delivery-system or access-point boundary; the consumer-facing outcome and acceptance claims remain in `U.PromiseContent`.
* **An API label is being used for the whole service claim.** If the referent is an interface specification, use the episteme and `U.MethodDescription` only when A.3.2 admits it. If it is an addressable endpoint, recover that bearer through A.6.P:4.11a and apply A.1 or A.1.SCR only when a current claim depends on systemhood. Neither the API label nor addressability establishes membership, and neither referent is the promise-content episteme.
* **A process or procedure label is being used for the whole service claim.** Recover the semantic way of doing as `U.Method`, its description as `U.MethodDescription`, planned work as `U.WorkPlan`, and performed occurrences as `U.Work`. Keep the promised outcome and acceptance claims in `U.PromiseContent`.
* **A ticket or case record is being used for the whole service claim.** Recover its claim-bearing content as a ticket or case-description `U.Episteme`; keep the particular expression, any selected reusable publication form, and its physical or digital carrier separate. Relate that episteme to the named `U.WorkPlan` or `U.Work` occurrence it describes.
* **Cost or elapsed time is attached to the promise content.** Keep resource and time actuals on the performed `U.Work` occurrence. Derive a measure over work occurrences participating in `PromiseContentUse` only through its declared characteristic, C.16 measurement template, named A.10 evidence relations, aggregation rule, and `Gamma_time` policy. Name the measurement Method when it affects interpretation; cite its `U.MethodDescription` only when this measurement claim depends on that edition's claims.
* **Promise content is placed in a product or system breakdown.** Keep the promise content as an episteme. The access and delivery systems may have parts and selected structures under A.22 and C.30; the promise-content episteme is not one of those parts.
* **A provider’s name is stored as the provider system-role kind.** Identify the local provider system-role kind through `providerSystemRoleKindRef`. When an actual provider assignment is claimed, identify the holder, which could be an individual, a deployed service or a provider organization, establish its A.1 System membership, and name one occurrence of a directly declared `U.SystemRoleAssignment` species with its explicit interval. A.2.1 requires an admitted holder `U.System`; describing the promise alone does not require creating an assignment.

### A.2.3:10 - Existing promise-description repair applications

1. **Name the promises.** Identify the consumer-facing promises needed by the project. Represent each as `U.PromiseContent` with effective reference scheme, promised outcome specification, acceptance specification, and claim scope, plus access specification and unit of delivery when current.
2. **Separate provider from promise content.** Recover each provider, access point, or delivery bearer through A.6.P:4.11a. Apply A.1 or A.1.SCR only where a provider-assignment, access-point, delivery-system, performer, or other claim depends on systemhood. When an assignment is claimed, name its A.2.1 occurrence and declared species, with the provider System as holder.
3. **Relate the promise to the evidence.** For a state alone, apply the acceptance criteria to evidence of the state at the promised time. Check for any separately required inspection (§8.1). For delivery by particular Work establish which edition it used and when (`PromiseContentUse`). A later comparison with another edition has its own grounds. For `PromisedOutcomeDeliveryRelation` apply CC-A2.3-17 to the resolved `OutcomeSpec`. For `PromiseContentFulfilmentRelation` also check the acceptance criteria (§8.1).

   Identify an evaluation-operation result binding when the governing rule or the assertion relies on that application. Identify any verdict episteme relied on, the evidence supporting the claim and its A.10 evidence relations separately.
4. **Define evaluation characteristics.** Read the acceptance clause to determine the promised unit, eligibility, reporting period and required outcome. Choose a measure in §8.2 only for that question. For a promise to answer every eligible request, include requests without a delivery and respect their deadlines. The proportion of successful performed jobs answers a different question. For each characteristic, name its scale, unit where applicable, C.16 measurement template, `Gamma_time` policy and formula. Identify the evidence for a measured verdict, and the measurement Method or its description edition where interpretation depends on it.
5. **Bridge domain schemes.** If a domain ontology distinguishes business, technical, or internal service kinds and relations, retain its reference scheme and name the exact obtaining F.9 Bridge for each selected sense and FPF counterpart. Add the separate C.2.1 claim that the Bridge suits the named use, then require the A.10 evidence-provenance relation with `RelianceDisposition=pass`. Use B.3 only for a named assurance claim. Keep `PromiseContentUse`, Work, delivery, fulfilment, result, evidence, assurance, and publication separate.
6. **Tidy relied-on language.** Apply **L-SERV** and **A.6.P:4.11a** only when *service* or access-like wording hides a concrete subject, participant, predicate, kind, permission, Work occurrence, or next route in the current relied-on use. State what the wording denotes and use the pattern that defines or constrains that claim, or stop the use; use A.1 or A.1.SCR only when a recovered bearer claim depends on systemhood. Reserve `U.PromiseContent` for the consumer-facing promise content, and leave clear, quoted, historical, illustrative, and harmless ordinary wording outside this step.

### A.2.3:10.1 - Consequences

| Consequence | Benefit | Cost or boundary |
| --- | --- | --- |
| Promise content becomes explicit | Evaluation work can apply the criteria to the required Work, the relevant entity and its state at the agreed time, or a direct relation such as delivery or acceptance. | The promise-content declaration and its direct relations must keep provider, access point, method, ticket or case-description episteme, work occurrence, operation-result binding, evidence episteme, evidence relation, and evaluation-result episteme distinct. |
| Commitments stay distinct | A promise-content clause can be referred to from `U.Commitment`. | An individual duty still needs the A.2.8 direct predicate, actual duty bearer, exact constitutive rule, required instituting basis, and any current A.2.9 speech-act Work. |
| Promise use and evaluation become replayable | `PromiseContentUse` obtains between the work occurrence and promise-content edition during the promise-use interval; delivery and fulfilment remain separate derived relations. | A downstream fulfilment assertion retains the Work, delivery and affected-subject facts required by the predicate, the evaluation Method and the evidence for the assertion. Retain the selected Delta expression, an evaluation-operation result binding, a particular MethodDescription edition or a verdict episteme when the assertion relies on it. A dashboard can present the relevant evidence when its contents establish the required facts. |

### A.2.3:10.2 - Rationale

Everyday "service" language is useful because one label can denote promise content, provider systems, access points, commitments, methods, work occurrences, and evidence epistemes. When those claims guide evaluation or work, FPF distinguishes the referents and states their direct relations. `U.PromiseContent` gives the promised-outcome side one stable episteme, A.6.P:4.11a recovers the referent intended by the service wording, and each named direct relation remains governed by its direct pattern.

The pattern keeps promise content in the episteme family because it is a clause or description whose outcome and acceptance predicates state what must be done or hold for the promised unit, population or period. A fulfilment assertion and the evidence relations supporting it remain distinct from those referents and from the world-side relations whose obtaining the assertion describes. The referents position of an A.2.8 commitment relation may contain it, an A.2.9 speech-act occurrence may communicate or institute that commitment, and A.6.C may unpack agreement or SLA wording carried by a publication, while gate and policy relations remain separate.

### A.2.3:10.3 - SoTA-Echoing

The question is how to specify a reusable consumer-facing promise precisely enough to evaluate its fulfilment while keeping actual obligations and performance claims recoverable. A.2.3 selects a promise-content episteme containing the outcome and acceptance specifications. Actual commitment, delivery, measurement and verdict claims use their respective direct patterns. This is an FPF construction for that bounded question; its grounds come from distinct operational and ontological contributions.

Google’s *Site Reliability Engineering* (2016, chapter 4, “Service Level Terminology”) distinguishes a service-level indicator, its target, and an agreement with consequences for meeting or missing that target. The *Site Reliability Workbook* (2018, chapter 2, “What to Measure: Using SLIs”) further separates the user-relevant SLI specification from its measurement implementation: several implementations can assess the same specification with different coverage, accuracy and cost. A.2.3 adapts these distinctions when constructing acceptance criteria and selecting evaluation methods. The observed value, target and consequence remain separate claims. [Service Level Objectives](https://sre.google/sre-book/service-level-objectives/); [Implementing SLOs](https://sre.google/workbook/implementing-slos/).

A fuller alternative organizes the service account around commitments throughout offering, negotiation and delivery. The historical UFO-S treatment explicitly distinguishes offering and agreement descriptions from the relations they describe and from delivery actions (Nardi et al., 2015, §§4.1–4.3). The later Service Contract Ontology account likewise distinguishes an agreement description from the agreement relation (Griffo et al., 2023, §2.2). This approach supplies a richer account when the receiving question concerns agreement formation or change. For authoring one reusable clause, A.2.3 retains the narrower content object and connects it to separately established commitments through A.2.8. [UFO-S](https://ris.utwente.nl/ws/files/6413537/1-s2.0-S0306437915000228-main.pdf); [Modeling the dynamics of contractual relations](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2023.1042319/full).

Cloud storage makes the distinction consequential. Amazon’s S3 technical documentation states an annual durability design claim, while its SLA dated 28 November 2023 defines monthly availability using five-minute error rates, with account and storage-class scope, exclusions and credit conditions. These statements supply different criteria and grounds. A month of successful requests does not by itself establish the annual durability design claim. Likewise, a fulfilment judgement and eligibility for a service credit answer different questions. [S3 data protection](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DataDurability.html); [S3 SLA, “Service Commitment”, “Credit Request and Payment Procedures” and “Definitions”](https://aws.amazon.com/s3/sla/).

In §5, the illustrative percentages therefore require their own declared characteristics, populations, windows and evaluation methods. C.16 supplies the measurement interpretation; A.10 carries the claim-specific grounds. If the promise concerns end-to-end retrieval but observations cover only requests reaching the backend, retain that coverage limitation when judging fulfilment.

If an actual obligation is claimed, establish its bearer and instituting basis under A.2.8. The cost of this separation is establishing those connections when the receiving use needs them. Revisit the source-based criteria when governing terms, measurement coverage or the intended use changes; a task whose primary result is agreement formation, amendment or remedy requires the corresponding fuller account.


### A.2.3:11 - Relations

* **Builds on:**
  * C.2.1 `U.Episteme` identity and reference scheme;
  * A.2 for local system-role kinds;
  * A.2.1 for directly declared `U.SystemRoleAssignment` species and occurrences;
  * A.2.2 qualified holder capability;
  * A.2.6 `U.ClaimScope` and `U.WorkScope`.

  A.1.1 is used only when an independently selected `BoundedModelUseStructure` changes one named receiving assertion or work use; the structure is not a promise-content constituent or generic relation participant.
* **Coordinates with:**
  * A.3.1 `U.Method`;
  * A.3.2 `U.MethodDescription`;
  * A.15.1 `U.Work`;
  * A.6.1 for actual operation application and result binding;
  * A.15.PROD for current entity-identity-inception claims;
  * A.15.2 `U.WorkPlan`;
  * direct affected-subject, delivery, acceptance, and evaluation patterns;
  * A.10 for evidence relations and ordinary bounded reliance;
  * B.3 only when a named assurance claim is current;
  * A.2.8 for commitment;
  * A.2.9 for speech act;
  * A.6.P:4.11a for service-wording restoration;
  * F.9 for exact cross-scheme Bridge occurrences;
  * C.2.1 for the separate bounded-use suitability claim;
  * A.7 plus the direct publication pattern when specification use or publication is current.
* **Constrained by lexical rules:** **E.10 L‑SERV** (service disambiguation); also **L‑FUNC**, **L‑PROC**, **L‑SCHED**, **L‑ACT**.
* **Informs:** reporting and assurance patterns for measures over work occurrences participating in `PromiseContentUse`, plus directly governed catalog entries, exposure relations, charging relations, and entitlement relations when those claims are current.

### A.2.3:12 - Didactic quick distinctions

Use §4.2 to distinguish promise content from neighboring objects, §4.3 for delivery and evaluation, and §8.1 for the relations needed by fulfilment claims. For a result over a period or population, use §8.2 to find what to count and what the records could omit. The worked cases in §5 show those distinctions across domains.

### A.2.3:End
