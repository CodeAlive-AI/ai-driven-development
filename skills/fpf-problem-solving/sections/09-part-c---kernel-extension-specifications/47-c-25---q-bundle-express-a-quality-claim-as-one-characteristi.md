## C.25 - Q-Bundle: Express a Quality Claim as One Characteristic or a Structured Bundle

> **Type:** Definitional (D)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain-name.** Quality-bundle normal form.

**Builds on.**

- `C.2.1` for the enclosing quality-claim episteme;
- `A.2.6` for scope algebra;
- `A.6.1` for operation-declaration references when current;
- `C.16` / `A.18` for Characteristic and Scale legality.

**Coordinates with.**

- `C.17-C.19` for quality-related measurement families;
- `C.16.P` when characteristic/scale/score wording is not yet recoverable;
- `A.15` to distinguish the Method, WorkPlan and performed Work, and `A.21` for a decision at a gate;
- `C.16.Q` for quality/evaluative-characterization wording before the endpoint is one explicit characteristic, Q-Bundle-shaped claim content, objective, or another governing pattern.

**Use this pattern when** an engineering quality such as availability, resilience, security or maintainability may depend on several contributors that a reader must distinguish.

**First useful move.** What do you need to establish about which system or other subject? Hold a proposed characteristic’s value fixed. What could still change the answer or its required grounds? If one Characteristic on one declared Scale settles the question, state it and stop. If several contributors must hold together, express their connection in one Q-Bundle.

**First result.** Write one readable quality claim about one exact bearer and include only the contributors needed to establish it, explain it or act on it. Ordinary prose can express that structure; no separate template is required. Before dropping several contributors, check what the proposed shorter account still tells its reader (§13).

**Nearest non-use.** Stay with the direct Characteristic pattern when one measure and Scale carry the claim. Use the direct scope, measurement, evidence, assurance, gate, publication, viability-envelope, or temporal pattern when that neighboring question—not quality-family decomposition—is the current work.

### C.25:1 - Problem frame

Start with the quality claim about the subject as a whole. Which properties must hold together, on what occasion and by what rule? Two providers can each meet a target and still fail to supply the combination a receiving service needs.

### C.25:2 - Problem

A family name such as *resilience* can hide a measurement, a scope of application, a required mechanism and the status of its evidence. The reader needs to know which can fail separately and which combination carries the claim. Use C.16.Q to clarify the quality in question and C.16.P to resolve ambiguous measurement terms.

### C.25:3 - Forces

| Force | Tension |
|---|---|
| **Simplicity vs category distinctions** | Authors want one convenient quality label; the framework must still keep CHR, USM, mechanism, status values, and status-use relations distinct. |
| **Comparability vs local applicability** | Measures should compare legally across contexts, while scope remains context-local and set-valued. |
| **Thin ontology vs practical authoring** | The pattern should regularize quality authoring without creating a new heavy kernel family for every `-ility`. |
| **Endpoint clarity vs expressive breadth** | Some quality terms are one characteristic; others are bundles. The endpoint rule must cover both without ambiguity. |

### C.25:4 - Solution - Q-Bundle normal form

**Fix the bearer, the use and what counts as success.** Follow the result from a component to the operation using it. If the question changes from a property of the tool to what the service achieves with it, formulate that second claim about the service.

#### C.25:4.1 - Endpoint split

**Could the same reading mean success in one admissible case and failure in another?** Hold fixed everything the recipient will still know. Vary the rest together, respecting dependencies ([§13](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c2513---decision-test-single-characteristic-or-bundle)). Use the **single-characteristic branch** if one `U.Characteristic` on its declared Scale, under the CHR laws, settles the question. Its claim is one `C.2.1` episteme about the bearer.

What did the reading leave open? If the uncertainty concerns the value of that one characteristic, [check the measurement](27-c-16---measurement-metrics-characterization.md#c16531---construct-the-measurement-relation). If the claim needs several contributors together, retain each with its own role, even when their measures use the same scale. State how to combine them. Express this **Q-Bundle** within the ClaimGraph of one `C.2.1` episteme.

#### C.25:4.2 - Q-Bundle shape and identity boundary

The full escalation form is:

`Q-Bundle := <Name, QualityBearer, ClaimScope?, WorkScope?, Measures[CHR]?, QualificationWindow?, Mechanisms?, Status?, Evidence?>`

`Q-Bundle` names a C.25-local record-shaped portion of one episteme's claim content. It is not a new Kernel kind, an independently identified world object, or a second identity beside the enclosing episteme. That episteme supplies the claim content, one independently identified `QualityBearer` as its EntityOfConcern, and the effective reference scheme under which the quality claim is read.

The `?` marks an optional slot. Omit it only if the other information retained suffices for the claim and its intended use. Recheck after each omission (§13). Use only the slots you need.

Changing any bundle content that changes the quality claim changes the ClaimGraph and therefore identifies another episteme under `C.2.1`. A changed layout, form, publication occurrence, or carrier can leave that episteme unchanged.

A gate, publication, proxy, comparison, or roll-up cites the exact episteme or one exact `C.2.1 ClaimAddress`, meaning the exact edition plus an intrinsic claim identity declared by that edition's ClaimGraph. Later `ClaimAddress` uses in C.25 mean that same value; a field list or raw record reference is not enough.

#### C.25:4.3 - Field meanings

- **Name.** The engineering quality family label. It need not identify a particular claim.
- **QualityBearer.** The one independently identified EntityOfConcern of the enclosing claim episteme. It may be a `U.System`, `U.PromiseContent`, `U.Episteme`, or another entity under its direct identity pattern. When selected organization is the subject, use one `A.22` `U.Structure` with exact constituents, selected obtaining relations, applied constraints, and one selection-use frame. A list of local system-role kinds and assignment occurrences does not by itself identify a bearer.
- **ClaimScope / WorkScope.** USM sets over `U.ContextSlice` describing where the claim holds or where the capability's deliverability claim may be evaluated. These are **set-valued scope objects**, not characteristics.
- **Measures[CHR].** One or more admissible CHR characteristics, each bound to one declared scale. Include them whenever the claim involves measurement. If it depends solely on a mechanism and a status, state how they must hold together.
- **QualificationWindow.** The temporal policy under which the quality claim is judged.
- **Mechanisms / Status.** References to realizations of operation families declared in `U.Mechanism` epistemes, control presences, certification states, or other named gating prerequisites. They are not measurements.
- **Evidence.** Anchors that justify the measures, mechanisms, or scope claims.

#### C.25:4.4 - Guard reading

**What would count as passing?** For an intended quality in use, state the conditions and expected result [as a test](../../dpfs/engineering-dpf-suite/syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse241---start-with-one-decision-changing-use-situation). For each measured contribution give the operation that obtains the value and the rule for judging it. For architecture, [construct the fitness function](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution). Check coverage of the intended use and any required mechanism or status separately. Apply the agreed rule, including any permitted substitution or trade-off. If it ranks some results only partially, keep incomparable results distinct from ties.

**Where must conditions coincide?** What counts as one success? Find which contributions must serve the same task and which conditions must hold on a single result. If the rule designates a result, test that result. If any one reply may serve, apply all the conditions for a qualifying reply to each candidate in turn. Count a request with at least one qualifying reply once. Where different contributions are required, check each on its own terms and establish how they work together on that occasion.

Separate totals can settle separate targets. For a joint target, could the failures fall on different requests? [Bound the number affected](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c25193---roll-up-caution) before asking for matched records ([§5](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c255---archetypal-grounding)).

Measurements taken at different times can suffice if the properties persisted to the relevant occasion. Simultaneous readings can concern different versions. Check what the observations establish about the same subject in the required interval.

For a guarantee before work begins, [find one arrangement](131-c-40-jf---qualify-dependencies-and-joint-reachability.md#c40jf43---test-the-combination-not-just-its-ingredients) that supplies the combination under the conditions promised. Could one test prevent another, or leave too little to use the result? [Check the order and what each step leaves available](46-c-24---plan-tool-or-service-calls-for-a-fixed-action.md#c2441---owned-planning-operations) ([§5](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c255---archetypal-grounding)).

### C.25:5 - Archetypal Grounding

**Minimal availability case.**

Under `ServiceQualityScheme-v4`, the claim says: *CheckoutAPI maintained at least 99.9% availability for customer-facing request handling over the rolling 30-day window.* Its exact bearer is the independently identified `CheckoutAPI` System. In this example the receiving use separately checks coverage of customer-facing requests and the rolling-window qualification as well as the ratio.

Its Q-Bundle has `Name: Availability`, `QualityBearer: CheckoutAPI`, `ClaimScope: customer-facing request handling`, `Measures: AvailabilityRatio[%] >= 99.9`, and `QualificationWindow: rolling 30 days`. The other slots do no work in this claim.

If evidence reliance, a failover prerequisite, or a gate later becomes current, add only the direct relation or slot that question needs. If the receiving question instead asks only for AvailabilityRatio under an already fixed scope and measurement window, the single-Characteristic branch is sufficient. A latency percentile over a fixed window can likewise settle a promise about that percentile ([§13.1](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c25131---use-one-ucharacteristic-when)).

**What did we count?** Suppose CheckoutAPI must also give at least 99 of 100 requests a reply both prompt and current. Each has one designated reply. One arrived late and one was stale. Of 200 checks, 198 passed. If both failures concerned one reply, 99 replies qualified. If they concerned two, 98 qualified. Both runs have a 99% pass rate across checks. For this decision ask whether the late reply was stale ([§4.4](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c2544---guard-reading), [§19.3](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c25193---roll-up-caution)).

Change the test route. Only the 99 prompt replies reach the freshness test. One fails it. Exactly 98 pass both. Change the service instead. If every request gets a quick stale reply and a late fresh one, every request has a prompt reply and every request has a fresh reply. None has both in the same reply. If the agreement accepts any two of promptness, freshness and a valid signature, a quick signed reply can qualify even when stale. One check passed on each of two different replies still cannot qualify either one.

Suppose instead that CheckoutAPI must acknowledge receipt promptly and later deliver an up-to-date total. A prompt acknowledgement and a later up-to-date total can now suffice. Check that both belong to the same checkout. A second customer’s total cannot complete the first customer’s transaction ([§4.4](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c2544---guard-reading)).

**Can the next operation still run?** Two diagnostic calls give equivalent answers. One needs eight blocks and retains one, the other needs five and retains four. For a one-block repair they need eight and five blocks overall. For a five-block repair they need eight and nine. By [§18.2](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c25182---narrow-slice-versus-whole-family), if all repairs need between one and four blocks, checking one and four suffices. At four, each route needs eight. Across that range the second route never needs more space. The time it takes remains a separate question.

**Escalation examples.** See §15 for families in which a scenario, control or recovered state can change the verdict.

### C.25:6 - Bias-Annotation

The pattern biases authors toward explicit decomposition. It is better to publish a visibly structured quality bundle than to gain short-term convenience by collapsing scope, measures, and mechanisms into one overloaded quality label.

### C.25:7 - Conformance Checklist

- `CC-C.25-1` If an engineering quality claim is intended as one measurement characteristic, the publisher **SHALL** bind it to one named `U.Characteristic` with one declared scale.
- `CC-C.25-2` For a composite claim the publisher **SHALL** state the Q-Bundle contributors and how they combine, including any requirement for the same occurrence, configuration or interval.
- `CC-C.25-3` `ClaimScope` and `WorkScope` **SHALL** remain USM set-valued scope objects; they **MUST NOT** be treated as ordinal or numeric quality levels.
- `CC-C.25-4` Mechanism or status slots **MUST NOT** be conflated with `Measures[CHR]`.
- `CC-C.25-5` Any scalar comparison or thresholding inside a Q-Bundle **SHALL** apply only to declared CHR measures, not to scope slots.
- `CC-C.25-6` When cross-context comparison is current, the publisher **SHALL** align the exact bundle heads or slots, resolve the two exact `F.17` local senses, and, when their `<ReferenceScheme, LocalSenseClaim>` projections differ and the comparison needs semantic correspondence, test the direct `F.9` Bridge predicate and state a separate bounded-use claim only if that Bridge obtains.

  The comparison and its reliance **MUST NOT** change any Q-Bundle slot; ordinary reliance uses `A.10`, while `B.3` opens only when a named assurance claim is current.
- `CC-C.25-7` A materialized Q-Bundle **SHALL** be recoverable as content of one exact `C.2.1` episteme with one independently identified QualityBearer as EntityOfConcern and one effective ReferenceScheme. A gate, publication, comparison, proxy, or roll-up **MUST NOT** cite a field list as though it were an independently identified bundle object.

### C.25:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What it looks like | How FPF prevents it |
|---|---|---|
| **One-number `-ility`** | `Resilience = 82` with no declaration of what is being measured and what scope/scenario is intended. | Fix the subject and ask what could still fail at that value (§13). If one Characteristic suffices, give its meaning, Scale and scope. Otherwise state how the necessary contributors combine (`CC-C.25-2`). |
| **Scope as metric** | The claim treats wider applicability as a higher quality value rather than as a larger USM set. | `CC-C.25-3` keeps scope set-valued and non-CHR. |
| **Mechanism equals quality** | Presence of a mechanism or certificate is reported as if it were the measurement itself. | `CC-C.25-4` keeps mechanism/status slots distinct from measures. |
| **Ambiguous guard** | Readings allowed by the claim and its stated conventions differ over coverage, thresholds, windows or mechanisms. | Apply each reading to the same admissible arrangements (§13). State the conditions and their kinds in prose or explicit slots wherever the claim or its required grounds differ. |

### C.25:9 - Consequences

| Benefit | Trade-off / Mitigation |
|---|---|
| **Category distinctions.** Scope, measurement, mechanism, and status no longer collapse into one term. | Slightly heavier authoring structure; mitigation: only composite cases need a bundle, and immaterial optional slots remain absent. |
| **Portable comparison.** CHR measures compare legally, while scope remains governed by USM set algebra. | Authors must declare scales and scope explicitly. |
| **Shared guard structure.** Method/work guards can read the same structure without hidden semantics. | Requires discipline in separating guard factors. |
| **Endpoint classification.** `C.16.Q` can terminate in either one characteristic or one Q-Bundle with a clear endpoint pattern. | Requires a first-pass endpoint decision during authoring. |

### C.25:10 - Rationale

Engineering quality language is useful because it groups recurring concerns under memorable family labels. The same grouping becomes dangerous when those labels are mistaken for one universal metric. `C.25` preserves the family labels but forces the underlying structure to stay typed and visible.

### C.25:11 - SoTA-Echoing

Which properties must we keep distinct when deciding whether the quality has been achieved?

| Current problem-solving line | What it solves well | Remaining limit or effort cost | C.25 disposition |
| --- | --- | --- | --- |
| [ISO/IEC 25010:2023 product quality model](https://www.iso.org/standard/78176.html) | The ICT product taxonomy can suggest an overlooked characteristic. | A category leaves the local bearer, operating conditions and success rule open. | Use it for that search. Test proposed contributors by §4.1 before keeping them. |
| [Google SRE Workbook, Implementing SLOs](https://sre.google/workbook/implementing-slos/) and [Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) | Separate the service outcome from the observations available. A short window alongside a longer one can distinguish continuing loss from a past burst. | At low volume a single failure can dominate. Timely warning and achievement over the agreed period answer different questions. | Adopt the distinction in §§4.4 and 14.3. Revisit coverage if failures can escape observation or traffic changes. |
| [GitLab, Engineering Error Budgets](https://handbook.gitlab.com/handbook/engineering/error-budgets/), availability calculation | The formula pools satisfactory Apdex observations and error-free operations over the sum of the two totals. | This can track the chosen budget. For a promise about both properties on one operation we also need to know how the two populations correspond. | Keep the pooled measure for its own objective. For a joint promise, derive what the totals can settle before paying for more detail (§§4.4, 5 and 19.3). |
| [NIST SP 800-160 Vol. 2 Rev. 1](https://doi.org/10.6028/NIST.SP.800-160v2r1), cyber resilience | Separates the outcomes sought from the techniques used. | The presence of a technique can leave recovery under a particular disruption untested. | Adapt that separation in §§4.3 and 15.2. Keep a mechanism as a condition when the promise requires it. |
| [OMG SACM 2.3](https://www.omg.org/spec/SACM/2.3) | Distinguishes claims, arguments and evidence for interchange. | Their separation leaves the rule for joint success open. | Keep the distinction in §4.3. Use A.10 or B.3 for reliance or assurance when needed. |

**What we derive here.** Identify the unit on which the properties have to coincide. For a given summary, vary the overlap it leaves open. Make any required checks. For extra work, weigh what it can add to the answer or its grounds against its cost (C.11.DUA §4.2).

**Defeating and reopen conditions.** Prefer a direct domain pattern when it already supplies a clearer composite-quality identity, aggregation law, and practitioner route. Reopen C.25 when:

- a useful quality claim cannot be stated through the available typed contributors without inventing filler;
- a non-conjunctive trade-off or dependency cannot be named under its direct pattern;
- the record costs more than the receiving decision warrants; or
- a proxy repeatedly becomes the decision object despite the source claims remaining load-bearing.

### C.25:12 - Relations

`E.21` specialises Q-Bundle-shaped claim content for FPF pattern-quality claims. `C.25` remains the general endpoint pattern for engineering quality families; `E.21` governs the claim when its exact EntityOfConcern is one FPF pattern version evaluated as action-guiding FPF text.

**C.27 temporal-claim relation.**

Consult C.27 when effort, braking, redirection, stabilization, recovery rate or rhythm matters to an explanation or a choice. Include such a factor here only when it contributes to the quality claim. Temporal adequacy alone can leave other failure modes open.

**Other relations.**

- **Builds on:** `A.2.6` for scope algebra, `A.6.1` for operation-declaration references when current, and `C.16 / A.18` for CHR legality.
- **Coordinates with:**
  - `C.2.2a` for a language-state position, `A.16.0` for its history when needed, and `A.10` for ordinary reliance on a bounded cross-context use;
  - `B.3` only when a named assurance claim is current;
  - `A.15` for role, Method and Work alignment, `A.21` for a gate decision;
  - `C.16.P` for unresolved characteristic, scale, score, metric, or proxy wording inside a quality-family statement;
  - `C.16.Q` for overloaded quality or evaluative-characterization wording;
  - `C.33`, `C.34`, and `C.35` when a question about what a description or observation establishes about the arrangement, which conclusions carry from one structure to another, or what a generated or discovered result supports becomes part of a composite architecture quality family;
  - `C.17`, `C.18`, and `C.19` for adjacent quality-family measures;
  - `F.9` when bundle comparison needs semantic correspondence between local senses with different interpretation bases, or `F.9.1` when Bridge stance annotation is required.
- **Constrains:** engineering quality authoring whenever a quality term would otherwise drift between single-CHR and composite-bundle readings.

#### C.25:12.1 - Endpoint function in evaluative classification

When the quality is clear, test which contributors the claim needs (§4.1). If you used `qualityTermAscription(...)`, follow it to the resulting Characteristic, Q-Bundle or objective under its own pattern.

### C.25:13 - Decision Test: Single Characteristic or Bundle?

Write the quality question the recipient must answer. Compare admissible arrangements that agree on **all** the information you propose to keep. Could the answer or required justification change? If so, find a feasible difference that explains why and retain a means of recognizing it. If the change matters only to another use, keep the narrower claim. To show sufficiency, derive the answer from the retained contributors and the conditions the recipient can rely on.

Vary linked contributors together when the arrangements require it. Two measures may determine each other. Varying either alone is then impossible, yet losing both can erase the only way to tell success from failure. Try each further omission with previous omissions still in effect.

#### C.25:13.1 - Use one `U.Characteristic` when

One measurable aspect on one scale carries the conclusion for the fixed bearer, scope and conditions. No separate certification, mechanism or other check enters that conclusion.

#### C.25:13.2 - Use a `Q-Bundle` when

Several contributors must remain recoverable together. State how their combination changes the conclusion. A score settling acceptance can still hide which component failed and what can be repaired.

#### C.25:13.3 - Borderline cases

A narrow uptime commitment and a broader claim including failover can concern the same service. The uptime figure settles only the first. Conversely, a proved relation can make one measure sufficient for a particular decision. Recheck that reduction when the use changes (§18.2).

### C.25:14 - Slot Interaction Law

Ask which contributors can vary independently and what relates them in this use.

#### C.25:14.1 - Scope and measure remain orthogonal

`ClaimScope` answers **where** or **under what contextual slice** the quality claim holds; `WorkScope` answers where the capability's deliverability claim may be evaluated. `Measures[CHR]` answer **how** a measurable aspect behaves. A broader scope is not a larger measurement value; a narrower scope is not a penalty value. Scope is governed by set inclusion and coverage, not by scalar order.

#### C.25:14.2 - Mechanism and status are gating slots

Check the governing rule or promise for any mechanism or status it requires separately from measured performance. A passing reading can leave such a prerequisite open, as with required redundancy for resilience or certification for publication.

#### C.25:14.3 - Declare windows that affect the claim

Retain any observation period, rolling window, maintenance interval, disruption horizon or recovery time that can change the verdict. For an early warning, [work back from when an intervention could still help](55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta441---how-long-can-we-still-wait-for-a-report). If even the quickest warning could arrive too late, what protection could be in place before the loss? When a longer window shows excessive loss, test a recent interval for continuing loss. Could one earlier burst account for both readings? Check the timing and volume of relevant work. Test the original objective over its own interval.

#### C.25:14.4 - Report-only summary proxies

A publisher may compute a report-only summary proxy, such as a compact quality summary value. Identify the source quality-claim episteme or exact `ClaimAddress`, and state which Q-Bundle slots the proxy summarizes and omits. The proxy is a separate Characteristic or claim under its direct pattern; it does not replace that source in a norm, gate, comparison, endpoint classification or cross-context use.

### C.25:15 - Worked Quality Families

#### C.25:15.1 - Availability family

A narrow service commitment may use `AvailabilityRatio[%]` as one characteristic. A broader availability family usually still needs a bundle because the claim depends on:

- declared service and time scope,
- observation and qualification window,
- one or more mechanism slots such as failover or redundancy,
- and evidence tying the measurement to declared observation conditions.

The bundle form makes it possible to distinguish "the measurement fell short" from "the measurement is fine but the declared mechanism prerequisite was absent".

#### C.25:15.2 - Resilience family

Suppose the service owner needs to know whether one restoration met the promised time. Identify the service interruption, the agreed start and end events and the time limit. Their timestamps can settle that question. If the promise also specifies which data must be recovered, a timely restart from yesterday's data may still fail it. Read the promise to determine which of these contributors belong in the broader claim:

- disruption scenario scope,
- observed restoration measures, such as mean time to restore under a declared observation protocol, and the recovered data point,
- recovery mechanisms and preparedness states,
- and scenario-specific evidence about drills, restorations, or incident traces.

Keep the observations distinct from their objectives: [RTO](https://csrc.nist.gov/glossary/term/Recovery_Time_Objective) bounds permissible recovery duration, while [RPO](https://csrc.nist.gov/glossary/term/recovery_point_objective) specifies the required data-recovery point. Neither is an observed recovery result. Compare the observations with the applicable objectives under the declared rule.

Trying to compress this into a single resilience value can hide the difference between fast recovery in one scenario and structural fragility in another.

#### C.25:15.3 - Security family

Security claims routinely combine:

- trust-zone or attack-class scope,
- measurable characteristics such as patch latency, control coverage, or response interval,
- control-set and certification slots,
- and evidence from audit, observation, or incident review.

`C.25` therefore treats broad security-family claims as bundle-shaped unless the claim has already been narrowed to one admissible CHR characteristic.

#### C.25:15.4 - Maintainability and evolvability

For maintainability or evolvability, recover the particular claim and the contributors on which it depends. These may include:

- the system or change-class scope;
- measures such as change lead time, defect reintroduction rate, restoration interval or review load;
- enabling mechanisms such as modularity rules or a test harness; and
- the observation window or other support used.

Keep measures distinct from mechanism and scope claims. A narrow claim carried by one Characteristic can stop there; a broader claim retains every load-bearing contributor, not every example in this list.

### C.25:16 - Authoring and Review Guidance

#### C.25:16.1 - For authors

Start with what the recipient needs to decide. Identify what is to have the quality, the claim and the ReferenceScheme (§4.2). For the content of a promise, compare the conditions and scope of its clauses. Where must they hold together? For an account, trace what its statements let the reader establish and on what grounds. To judge what a system could deliver, trace how it would produce the required result. For each claim, ask how it could fail under the stated conditions. If a measure is proposed, could the failure occur even at its target value? For a service, follow one request and vary a step the figure leaves out. Include any failure the reader already needs to distinguish. Use §13 to omit contributors while the remaining account still supplies the answer and its required grounds. To claim a minimum size, specify what counts towards size and rule out smaller admissible accounts. Add a gate, evidence relation, proxy, publication or assurance result only for a use that needs it.

#### C.25:16.2 - For assessors

Hold the supplied claim true. Can the recipient still fail? Look for different configurations, windows or requests behind the figures. To challenge a guarantee, work out whether any such combination is allowed and can cause the failure. To assess a past result, check what the records establish about the combinations used. Do the bounds in §19.3 already settle it? Trace individual requests when their identity or the remaining uncertainty matters. Apply §20 to the resulting account.


#### C.25:16.3 - For gate designers and assurance leads

Recover what the gate decides and which conditions are already in force (§19.2). To propose a missing limit, trace what the recipient must be able to do and where the proposed quality could fall short (§16.1). For *resilience must be high*, establish what work must continue or resume under which disturbance. Leave unused slots out.

### C.25:17 - Repair and Boundary Notes

#### C.25:17.1 - Repair from bare quality requirement prose

Keep a familiar label such as *security requirement* when its content already makes the intended claim clear. If the label hides what is required, recover the endpoint:

- fix the question and subject, then choose the endpoint by what can still change the answer or its required grounds (§13),
- distinguish a proposed target, a prediction, an acceptance condition and a commitment by their grounds. For design, [express the intended quality as a test](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c2544---guard-reading) while the means of achieving it are still open.

`C.16.Q` may still be the entry repair for overloaded quality wording, and `C.16.P` may repair characteristic, scale, score, metric, or proxy wording inside the same statement; `C.25` is the resting place only after the engineering quality family has been made explicit.

#### C.25:17.2 - Boundary to cross-context use and reliance

For cross-context comparison, use the bundle alignment and conditional correspondence operation in section 18.3. That comparison changes neither the endpoint's Characteristic-or-bundle kind nor the bundle's claim content.

#### C.25:17.3 - Boundary to publication convenience

A report, summary publication, or executive summary may express only one slice of the selected quality-claim episteme. Keep the selected episteme and any exact `ClaimAddress` distinct from its publication occurrence, form, and carrier under `E.24.PUB`. A coarser form does not collapse the source claim content, while changed Q-Bundle claim content identifies another episteme even when the file or layout stays the same.

#### C.25:17.4 - Serviceability and supportability

For serviceability and supportability, start with the work the user needs to resume or the maintenance someone must be able to perform. Which systems and requests does the claim cover? For a time limit, identify its start and end events (§15.2). With the same reported measures, could a change in access or replacement procedure prevent that work (§4.1)? For a claim about actual service, seek evidence of the work performed and, where required, its timing.

#### C.25:17.5 - Boundary to description-side and selector-side evaluation

`C.25` is for engineering quality families whose bearer is a system-side, promise-side, or explicit quality-bearing artifact. It does **not** automatically cover:

- viewpoint-fit or grounded architecture adequacy claims, which may belong in viewpoint or evaluative-ascription patterns,
- or selector/objective heads where *quality* means use-value under a search or portfolio frame.

This boundary matters because the same word *quality* appears across those zones. `C.16.Q` repairs overloaded quality wording, `C.16.P` repairs characteristic, scale, score, metric, or proxy wording when that is the hidden object, and the resting endpoint depends on what is being evaluated.

### C.25:18 - Bundle Decomposition and Comparison Law

#### C.25:18.1 - Local decomposition rule
Align each measure with the corresponding measure, each scope with its scope, and likewise mechanisms, statuses, windows and evidence. Check the relation between them. A mechanism on one side cannot stand in for measured performance on the other.

#### C.25:18.2 - Narrow slice versus whole family
Identify a published slice as one contributor to the source claim. **What must readers still be able to tell from the summary?** Trace how the summary was made. Look for two possible cases giving the same summary. If it pools test results, try moving a failure from one reply to another without changing the totals (§5). For other summaries, vary a feature the calculation omits or change several contributions so their effects cancel. Check that both cases can occur and still give the same summary. If the answer or required justification differs, keep the distinction or restrict the use. Show how to obtain the required result from the summary throughout the proposed range (§13).

**Can one service replace another across different continuations?** Compare services supplying the same usable result, followed by the same work requiring `k` free units of an interchangeable resource. Each service needs `h` units at its peak, then keeps `d` of them through the remaining work, with `0 ≤ d ≤ h`. With sequential use and these as the only limits, the requirement is `max(h, d + k)` (C.24 §4.1). Assume exact requirements and a fixed pair for each service throughout the family.

**Will a replacement ever need more space?** Compare at the smallest and largest required `k` in the family. Let `F(k)` be the old requirement. The replacement fits within it exactly when its peak is at most `F(k)` and its retention is at most `F(k) − k`. The first limit is tightest at the smallest continuation requirement because `F` never decreases. The second is tightest at the largest because `max(h − k, d)` never increases. Gaps between sizes do not matter. At an omitted finite endpoint that allowed sizes approach arbitrarily closely, use the limiting value. Both limits are continuous and allow equality. With only outer bounds on size, passing at both bounds suffices. Failure at a loose outer bound alone leaves the decision open. Check whether the family reaches or approaches sizes where the replacement fails. With no upper limit, test the peak at the lower endpoint, taking the limit if needed, and compare retention directly. If all nonnegative sizes are allowed, neither peak nor retention may increase. At zero only the peak matters and beyond both peaks the difference in requirements equals the difference in retention. With only upper estimates of the pairs, this compares sufficient reserves. The actual minima may rank differently.

For an application where peak and retention move in opposite directions, see [§5](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c255---archetypal-grounding).

#### C.25:18.3 - Cross-context family comparison
Begin with §18.1 and establish which contributors the receiving comparison needs.

For each semantic correspondence the comparison needs, resolve the two exact `F.17` senses and test the direct `F.9` predicate only when their `<ReferenceScheme, LocalSenseClaim>` projections differ. Cite a Bridge only when it obtains, then state the proposed use separately with its direction, correspondence rule, tolerated loss, and polarity.

Keep observed loss in evidence, use `A.10` for ordinary reliance, and open `B.3` only on its own assurance trigger. None of this changes the Q-Bundle or supplies an automatic penalty.

### C.25:19 - Gate, Proxy, and Reporting Discipline

#### C.25:19.1 - Report-only summary proxy
Apply the report-only proxy rule in section 14.4 to the exact source episteme or addressed claims.

#### C.25:19.2 - Gate binding rule
When a gate uses a quality family, identify what the gate decides and recover the criteria from the rule or agreement governing that decision. If they are still being designed, distinguish the proposed criteria from any already in force (§17.1). Cite the quality-claim episteme or its addressed claims and identify which conditions each supports, such as a measure in a specified window or a required mechanism. Reuse other evidence for any condition the supplied claim leaves open. The gate's own rule determines what to do with a known failure or an unresolved condition.

#### C.25:19.3 - Roll-up caution
A roll-up about the receiving whole has its own claim-bearing episteme. Cite the source epistemes or ClaimAddresses. Direct observation may settle the question. Otherwise establish how the contributions determine the result.

**How many requests met every condition?** Take the same `N` requests for each of a nonempty set of tests. For a designated reply, apply every test to that reply. With a pass or fail on every test, count failures `fᵢ` per test. **How many successes can we confirm?** For that question instead let `fᵢ` count requests without a confirmed pass on test `i`, including unknowns.

Count each affected request once in the union. Its size lies between the largest count and the sum capped at `N`. In either reading the corresponding number of successes satisfies

`max(0, N − Σ fᵢ) ≤ joint successes ≤ N − maxᵢ fᵢ`.

With only these totals both ends are attainable. Nest the smaller sets inside the largest or spread them over distinct requests until you run out of requests or marks. Use [C.2.2 §4.3.1](04-c-2-2---reliability-r-in-the-f-g-r-triad.md#c22431---who-passed-enough-tests) when a specified number of passes suffices.

A required minimum at or below the lower bound is met. Above the upper bound it is missed. Between them, ask whether the union exceeds the allowed number of unsuccessful requests. For confirmed success include in the union every request lacking confirmation on any required test.

For actual performance with unresolved outcomes, the lower bound on confirmed successes still holds. An upper bound is `N` less the largest count of known failures on any one test. If the bounds leave the decision open, try matching records or resolving unknowns. Missing confirmation alone cannot establish failure.

**What if we know only the pooled total?** Suppose each of `N` requests has one designated result, each with `m ≥ 1` definite checks. Of the `mN` checks, `F` fail. The failures must affect at least `⌈F/m⌉` requests and at most `min(N,F)`. Pack them into as few requests as possible or give one to each distinct request before assigning a second. Thus `max(0,N − F)` to `N − ⌈F/m⌉` results pass all checks. These bounds are sharp given only those counts. If we know more, use it. With two tests and `d` double failures, exactly `N − F + d` pass both ([§5](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c255---archetypal-grounding)). If at most `B` requests may fail, it suffices to establish whether `d ≥ F − B`. Check the denominators before using a pooled ratio.

**When only successful results advance**, count first failures along that route. If every request enters once, all and only those passing each stage proceed to the next required stage, and all tests reached yield definite results, the first-failure groups are disjoint. Subtract their sum from the original total. A later test describes the survivors it received. A change in order can expose other requests to it.

**Can any one reply qualify?** Totals of requests with some passing reply per test bound the number with all the kinds of reply. To count requests with one reply passing all tests, establish coincidence on that reply or show why the protocol guarantees it. Count each qualifying request once ([§5](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c255---archetypal-grounding)).

Return to the affected requests to decide a repair. Which answer reached which action? Which arrangement could the next operator change? A count for the old order cannot establish what would happen after reordering if later inputs or responses would change.

Before losing access, check which changes in use or in the acceptance rule the next developer may need to assess. Today's first failure can settle rejection. If that one limit might be relaxed, find out whether the other conditions hold or can still be checked later (C.39.MC:4.4.1). Preserve or recover the candidate and the grounds for changing it. If a change could make an excluded or untried alternative relevant, find where it was rejected or what kept it from being proposed. Use earlier observations where they suffice. If the successor will need to try it, preserve a way to reopen selection or generate it in time (C.40:4.2.10). Establish separately who actually resumed the search.

### C.25:20 - Review Matrix and Repair Tests

1. Could one Characteristic settle this use? Could a different case with the same figure change the answer or its required justification?
2. Have scope, mechanisms, status and measures kept their distinct roles?
3. Do the needed contributors hold together on the right bearer and occasions? What does the source leave open?
4. Set the family label and any report-only proxy aside. Apply the governing rule to the supported conditions (§19.2). What follows, and which conditions, if any, still need evidence?
5. If the comparison needs a semantic correspondence across different interpretation bases, have you tested the F.9 Bridge predicate and checked the proposed use separately (§18.3)?

### C.25:20a - Viability-envelope, quantum-like, and temporal-claim relation note

Stay here for the quality claim. Use C.26.3 for joint viability under disturbance or its restoration, and C.27 when a change of rate, effort, window, resistance or cadence matters to an explanation or a choice. Uncertainty, feedback or multiple qualities alone do not warrant a quantum-like model. Mentioning speed or recovery alone does not require a bundle.

For an envelope question, use `C.26.3:4.5` to recover the exact bearer and protected work or result, identify ways that work can fail, and derive the corresponding limits from what the recipient needs to do and what the available means can sustain. Identify any further limits set by a promise or rule. Keep each bound's subject explicit. Compare the available observations with those bounds under the disturbance. One established violation rules out joint success even when another quantity is unknown. To establish viability, show that the bounds hold together and that the other conditions for the protected work are met. For a guarantee that depends on a choice, check what the performer can tell in time to act. They need a response that works in every case still possible on that information (C.26.3 §4.5.1).

For proposed regulation, identify the intervention and which constraint each predicted effect concerns. Retain the grounds, unknown effects, displaced work, trade-offs and adaptation costs needed to judge that proposal. Recover needed authority or execution conditions for the proposed action. If an acceptance limit is unknown, check the applicable rule or agreement. Where the limit remains to be set, establish who can agree or decide it. For a scenario, label any assumed limit and try varying it. Observed averages alone cannot set that limit. These conditions are part of the claim and its use, not a compulsory envelope form.

Useful outputs:

- one `C.2.1` quality-claim episteme stating one Characteristic on its Scale when that suffices, or a Q-Bundle when the recipient must distinguish several contributors (§13);
- a `C.26.3` supported envelope diagnosis or conditional regulation proposal, with the grounds required by that result;
- a `C.27` assessment in prose or on a card when an intervention is said to change a rate, recovery or cadence. State the effort, window and resistance where they matter.

#### C.25:20b - Architecture-decision Q-Bundle boundary

`C.32.P2S`, `C.32.PAD`, and `C.32.ADA` may cite exact C.25 quality-claim epistemes or ClaimAddresses as architecture-characteristic inputs, accepted-loss structure, guardrail rows, feedback concerns, or adequacy concerns. C.25 keeps their Q-Bundle claim content, bearer, scope, measures, mechanisms, qualification window, and evidence distinct from the problem-to-structure architecturing flow, project architecture decision relation, and ADR-like publication projection.

### C.25:End
