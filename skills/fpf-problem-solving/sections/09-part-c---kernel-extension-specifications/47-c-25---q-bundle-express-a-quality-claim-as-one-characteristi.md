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
- `A.15` for method, work-plan, or work-occurrence gating;
- `C.16.Q` for quality/evaluative-characterization wording before the endpoint is one explicit characteristic, Q-Bundle-shaped claim content, objective, or another governing pattern.

**Use this pattern when** an engineering quality such as availability, resilience, security or maintainability may depend on several contributors that a reader must distinguish.

**First useful move.** For which decision about which system or other subject? Hold a proposed measure fixed. What could still change the answer? If one measure on one declared Scale settles it, state the Characteristic and stop. If the answer depends on several measures, or on a measure together with a scope, window or mechanism to be checked, keep those contributors together in one Q-Bundle.

**First result.** Write one readable quality claim about one exact bearer and include only the contributors on which its truth or the next receiving action depends. Ordinary prose can express that structure; no separate template is required. Omit an optional slot unless changing it could change the current claim or receiving action.

**Nearest non-use.** Stay with the direct Characteristic pattern when one measure and Scale carry the claim. Use the direct scope, measurement, evidence, assurance, gate, publication, viability-envelope, or temporal pattern when that neighboring question—not quality-family decomposition—is the current work.

### C.25:1 - Problem frame

Two providers can meet their targets while the receiving service misses its own. What did each provider establish, and what must hold together for the same recipient?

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

Use the **single-characteristic branch** when one exact `U.Characteristic`, one declared Scale, and the ordinary CHR laws carry the quality claim. The claim-bearing result is still one `C.2.1` episteme about its exact bearer; C.25 adds no bundle record.

Use the **Q-Bundle branch** when the claim requires contributors with distinct roles, even several measures on the same scale. The ClaimGraph of one C.2.1 episteme then contains the following structure.

#### C.25:4.2 - Q-Bundle shape and identity boundary

The full escalation form is:

`Q-Bundle := <Name, QualityBearer, ClaimScope?, WorkScope?, Measures[CHR], QualificationWindow?, Mechanisms?, Status?, Evidence?>`

`Q-Bundle` names a C.25-local record-shaped portion of one episteme's claim content. It is not a new Kernel kind, an independently identified world object, or a second identity beside the enclosing episteme. That episteme supplies the claim content, one independently identified `QualityBearer` as its EntityOfConcern, and the effective reference scheme under which the quality claim is read.

The `?` marks an optional slot: omit that slot unless changing it could change the current claim or receiving action. A bundle may therefore contain only Name, QualityBearer, Measures, and one load-bearing scope or window. The full tuple is an escalation aid, not a form every author must fill.

Changing any bundle content that changes the quality claim changes the ClaimGraph and therefore identifies another episteme under `C.2.1`. A changed layout, form, publication occurrence, or carrier can leave that episteme unchanged.

A gate, publication, proxy, comparison, or roll-up cites the exact episteme or one exact `C.2.1 ClaimAddress`, meaning the exact edition plus an intrinsic claim identity declared by that edition's ClaimGraph. Later `ClaimAddress` uses in C.25 mean that same value; a field list or raw record reference is not enough.

#### C.25:4.3 - Field meanings

- **Name.** The engineering quality family label inside the claim content, such as `Availability`, `Resilience`, or `Security`; it is not an identity key.
- **QualityBearer.** The one independently identified EntityOfConcern of the enclosing claim episteme. It may be a `U.System`, `U.PromiseContent`, `U.Episteme`, or another entity under its direct identity pattern. When selected organization is the subject, use one `A.22` `U.Structure` with exact constituents, selected obtaining relations, applied constraints, and one selection-use frame. A list of local system-role kinds and assignment occurrences does not by itself identify a bearer.
- **ClaimScope / WorkScope.** USM sets over `U.ContextSlice` describing where the claim holds or where the capability's deliverability claim may be evaluated. These are **set-valued scope objects**, not characteristics.
- **Measures[CHR].** One or more admissible CHR characteristics, each bound to one declared scale.
- **QualificationWindow.** The temporal policy under which the quality claim is judged.
- **Mechanisms / Status.** References to realizations of operation families declared in `U.Mechanism` epistemes, control presences, certification states, or other named gating prerequisites. They are not measurements.
- **Evidence.** Anchors that justify the measures, mechanisms, or scope claims.

#### C.25:4.4 - Guard reading

Read the rule that combines the conditions. For a conjunction, check coverage of the target, the measures on their own scales and each required prerequisite. For alternatives, trade-offs or partial orders, apply the governing decision rule.

**Where must the conditions coincide?** A supplier may promise a prompt reply. A recipient may need a reply that is both prompt and current for the same request. A late fresh reply and a quick stale reply can each meet one limit. Does the promise concern a designated reply, or would any one usable reply do? In either reading check that the same reply meets both limits. For a service target over many requests, try the bounds in §19.3 before asking for paired records.

Two separate targets for speed and freshness may each be settled by a separate count. To establish that both properties held together, tests at different times can suffice if you can show the properties persisted to the relevant moment. Simultaneous readings of different versions can still leave the question open. Before gathering more evidence, check which observations would foreclose others (C.24:4.1).

For a guarantee before work begins, find one permitted arrangement that supplies the required combination (C.40.JF:4.3). A tool can finish every test within its space allowance yet leave too little space to use the result. Ask who can change the order, release space or choose a different test (C.24:4.1).

### C.25:5 - Archetypal Grounding

**Minimal availability case.**

Under `ServiceQualityScheme-v4`, the claim says: *CheckoutAPI maintained at least 99.9% availability for customer-facing request handling over the rolling 30-day window.* Its exact bearer is the independently identified `CheckoutAPI` System. In this example the receiving use separately checks coverage of customer-facing requests and the rolling-window qualification as well as the ratio.

Its Q-Bundle has `Name: Availability`, `QualityBearer: CheckoutAPI`, `ClaimScope: customer-facing request handling`, `Measures: AvailabilityRatio[%] >= 99.9`, and `QualificationWindow: rolling 30 days`. The other slots do no work in this claim.

If evidence reliance, a failover prerequisite, or a gate later becomes current, add only the direct relation or slot that question needs. If the receiving question instead asks only for AvailabilityRatio under an already fixed scope and measurement window, the single-Characteristic branch is sufficient.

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
| **One-number `-ility`** | `Resilience = 82` with no declaration of what is being measured and what scope/scenario is intended. | `CC-C.25-2` requires a Q-Bundle when the family is composite. |
| **Scope as metric** | The claim treats wider applicability as a higher quality value rather than as a larger USM set. | `CC-C.25-3` keeps scope set-valued and non-CHR. |
| **Mechanism equals quality** | Presence of a mechanism or certificate is reported as if it were the measurement itself. | `CC-C.25-4` keeps mechanism/status slots distinct from measures. |
| **Ambiguous guard** | The reader cannot tell which coverage, thresholds, windows or mechanisms make the claim true. | Make those conditions and their kinds recoverable, in ordinary prose or explicit slots. |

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

The comparison below selects lines by the quality-family problem they can solve.

| Current problem-solving line | What it solves well | Remaining limit or effort cost | C.25 disposition |
| --- | --- | --- | --- |
| [ISO/IEC 25010:2023 product quality model](https://www.iso.org/standard/78176.html) | Provides a current reference model of nine product-quality characteristics and their subcharacteristics for specification, measurement, evaluation, and acceptance criteria. It prevents one undifferentiated word *quality* from doing all the work. | Its reference taxonomy does not identify one local claim episteme, its exact bearer, use-bounded scope, window, mechanism prerequisite, or evidence reliance. A domain may also need qualities outside its ICT-product boundary. | Adopt characteristic decomposition and explicit measures; do not import the taxonomy as a universal bundle schema or bearer identity. |
| [Google SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/) and [Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) | Couples an indicator and objective to an explicit time window, error budget, stakeholder decision, and actionable response; multiwindow and multi-burn-rate alerts expose the precision/recall and management trade-off. | It is a mature service-reliability line, not a general ontology of resilience, security, maintainability, or assurance. It assumes measurement and operational-policy work whose cost is justified only for the receiving use. | Adapt the explicit measure/window/action boundary and the rule that engineering effort should match the decision; do not make an SLO or error budget mandatory for every quality family. |
| [NIST SP 800-160 Vol. 2 Rev. 1, *Developing Cyber-Resilient Systems*](https://doi.org/10.6028/NIST.SP.800-160v2r1) | Treats cyber resilience through distinct goals, objectives, techniques, approaches, and design principles for anticipating, withstanding, recovering from, and adapting to adverse conditions. It keeps resilience from becoming one score. | The line is security-specific and intentionally broad; applying its life-cycle and risk constructs can be expensive. It does not provide one lightweight local claim identity or universal aggregation law. | Adopt the separation of scenario, measures, mechanisms, and outcomes when they are load-bearing; reject a universal resilience scalar. |
| [OMG SACM 2.3](https://www.omg.org/spec/SACM/2.3) | Separates structured claims, argument links, artifact references, counter-evidence, and interchange packages, making an assurance case inspectable across tools. | A complete assurance case and its interchange structure can be much heavier than an ordinary quality claim. SACM does not decide which quality contributors make the claim true or whether one bundle guard is admissible. | Keep quality claim content distinct from evidence and assurance. Open `A.10` or `B.3` only on their own trigger instead of embedding an assurance case in C.25. |

**FPF-local synthesis.** Keep the family name, distinguish the contributors and derive the recipient's conclusion at the scope where they must coincide.

**Defeating and reopen conditions.** Prefer a direct domain pattern when it already supplies a clearer composite-quality identity, aggregation law, and practitioner route. Reopen C.25 when:

- a useful quality claim cannot be stated through the available typed contributors without inventing filler;
- a non-conjunctive trade-off or dependency cannot be named under its direct pattern;
- the record costs more than the receiving decision warrants; or
- a proxy repeatedly becomes the decision object despite the source claims remaining load-bearing.

### C.25:12 - Relations

`E.21` specialises Q-Bundle-shaped claim content for FPF pattern-quality claims. `C.25` remains the general endpoint pattern for engineering quality families; `E.21` governs the claim when its exact EntityOfConcern is one FPF pattern version evaluated as action-guiding FPF text.

**C.27 temporal-claim relation.**

Consult C.27 when effort, braking, redirection, stabilization, recovery rate or rhythm changes action. Include such a factor here only when it contributes to the quality claim. Temporal adequacy alone can leave other failure modes open.

**Other relations.**

- **Builds on:** `A.2.6` for scope algebra, `A.6.1` for operation-declaration references when current, and `C.16 / A.18` for CHR legality.
- **Coordinates with:**
  - `C.2.2a`, `A.16.0`, `A.10` for ordinary reliance on a bounded cross-context use;
  - `B.3` only when a named assurance claim is current;
  - `A.15` for gate use;
  - `C.16.P` for unresolved characteristic, scale, score, metric, or proxy wording inside a quality-family statement;
  - `C.16.Q` for overloaded quality or evaluative-characterization wording;
  - `C.33`, `C.34`, and `C.35` when captured structure, lost structure, preservation, or generated-result adequacy becomes part of a composite architecture quality family;
  - `C.17`, `C.18`, and `C.19` for adjacent quality-family measures;
  - `F.9` when bundle comparison needs semantic correspondence between local senses with different interpretation bases, or `F.9.1` when Bridge stance annotation is required.
- **Constrains:** engineering quality authoring whenever a quality term would otherwise drift between single-CHR and composite-bundle readings.

#### C.25:12.1 - Endpoint function in evaluative classification

Enter directly when the quality and its contributors are clear (§2). If you used `qualityTermAscription(...)`, follow it to the resulting Characteristic, Q-Bundle or objective under its own pattern.

### C.25:13 - Decision Test: Single Characteristic or Bundle?

For the intended use, hold the proposed reading fixed and vary an admissible condition. Could it change the decision? A different use may require different contributors.

#### C.25:13.1 - Use one `U.Characteristic` when

One measurable aspect on one scale carries the conclusion for the fixed bearer, scope and conditions. No separate certification, mechanism or other check enters that conclusion. For example, a latency percentile can settle the specified response-time question for a fixed window.

#### C.25:13.2 - Use a `Q-Bundle` when

A second measure, a scope to verify, a required mechanism, a status or a qualification window can independently change the conclusion. State how. A score that hides which component failed may be inadequate for deciding a repair.

#### C.25:13.3 - Borderline cases

A narrow uptime commitment and a broader claim including failover can concern the same service. The uptime figure settles only the first. Conversely, a proved relation can make one measure sufficient for a particular decision. Recheck that reduction when the use changes (§18.2).

### C.25:14 - Slot Interaction Law

Ask which contributors can vary independently and what relates them in this use.

#### C.25:14.1 - Scope and measure remain orthogonal

`ClaimScope` answers **where** or **under what contextual slice** the quality claim holds; `WorkScope` answers where the capability's deliverability claim may be evaluated. `Measures[CHR]` answer **how** a measurable aspect behaves. A broader scope is not a larger measurement value; a narrower scope is not a penalty value. Scope is governed by set inclusion and coverage, not by scalar order.

#### C.25:14.2 - Mechanism and status are gating slots

Redundancy may be required for resilience and certification for publication. Check those prerequisites separately from measured performance.

#### C.25:14.3 - Declare windows that affect the claim

Include the rolling window, observation period, maintenance interval or disruption horizon when changing it could change the truth of the claim.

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

Start from the failure the reader must distinguish. Identify the bearer, claim and ReferenceScheme (§4.2). Use §13 to choose the smallest sufficient account. Add a gate, evidence relation, proxy, publication or assurance result only for a use that needs it.

#### C.25:16.2 - For assessors

Hold the supplied claim true. Can the recipient still fail? Look for different configurations, windows or requests behind the figures. Find out which combination was actually used. Apply §20 to the resulting account.


#### C.25:16.3 - For gate designers and assurance leads

Translate *resilience must be high* into the acceptance conditions of this decision (§19.2). Leave unused slots out.

### C.25:17 - Repair and Boundary Notes

#### C.25:17.1 - Repair from bare quality requirement prose

Keep a familiar label such as *security requirement* when its content already makes the intended claim clear. If the label hides what is required, recover the endpoint:

- fix the decision and subject, then choose the endpoint by what can still change the answer (§13),
- state whether the value is a proposed target, a prediction, a condition of acceptance or the subject of a commitment. Identify the basis that gives it that status for this use.

`C.16.Q` may still be the entry repair for overloaded quality wording, and `C.16.P` may repair characteristic, scale, score, metric, or proxy wording inside the same statement; `C.25` is the resting place only after the engineering quality family has been made explicit.

#### C.25:17.2 - Boundary to cross-context use and reliance

For cross-context comparison, use the bundle alignment and conditional correspondence operation in section 18.3. That comparison changes neither the endpoint's Characteristic-or-bundle kind nor the bundle's claim content.

#### C.25:17.3 - Boundary to publication convenience

A report, summary publication, or executive summary may express only one slice of the selected quality-claim episteme. Keep the selected episteme and any exact `ClaimAddress` distinct from its publication occurrence, form, and carrier under `E.24.PUB`. A coarser form does not collapse the source claim content, while changed Q-Bundle claim content identifies another episteme even when the file or layout stays the same.

#### C.25:17.4 - Serviceability and supportability

For serviceability and supportability check which support scope, service or restoration interval, access arrangement, replacement procedure or trace could change the conclusion.

#### C.25:17.5 - Boundary to description-side and selector-side evaluation

`C.25` is for engineering quality families whose bearer is a system-side, promise-side, or explicit quality-bearing artifact. It does **not** automatically cover:

- viewpoint-fit or grounded architecture adequacy claims, which may belong in viewpoint or evaluative-ascription patterns,
- or selector/objective heads where *quality* means use-value under a search or portfolio frame.

This boundary matters because the same word *quality* appears across those zones. `C.16.Q` repairs overloaded quality wording, `C.16.P` repairs characteristic, scale, score, metric, or proxy wording when that is the hidden object, and the resting endpoint depends on what is being evaluated.

### C.25:18 - Bundle Decomposition and Comparison Law

#### C.25:18.1 - Local decomposition rule
Align each measure with the corresponding measure, each scope with its scope, and likewise mechanisms, statuses, windows and evidence. Check the relation between them. A mechanism on one side cannot stand in for measured performance on the other.

#### C.25:18.2 - Narrow slice versus whole family
Identify a published slice as one contributor to the source claim. **What would the summary have to preserve?** Take two realizable cases with the same summary. If the decision differs, keep the distinction or restrict the use. To justify the reduction, show why the decision is determined throughout the proposed range.

For example, compare diagnostic calls that give equivalent usable answers and leave the same repair to do (C.24:4.1). If the repair needs `k` free blocks, a test with peak `h` and retention `d` requires `max(h, d + k)` blocks for the whole route. Assume exact requirements, the same `k` after either test and a fixed pair for each test throughout the family.

**Will a replacement ever need more space?** Compare at the smallest and largest required `k` in the family. Let `F(k)` be the old requirement. The replacement fits within it exactly when its peak is at most `F(k)` and its retention is at most `F(k) − k`. The first limit is tightest at the smallest repair because `F` never decreases. The second is tightest at the largest because `max(h − k, d)` never increases. Gaps between sizes do not matter. With only outer bounds on size, passing at both bounds suffices. Failure at an unreachable size leaves the decision open. With no upper limit, test the peak at the minimum size and compare retention directly. With only upper estimates of the pairs, this compares sufficient reserves. The actual minima may rank differently.

In the example, replacing the eight-block diagnostic by the five-block one saves space for a one-block repair but costs a block for a five-block repair. If every repair needs one to four blocks, the replacement never needs more, even though it retains more. For unrestricted nonnegative sizes, testing zero and a size at least as large as both peaks gives the familiar two conditions. Neither peak nor retention may increase. These comparisons cover space only.

#### C.25:18.3 - Cross-context family comparison
Begin with §18.1 and establish which contributors the receiving comparison needs.

For each semantic correspondence the comparison needs, resolve the two exact `F.17` senses and test the direct `F.9` predicate only when their `<ReferenceScheme, LocalSenseClaim>` projections differ. Cite a Bridge only when it obtains, then state the proposed use separately with its direction, correspondence rule, tolerated loss, and polarity.

Keep observed loss in evidence, use `A.10` for ordinary reliance, and open `B.3` only on its own assurance trigger. None of this changes the Q-Bundle or supplies an automatic penalty.

### C.25:19 - Gate, Proxy, and Reporting Discipline

#### C.25:19.1 - Report-only summary proxy
Apply the report-only proxy rule in section 14.4 to the exact source episteme or addressed claims.

#### C.25:19.2 - Gate binding rule
When a gate uses a quality family, take its acceptance conditions from the receiving decision. Cite the quality-claim episteme or its addressed claims and identify which conditions each supports, such as a measure in a specified window or a required mechanism. Reuse other evidence for any condition the supplied claim leaves open. The gate's own rule determines what to do with a known failure or an unresolved condition.

#### C.25:19.3 - Roll-up caution
A roll-up about the receiving whole has its own claim-bearing episteme. Cite the source epistemes or ClaimAddresses. Direct observation may settle the question. Otherwise establish how the contributions determine the result.

**How many requests met every condition?** Take the same `N` requests for each of a nonempty set of tests. For a designated reply, apply every test to that reply. With a pass or fail on every test, count failures `fᵢ` per test. **How many successes can we confirm?** For that question instead let `fᵢ` count requests without a confirmed pass on test `i`, including unknowns.

Count each affected request once in the union. Its size lies between the largest count and the sum capped at `N`. In either reading the corresponding number of successes satisfies

`max(0, N − Σ fᵢ) ≤ joint successes ≤ N − maxᵢ fᵢ`.

With only these totals both ends are attainable. Nest the smaller sets inside the largest or spread them over distinct requests until you run out of requests or marks. Use C.2.2:4.3.1 when a specified number of passes suffices.

A minimum at or below the lower bound is met. A minimum above the upper bound is missed. In between, establish the size of the corresponding union. For confirmation include requests lacking confirmation on at least one required test. For actual performance with unresolved outcomes, the lower bound on confirmed successes still holds. For an upper bound subtract from `N` only the largest count of known failures. If neither bound settles the target, try matching the records and resolving the outstanding cases. Missing confirmation alone cannot establish failure.

**Can any one reply qualify?** Check for one usable reply meeting all conditions. A count of requests with a quick reply and a count with a fresh reply bound how often both kinds arrived. Even if both counts equal `N`, quick stale replies and late fresh replies could account for every request. Establish coincidence on the same reply or show why the protocol guarantees it. Count each request with at least one qualifying reply once.

**Return to a designated reply.** Two stages test the same designated reply for each of 100 requests. Each stage fails one reply. At least 98 pass both. For 99, check whether they failed the same reply. A log of stage two covering only requests that passed stage one answers a different question. Count failures along that actual route. If exactly the first-stage successes continue and each gets one pass or fail, subtract both failure counts from the original total because the failures are disjoint.

Return to the affected requests to decide a repair. Which answer reached which action? Which arrangement could the next operator change? A count for the old order cannot establish what would happen after reordering if later inputs or responses would change.

Before losing access, ask which revised requirements the next developer must handle. Today's first failure can settle rejection. If that one limit might be relaxed, find out whether the other conditions hold or can still be checked later (C.39.MC:4.4.1). Preserve or recover the candidate and the grounds for changing it. For alternatives excluded before testing or never generated, reopen selection or generation (C.40:4.2). Establish separately who actually resumed the search.

### C.25:20 - Review Matrix and Repair Tests

1. Could one Characteristic settle this use? Could a different case with the same figure reverse the decision?
2. Have scope, mechanisms, status and measures kept their distinct roles?
3. Do the needed contributors hold together on the right bearer and occasions? What does the source leave open?
4. Can the reader apply the gate without the family label or a report-only proxy?
5. Where comparison needs cross-context correspondence, has the separate F.9 Bridge predicate been tested?

### C.25:20a - Viability-envelope, quantum-like, and temporal-claim relation note

Stay here for the quality claim. Use C.26.3 for joint viability under disturbance or its restoration, and C.27 when a change of rate, effort, window, resistance or cadence affects action. Uncertainty, feedback or multiple qualities alone do not warrant a quantum-like model. Mentioning speed or recovery alone does not require a bundle.

For an envelope question, use `C.26.3:4.5` to recover the exact bearer and protected work or result, derive the relevant conditions from ways that work can fail, and obtain bounds from the receiving requirements and actual provision. Keep each bound's subject explicit. Compare the available observations with those bounds under the disturbance. A supported diagnosis can finish the use: a known violation establishes failure of the conjunction even while another condition is unknown; a positive viability claim needs all required conditions supported.

For proposed regulation, identify the intervention and which constraint each predicted effect concerns. Retain the grounds, unknown effects, displaced work, trade-offs and adaptation costs needed to judge that proposal. Recover needed authority or execution conditions for the proposed action. Unknown acceptability limits remain a requirement question or an explicit scenario assumption; observed averages do not supply normative bounds. These conditions are part of the claim and its use, not a compulsory envelope form.

Useful outputs:

- one `C.2.1` quality-claim episteme with Q-Bundle-shaped content when the issue is quality decomposition;
- a `C.26.3` supported envelope diagnosis or conditional regulation proposal, with the grounds required by that result;
- a `C.27` temporal-claim adequacy card when a claim used to change action says that an intervention changes a rate, recovery, or cadence; state its effort, window, and resistance where load-bearing;

#### C.25:20b - Architecture-decision Q-Bundle boundary

`C.32.P2S`, `C.32.PAD`, and `C.32.ADA` may cite exact C.25 quality-claim epistemes or ClaimAddresses as architecture-characteristic inputs, accepted-loss structure, guardrail rows, feedback concerns, or adequacy concerns. C.25 keeps their Q-Bundle claim content, bearer, scope, measures, mechanisms, qualification window, and evidence distinct from the problem-to-structure architecturing flow, project architecture decision relation, and ADR-like publication projection.

### C.25:End
