## SYSE.12 - Develop or Retain an Engineering Platform for Practitioner Work

> **Status:** Stable

### SYSE.12:0 - Use This When

Use this pattern when you need to establish the role of the shared Systems and support that practitioners need to model, compute,
build, integrate, test, release or observe the engineered System. Common problems include treating tools, data, models, automated or physical
facilities, provider Work and support arrangements as incidental infrastructure, or developing them as a product with no named
practitioner Work.

What do you want to find out or decide about the work? For one job, establish the result, available help and relevant conditions for that job. For a shared platform, identify which work can occur together, which tasks may compete, and which services or results are reusable. Choose the systems, provider work and distinctions in the demand model that could change what practitioners can do in time or what you can establish about past work. A readiness or actual-use question can finish without a redesign.

For a decision before the relying Work, use or prepare a **platform readiness assessment**
based on the evidence available at that time. To establish what happened during use, the responsible
Agent uses or prepares a **platform-use assessment** from observations of participation,
provision, burden,
engineering results and any failures. These assessments are epistemes about the
System, capability, Work, relation, result and evidence. Each keeps its own evidence cutoff.
Later observations can inform a subsequent decision.

Use `SYSE.25`–`SYSE.29` directly when the missing result is a task-grounded platform improvement, a supported
use path, an interface or contribution change, a qualified control placement, or a migration and retirement
result. The selected service-software Methods in `SYSE.30`–`SYSE.41` supply professional results for build,
feedback, artifacts, environments, data change, deployment, exposure, reliability, recovery, repetitive burden,
and capacity. Use those results to support the relevant platform claims, keeping evidence of pre-use
readiness separate from observations of later use.

Use Organization Change Engineering when positions, assignments, authority or organization architecture are the
changed subject, and Operations Management for continuing queues, support cases, capacity and provider Work. Where
the common language and selected service-software Methods leave a professional task uncovered, use a qualified
application-profile Method, for example for a laboratory, compiler, manufacturing cell, clinical environment,
electrical bench or ship facility. For other software engineering tasks, obtain the professional contribution the project needs.

#### SYSE.12:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| practitioner | An Agent performing the named engineering Work. Capability, assignment, authority, and actual Work remain separate claims. |
| engineering platform | A project-relative designation for an actual System selected to enable named engineering Work through direct relations such as capability, participation, provision, resource, interface, or condition relations. A future candidate remains a referent in a plan or description until an actual System satisfies its identity conditions. |
| provider arrangement | Plain wording for the provider Agents, other Systems, Work, Methods, interfaces, resources, conditions, and recovery relations on which platform use relies. Recover the actual participants and relations; they need not be parts of one platform System. |
| toolchain | Source-local wording that may denote an actual arrangement of tools or a description of that arrangement. Recover the actual Systems, configurations, interfaces, resource relations, participation in Work, and evidence before making a platform claim. |
| self-service | Which part of the job can a practitioner [finish without individual help from the provider](46-syse-25---decide-whether-and-how-to-improve-a-platform-from.md#syse2544---select-a-justified-next-action)? Name the result and the cases covered. Where must the provider still intervene, including for access or recovery? |
| golden path | Source-local wording for either a recommended MethodDescription or a configured arrangement for a bounded case. Recover which one is meant; either remains separate from the world-side Method, its enactment, and evidence that it fits this Work. |
| practitioner-experience account | An episteme carrying evidence-backed claims about, for example, effort, delay, error, rework, recovery, autonomy, or result quality for named Work. A satisfaction result supports only the claim and population it measured. |
| platform readiness assessment and platform-use assessment | The readiness assessment uses evidence available before the relying Work. The use assessment uses later observations of that Work and the platform's actual participation or provision. They are different epistemes with different evidence windows. |

When a source says *service*, recover its claim—for example, a capability, promised result, performed
provision, or participation in Work. Name the holder or participants and supporting evidence. A promise alone
does not establish performed provision.

### SYSE.12:1 - Problem Frame

What could engineers establish or do after a platform change that they cannot now? Which capabilities might they lose? What could several jobs share even when each already succeeds? Follow access to the models, tools and physical facilities through to the result each practice needs. A change that makes one test easier can obstruct another. Check the provider’s contribution as well as the equipment.

Buying tools or forming a platform team does not establish that the arrangement can support the named practitioner
Work. Start from that Work and its consequences for the project system-of-interest or its use. Retain a sufficient
enabling arrangement or develop the change the decision calls for. Platform Work and engineering Work on the project system-of-interest
may overlap. Their dependency alone establishes neither a lifecycle stage nor a part–whole relation.

### SYSE.12:2 - Problem

What work should the platform support? What can you decide about it now?

1. Which practitioner Agents, Work family, Method, result, configuration, and interval are being served?
2. Which actual Systems, provider Agents, interfaces, resources, and configurations form the current enabling
   arrangement, and which future candidates exist only in plans or descriptions?
3. What capability does the practitioner need, which System holds each claimed platform or provider capability,
   and under what envelope and currentness conditions?
4. Which conditions and direct relations matter—for example, access, participation, provision,
   availability, resource use, promise, support, exception, or fallback?
5. Which consequences for practitioners or the System matter to the choice, and which should be preserved or changed? Consider effort, delay, error,
   rework, recovery, evidence continuity or a result involving the project system-of-interest.
6. When a choice of platform arrangement is due, which credible alternatives serve the required work and who may choose among them? Consider retaining, changing, composing, obtaining, building, branching, bypassing or retiring an arrangement as appropriate.
7. What can be supported before practitioner Work, what is observed only later, and what change reopens each
   assessment?

Without these distinctions, platform teams can optimize adoption, ticket closure, or local automation while
moving integration burden to practitioners, concentrating failure, and degrading the engineering result.

### SYSE.12:3 - Forces

- Shared capabilities and provider Work can reduce duplication, while different engineering profiles need different
  interfaces, evidence, and physical means.
- Case-independent access can shorten feedback, while consequential changes require separate permission
  and assurance.
- Recommended arrangements can reduce routine burden, while novel Work needs extension, bypass, and exception
  conditions.
- Automation can lower repeated effort, while hidden automation can erase provenance, uncertainty, or recovery.
- Practitioners need stable participation and provision, while Systems designated as project systems-of-interest, Methods,
  descriptions, and evidence demands keep changing.
- A maintained platform needs product care, but platform-local metrics cannot replace practitioner results or
  results involving the project system-of-interest.

### SYSE.12:4 - Solution

For actual use, identify the job and [trace the contributions to its result](35-syse-12---develop-or-retain-an-engineering-platform-for-prac.md#syse1241---perform-the-move) (steps 1–2, 4 and 9). For a proposed use, start with what the practitioners need to produce, once or repeatedly. Who will carry out each operation under the support arrangement being considered? Which results can practitioners reuse or combine? Which operations must they repeat, and with whose help? For a changed task, check whether earlier evidence still applies. A readiness assessment can settle today's use while leaving future work open. Where the decision concerns design, compare ways to support that work. If you are to make the change, deliver the resulting configuration and the evidence needed for its use.

#### SYSE.12:4.1 - Perform the Move

1. **Name the practitioner work, result and required coverage.** Identify the practitioners or inclusion rule, Methods, configurations, interval and the question or decision the answer must serve. If the question covers several work families, establish whether each needs its own result or whether they must be supported together. Retain demands and distinctions that could defeat that support even when each task fits separately. Use the known scope directly for a single task.
2. **Identify the arrangement for the work in question.** Identify actual Systems—such as tools, model or data stores,
   compute resources, AI assistants, laboratories, manufacturing cells, integration environments, evidence
   stores, or support Systems—where they could affect the work or its explanation. Name provider Agents, interfaces,
   resources, conditions, and failures.
3. **Separate capability holders.** State the capability demanded of practitioners and the holder, Work family,
   envelope, measures, qualification window, currentness, and evidence for each platform or provider capability.
   Support each capability claim with evidence that bears on the named holder performing the Work family in
   that envelope. Administrative or descriptive records count only when their evidence relation supports that
   claim.
4. **Trace the support each operation depends on.** When a provider supplied a result, identify the work that produced it. Can the team use the same result next time? If it needs a new one, establish whether the provider can supply it in time and has agreed to do so. For work the team expects to do itself, check whether it can perform the critical operation with the means and help it will retain. Include the time needed to recover when support fails.

   **What could several jobs share?** Work back from each result to the preparation, measurements or transformations it needs. Could one operation supply them? [Try handing over its output before and after the next transformation](../../../sections/09-part-c---kernel-extension-specifications/104-c-38---construct-comparable-ways-to-obtain-one-result.md#c3841---follow-the-seven-step-same-result-sequence). For which configurations could each practitioner still use it in time and with permission? Did the operation capture what each use needs? If processing destroys a distinction one job needs, try retaining the original, offering separate processing or keeping that operation local. If everyone repeats the same processing, could the platform supply its result instead? Count an operation once if one performance serves several jobs. Otherwise count each performance, even with the same specialist or tool. Include the work of making the result usable in each job. Try the same comparison during recovery. One failure can bring several teams to the same provider at once. If their work no longer fits, compare sharing only the common operation, reserving more capacity and keeping independent provision. Use `SYSE.20` to work out the order and timing.

   **What else could the tools enable?** What could two successful operations tell you together? Follow the same item or event through both. Try matching what one operation supplied to what the other received. Use the item, event and time of each reading to test whether the apparent change concerns that item or the apparent coincidence concerns the same occasion. [Do the results belong together](31-syse-10---assess-research-model-and-trial-results-for-an-eng.md#syse10411---explain-what-makes-the-results-sufficient)? If one operation supplies the next, take a property already tested. How far could the second operation alone improve it? What must it wait for or take as given? Hold that input fixed to bound the gain at that input. Would the earlier operation itself change in response to the new equipment? If so, follow the interaction again before extending the bound to the changed installation. What limit would even an ideal response have to respect? Compare it with the observed result to bound the possible gain. If you need more, try changing the input or the connection. What would you need to observe at the handover on the same run to establish the limit? Start with existing records. What else must the platform capture or preserve? [Test the new use](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together) before committing to a common tool.

   Which relations matter to that question or decision? Did the platform participate in the work? Who produced the result, who supplied it, and who received or used it? What resources were available and which were used? Check the terms of any promise, the configurations covered, evidence continuity, access, performance, cost, fallback and other limits that can change the answer.
5. **Use Method repertoire and architecture when they affect the answer or the choice.** A compatible `SYSE.15` result can
   supply available Methods and applicability limits; a compatible `SYSE.20` result can supply Method, Work,
   enablement, and conflict structures. Otherwise use a qualified source or name the missing result.
6. **Compare enabling arrangements when a platform choice is due.** A supported readiness or use assessment can settle a question about the present arrangement at steps 8–9. For a new candidate, take a task worth improving. What would practitioners do or establish that they cannot now, or do with less effort? Try enabling that use from start to finish. What can existing tools and providers still do? Try adding only the missing connection. If a result could be lost, delayed or repeatedly recreated, compare preserving it at source, recovering it locally and having a provider supply it ready to use. [What changes must go together](46-syse-25---decide-whether-and-how-to-improve-a-platform-from.md#syse2543---construct-competing-improvement-hypotheses)? Check what other tasks would gain or lose. Follow each option to the point where it would change the work. Options can include retaining the current arrangement, changing a capability
   or relation, composing existing Systems, obtaining or building a part, branching for a profile, preserving a bypass,
   or retiring a harmful arrangement. Name the deciding Agent, authority, accepted losses and questions outside that authority. Compare
   the alternatives for the same practitioner result and period of reliance, including continuing provider, maintenance
   and recovery Work alongside practitioner effort. Use [SYSE.25](46-syse-25---decide-whether-and-how-to-improve-a-platform-from.md#syse254---solution) if it is unclear how to improve the work. If service terms matter, [compare whole arrangements](../../../sections/09-part-c---kernel-extension-specifications/104-c-38---construct-comparable-ways-to-obtain-one-result.md#c3841---follow-the-seven-step-same-result-sequence). What must each party supply? If the choice turns on [how to obtain an engineering contribution](32-syse-24---choose-how-the-project-will-obtain-a-needed-engine.md#syse2442---construct-alternatives-by-changing-what-is-supplied), follow that contribution into use. Bring the consequences of each option to the decision in `C.11`.

   **What can the intermediary carry?** Pass the jobs the platform must support through the proposed interface. Vary both what practitioners supply and what they need done with the same input. For instance, the same part may call for inspection of different features. Which jobs could look the same to the provider? Can the provider handle each job when fully informed? If not, revisit the means of production and the commitments already made. For a guarantee, [can one permitted procedure serve all the jobs the provider still cannot tell apart in time](47-syse-26---design-a-supported-platform-use-path.md#syse2642---bound-the-supported-interaction)? If not, carry the missing distinction through the interface, arrange timely interpretation of the original or use another route. Work back from the checks needed later. Can you trace the supplied item to the applicable design, inputs, configuration and provider? A retained identifier may suffice if someone can and may resolve it in time. Which checks will still be due after support ends? Will the evidence you may keep suffice then? If not, obtain the missing evidence while you can or arrange continued access.
7. **Make the change only if your task includes it and you have authority.** [Check the changed platform](33-syse-3---plan-the-next-system-realization-action.md#syse344---how-far-back-should-we-trace-the-means-of-production) under the intended conditions and follow its output into the work it supports. Record the performing Agents,
   assignments when relevant, Methods, temporal extents, results, actual transformations, resulting configuration,
   and evidence. A decision record does not change the platform. When the current arrangement is retained,
   continue to the readiness or use assessment needed for your purpose without creating development Work.
8. **Assess readiness before use.** Work through the planned tasks with the access, permissions, provider support and capacity available when each will need them. For a shared resource, find which demands can coincide. What becomes available to the next team when the first finishes? What still counts against a cumulative allowance? Check both limits where they apply. Would moving the work to another time help? If the team relies on a fallback, can it detect the loss, switch and finish in time? Use an adequate current assessment or give the supported answer with its evidence date, period of validity, limits and reasons to stop.
9. **Establish actual use.** Use an adequate existing assessment or identify what work took place and how the platform, practitioners and providers contributed. Distinguish evidence that a resource was available from evidence of its use. When a provider returns a result, establish which platform it used if this matters to the question or decision. What ties that run to that unit or service? For [evidence from records](38-syse-13---establish-configuration-identity-variants-and-effe.md#syse1344---use-a-record-for-one-configuration-dependent-claim), check what each identifier meant at the time. A model number alone may leave the unit unknown. To assess total effort, include the work that moved between the team and the provider. For repeated work, [how much additional support would cancel the gain](61-syse-39---decide-whether-and-how-to-reduce-the-total-burden.md#syse3943---compare-whole-task-alternatives)? To assess a change in software delivery stability, identify deployments in comparable periods. Match each to any immediate intervention it required and, separately, to any production incident that prompted it as an unplanned response. Count both groups per period and divide each by all deployments in that period when the total is positive. Compare recovery times and [the effects on the work the software supports](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3641---define-the-subject-and-the-good-task-result). Seek further observations of delay, error, rework, recovery, evidence continuity or the engineering result when what you could learn or decide justifies the cost and delay, or a separate obligation calls for them. Keep this assessment distinct from readiness.
10. **Return and reopen locally.** State what the evidence supports for each question or decision—for
    example, capability, condition, participation, provision, use, failure, or platform-change claims. Reconsider only
    the claims affected by a changed Work, Method, practitioner population, configuration, provider, condition,
    evidence basis, or consequence for the project system-of-interest.

Platform development, practitioner work, support and changes to the project system can overlap. Base a claim about a platform's participation on what it did in the work in question. Later observations can inform subsequent reliance.

#### SYSE.12:4.2 - Record the Result

| Field | Required content |
| --- | --- |
| practitioner use | Agents or population, Work family, Method, subject, result, configuration, interval, and question or decision. |
| platform and providers | Actual platform System and selected parts, provider Agents and Systems, interfaces, resources, configurations, and future candidates kept as plan or description content. |
| capabilities | Practitioner capability demands and each platform or provider capability holder, Work family, envelope, measures, qualification window, currentness, and evidence. |
| conditions and relations | Conditions used by the case, such as access, performance, evidence continuity, support, exception, fallback, cost, or resource conditions; each relied-on participation, provision, availability, resource-use, promise, or other governed relation. |
| alternatives and change | For a choice of arrangement, the complete arrangements compared, deciding Agent, authority, accepted losses, disposition and grounds. For an actual change, the work and transformation that produced the resulting configuration. |
| pre-use readiness | For a pre-use decision, the assessment of capability and conditions supported before practitioner Work, with evidence cutoff, currentness window, limits, fallback and stop. |
| observed use | Work performed, actual contributions of the platform and providers, observed burden and results, what these establish and any decision they inform. |
| return and reopen | Conclusions for each question or decision, their limits, and the change that reopens each one. |

#### SYSE.12:4.3 - What Changes in Practice

Before investing in a platform, identify the result practitioners need, the Work they would perform to produce it and what you could observe about that Work. Engineers can improve a shared enabling System while distinguishing practitioner, platform and provider capabilities from the Work performed, the platform’s participation and
evidence of its contribution. Operations, organization change, administration, application-profile engineering and decisions about the project system-of-interest
retain their own scope.

### SYSE.12:5 - Worked Case: Platform Support for Flood-Pump Integration

This example illustrates how to decide what a team can repeat with a changed platform and which operations still rely on a provider. Engineers integrating a flood-pump controller reconcile identifiers among the model build, hardware-in-the-loop bench, controller configuration and evidence repository by hand. One missed link delays integration and makes recovery difficult.

The actual engineering platform includes the model-build System, bench, and evidence repository in configuration
C4. A support Agent provides recovery Work but is not made a part of the platform merely by supporting it. A
platform description records the structure; it is not the platform System.

For the next controller-integration campaign, each candidate must return evidence tied to the same model,
controller and bench configurations, preserve access to that evidence, and permit recovery after an interrupted
assembly. The competent incumbent records and checks the correspondence manually. It can produce the
required result; the observed missed link and repeated copying across revisions are reasons to compare a repair.

Where does the link go missing? The engineer copies the model and controller identifiers into the trial evidence after the run. The original identifiers are available at run time. Capture the association then, or check the transcription later if the originals remain available and can still be traced to that run. The engineers compare retaining that arrangement, strengthening its manual correspondence check, adding
configuration-and-evidence links, replacing the bench, and obtaining bounded evidence-provision Work from
another provider. Strengthening the manual check avoids maintaining new bindings but leaves reconciliation in
each attempt. The linking option carries identifiers from their originating configurations into the assembled
evidence; it removes repeated copying but requires a provider to maintain the bindings when formats or
configurations change. Bench replacement would require requalification; no identified bench limitation makes
that work necessary for this repair.
An outside provider returns a bench record with a run number but no model identifier. Its lookup service closes before the recheck. The team cannot export the table. Could it look up this run now and keep a verifiable link to the model used? Here the terms forbid retaining any such link from the lookup, and no independent record ties the model to the run. Compare extending access with obtaining linked records the team may retain and recover. For the local linking option, keep the manual fallback.

The authorized Agent chooses the bounded linking change because revisions recur during this campaign and
preserving correspondence at evidence creation addresses the observed failure. The platform team agrees to maintain the bindings for this campaign and the support provider confirms the recovery arrangement. Retaining the manual arrangement could be preferable for an infrequent
job with adequate checks and support. This choice predicts a useful repair; its total burden advantage remains
to be assessed.

The platform engineers configure identifier bindings, repository links and recovery hooks. They record their work and the change from C4 to C5 in the continuing platform. To check readiness, the engineers simulate loss of repository access during evidence assembly. In this example the support provider restores the repository and the integration team uses the restored records to recover the correspondence between the run and its inputs. The team also demonstrates the manual check. The support provider has agreed to cover the planned integration shifts and has reserved a recovery team for them.

The readiness assessment, issued after the exercise and before controller integration, states that:

- C5 is current and the team has access to the bench and repository in the tested configurations,
- the links have passed the correspondence checks,
- for the interruption exercised, the team can recover with the provider's assistance and can check correspondence manually, and
- work that depends on recovering an automated repository export still has to wait.

Could the integration team undertake the same work on a shift without that provider? Its manual check needs the original records. If an outage makes them inaccessible, the team needs a way to restore access in time. It could arrange coverage for that shift, obtain another usable copy or develop and demonstrate its own restoration capability. Which is worthwhile depends on when the evidence is needed and how often the team expects to work without support.

For an example of sizing shared support, suppose two integration teams could lose access together. After allowing for detection, dispatch and the teams’ own checks, both need access restored within an hour. The provider offers one crew. In this comparison each restoration occupies the crew for 40 minutes. Restoring a common repository once would suffice if it gives both teams access to the right records. If each team needs a separate restoration, either team can go first, but the other regains access after 80 minutes. Before extending the agreement, the teams can ask for a second crew or arrange independent access for one team. On completion the crew is free again. If the agreement also limits total hours, the work done still counts against that limit.

During later controller-integration and flood-discharge trial Work, engineer Agents use the C5 platform while
its model-build, bench, and evidence-store Systems provide their named functions. The observed relations support
platform participation in those Work occurrences; they do not assign the engineers' Work to the equipment. The
supplier's fixture-fabrication Work uses another arrangement, so the same participation claim does not apply
there.

Suppose both trials passed. On the bench the controller issued the start command in time. In the discharge trial, flow reached the required level in time. How much time could a faster pump alone save? Does the discharge record give the time of the command? The bench delay was for a different start. Suppose the flow must come from this start and the replacement would have to wait for the command at the same instant. It can save at most the interval from the command to the required flow. For a larger gain, try an earlier command or another source of flow. Even within the bound, check what the proposed pump can do under these conditions. If the command time is missing, could the platform record level, command and flow on a common clock? The next run would answer for that start.

For equivalent controller runs with the same evidence and checking tasks, the engineers spent six person-hours assembling the evidence manually and two and a half with C5. Recovery from a repository outage took 45 minutes,
and the export gap remained. The engineers have yet to measure the platform team's work of maintaining the bindings
on the same basis. These two assemblies differed by three and a half person-hours. To predict a saving from C5 across the campaign, account for other differences between runs and for the expected mix of tasks. To assess total Work, compare
the arrangements over the same campaign, counting provider and practitioner effort on a comparable
basis. The outage duration alone does not measure recovery effort.

For each kind of run estimate the hours saved per run and multiply by the number expected. Add those savings and compare them with the extra maintenance and recovery effort over the same campaign. Count shared work once. If the bounds leave that open and no further measurement is due or worth making, leave total savings undecided. May the team rely on C5 with that uncertainty? If the additional work equals or exceeds all the savings, the prediction of lower total effort fails. The verified links and completed integration
remain established. These constructed observations support this case and can inform later decisions.
Earlier reliance must be judged on the evidence then available.

**Countercase.** A repository and continuous-integration server are installed, but no practitioner Work,
participation, provision, or engineering result is observed. Record the installed Systems and the proposed
enabling arrangement; do not infer platform capability or adoption from installation.

### SYSE.12:6 - Bias Annotation

Software platform practice contributes self-service, configured defaults, fast feedback and product care.
Vendor catalogues and team-topology literature can make a tool or team appear to be the whole platform. Physical
and cross-domain engineering also relies on Systems such as laboratories, manufacturing cells, configuration
and calibration Systems and evidence stores, as well as on provider Work and recovery
arrangements.

Use publicity, university coverage, procurement, installation, usage counts or satisfaction only for the claims
each can support. When measuring broad prevalence or causal effect is too costly, explain what the
best available cases establish, what kind of evidence they provide and where its limits lie.

### SYSE.12:7 - Conformance Checklist

- [ ] Practitioner Agents or population, Work, Method, result, configuration, interval, and question or decision are
      named.
- [ ] Source-local *service* wording is interpreted for the claim being made, such as capability, provision,
      or participation.
- [ ] Capability holders and envelopes are supported, and each direct relation states its participants and
      conditions.
- [ ] For a design or retention decision, the comparison includes the credible alternatives that could change it and records authority and accepted losses. For an assessment of one or several work families, the evidence covers the separate or combined practitioner results requested. Where work must be repeated, check the help available on those occasions. For shared support, check which teams can use one result and whether the provider can perform the remaining work in time, including during recovery. Account for overlapping demands and any limit on total use over the period.
- [ ] Platform-development Work, actual transformation, resulting configuration, and evidence remain distinct.
- [ ] A readiness assessment uses only evidence available before practitioner Work.
- [ ] A later use assessment identifies actual participation or provision and cannot justify the earlier reliance
      retroactively.
- [ ] Practitioner burden, recovery, evidence continuity, and results involving the project system-of-interest
      can reopen the affected platform claims.

### SYSE.12:8 - Common Failures and Repairs

| Failure | Repair |
| --- | --- |
| Treat a tool list as the platform | Identify actual Systems, selected structure, capability holders, interfaces, resources, configurations, and participation or provision relations. |
| Treat a platform team as the platform System | Identify the Agent performing platform Work and the changed enabling System separately. |
| Treat availability as use | Trace the result to the work that produced it and the platform involved. If a provider supplied the result, establish which platform it used before crediting the platform with a contribution. |
| Use later evidence to justify earlier reliance | Keep the pre-use readiness assessment and later use assessment separate, with their evidence windows and update relation. |
| Treat satisfaction or adoption as engineering value | Follow the change through the work. Bound the gain it could deliver and include any effort shifted to the provider (§4.1, steps 4 and 9). For actual effects on effort, delay, error, rework, recovery, evidence continuity or the engineering result, start with existing records. Seek further observations when due or worth the cost and delay. |
| Treat a golden path as the Method | Follow the recommended procedure through a real or proposed job. At each step match the information, tools and help available then to what the practitioner needs to proceed or recover. Where they fall short, look for another route. For actual use, establish from the record what the practitioner did. Keep the instructions separate from the method and its use. |
| Let the platform provider decide matters outside its authority | Return each decision—such as practitioner assignment, release of the project system-of-interest, assurance, organization, or operations—to the Agent authorized for it. |

### SYSE.12:9 - Consequences

This move exposes hidden dependencies and practitioner burden and can reduce repeated integration and evidence Work. Account
for any continuing maintenance, support, configuration, observation or recovery required by each arrangement, including any
extra Work introduced by the change. Shared capabilities can create coupling, provider monopoly or concentrated failure,
so preserve profile branches and fallbacks where those risks matter.

### SYSE.12:10 - Rationale

Engineering capability is a holder's ability to perform a named Work family or produce a result class within a
declared envelope, measure set, qualification window, and currentness condition. A chosen Method may constrain
that envelope or be tested for fit, but it is not the capability's target. A platform is useful only through
actual relations to practitioner Work. Engineers can make and assess claims about the platform's architecture,
configuration, evidence, use, and evolution for that Work.

### SYSE.12:11 - SoTA and Source Use

**Which enabling arrangement should support this engineering Work, and what justifies retaining or changing it?**
DORA starts with a common task. How little could you offer that would improve it? With CNCF’s approach, ask how little the platform itself must implement over existing provision. These choices can differ. One small improvement may require changes to several tools; a common interface can support many tasks without replacing those tools. Start there for internal software when the resulting arrangement covers the work.

Where software, equipment and provider work must fit together, follow what crosses each interface. In manufacturing, can a simpler order form serve the common job yet hide what to inspect on another? Moving processing to the provider can spare repeated work but leave a later check impossible. Try sharing the earlier measurement instead, or having the provider perform the later check. Qualify the contributions and the connections you rely on, including the right and ability to recover the evidence when needed. Separate readiness from observed use. Revisit the claims that depend on a changed export or support arrangement. The pump case illustrates how to keep the link between a run and its configuration verifiable; it does not establish superiority over direct provision.

The serious local alternative is to retain competent provision or repair its manual interaction without
developing a shared platform capability. It avoids new binding, interface and support obligations and can win
for infrequent or highly variable Work. Pursue a dependency across providers when it could change the choice enough to justify the work or you must establish it. If the direct source treatment or incumbent already
carries those distinctions adequately, reuse it.

| Source and comparison role | Disposition and practical consequence | Limit |
| --- | --- | --- |
| DORA, [Platform engineering capability guide](https://dora.dev/capabilities/platform-engineering/), updated 12 January 2026; “How to implement quality internal platforms,” especially “Design for extensibility.” A direct software-practice candidate. | **Adopt** task-oriented product development, a minimum useful offering, clear task feedback and extensibility. This selects the narrow improvement and supported interaction reached through `SYSE.25–SYSE.26`; extensibility returns to `SYSE.27`'s interface and contribution work. | Guidance for internal software platforms does not qualify a laboratory or manufacturing Method. |
| [CNCF Platforms White Paper](https://tag-app-delivery.cncf.io/whitepapers/platforms/), “What is a platform,” “Attributes of platforms,” “Attributes of platform teams,” and “Enabling platform teams.” A provider-composition candidate. | **Adopt** a thin, composable offering over capable providers and supported user entry. **Adapt** the division of provision in :4.1 steps 2–4: trace what each system and provider supplies to the same job, including during recovery. In §5 this distinguishes the bench and repository from the agent who restores access. | The cloud-native arrangement is a supported alternative, not a required organization for every engineering profile. |
| DORA, [State of AI-assisted Software Development](https://dora.dev/research/2025/dora-report/), v2025.2, platform chapter pp. 66–72 and methodology pp. 113–131, with the [p. 70 correction](https://dora.dev/research/2025/errata/). Evidence limiting a one-sided benefit claim. | **Adopt** the need to examine task experience alongside delivery instability; **reject** an inference of universal causal benefit from the reported associations. Use [DORA’s software delivery metrics](https://dora.dev/guides/dora-metrics/) in step 9 to distinguish deployments needing intervention from unplanned deployments after production incidents. Faster recovery might mask more failures. The two assemblies in :5 cannot establish a change in failure rate. | Survey and qualitative evidence does not compare all engineering arrangements or establish a cross-domain platform organization. |
| Tolio, Monostori, Váncza and Sauer, [Platform-based manufacturing](https://doi.org/10.1016/j.cirp.2023.04.091), CIRP Annals 72(2) (2023), 697–723; §§1–2.3, 6.1.1 and 6.3.1–6.3.3. A manufacturing alternative and transfer limit. | **Adapt** its different provider/participant arrangements, input-interpretation burden, traceability and data-use conditions into the alternatives in :4.1 step 6. In :5, the engineers must be able to establish which configuration a record belongs to when they need to check it. For injection moulding, [Protolabs](https://www.protolabs.com/inspection-reports/) distinguishes checks against the model from inspection of features the customer marks on a drawing. Preserve the inspection choice as well as the geometry. | Standardized input can exclude needed variation. A manufacturing network does not supply the professional Method or qualification of each physical operation. |

In :4.1 step 6, this means comparing complete arrangements for the same result and period, including continuing
provider Work. The case in :5 selects identifier links while accepting their maintenance obligation and keeps
the measured difference between the two assemblies separate from an unmeasured total-burden claim. Keep what was known before use distinct from what later observations establish.

Reopen the affected choice when a changed input or provider breaks the relied-on correspondence or access,
when comparable continuing burden reverses the accepted trade-off, or when a supported alternative supplies
the same result with fewer obligations. Reopen the cross-profile synthesis only when a new use or comparative
source defeats the particular dependency or evidence distinction being carried across profiles.

### SYSE.12:12 - Relations

- `SYSE.25`–`SYSE.29` construct the bounded improvement, supported interaction, interface/contribution change,
  control placement, and migration results named above. Use the relevant Method when its result is missing.
- `SYSE.30`–`SYSE.41` supply the selected service-software professional Methods. Apply each result to the
  platform capability and practitioner task for which its conditions and evidence hold.
- [SYSE.8](29-syse-8---develop-an-integrated-offering-and-provider-concept.md#syse84---solution) develops the offer and the means to fulfil it. [C.38](../../../sections/09-part-c---kernel-extension-specifications/104-c-38---construct-comparable-ways-to-obtain-one-result.md#c3841---follow-the-seven-step-same-result-sequence) compares ways of obtaining the service. [SYSE.24](32-syse-24---choose-how-the-project-will-obtain-a-needed-engine.md#syse2442---construct-alternatives-by-changing-what-is-supplied) applies to obtaining the engineering contribution. `SYSE.18` handles integration across independent decisions.

- A compatible `SYSE.15` result supplies a bounded Method repertoire and applicability limits; it neither selects
  nor enacts the platform Method.
- A compatible `SYSE.20` result supplies Method, Work, enablement and conflict structures. Follow the enabling relations to find what the work depends on. Use :4.1 to decide whether to change the platform.
- `A.2.2` governs holder-dependent capability. `A.6.P:4.11a` recovers *service* wording into promise, capability,
  bearer, dated Work, participation or provision relation, condition, and evidence claims without creating a
  generic service object.
- `A.15.1`, `A.2.1`, and `A.3.1` distinguish Work, assignment, and enacted Method. `A.3.4` distinguishes actual
  transformation, `A.15.PROD` claimed result production, and `A.22` descriptions of selected platform structure.
- For a `SYSE.11` decision before integration, use the readiness evidence for what can be supplied in time. To establish what actually participated or was supplied during integration, use observations of that work. Judge the earlier decision on what was known at the time.
- Neighboring DPFs supply Methods for Organization Change, Operations, Administration, application-profile engineering, security, safety, law, finance, procurement and governance. When one of these contributions requires a decision, follow the applicable delegation, agreement or rule to whoever can make it.

### SYSE.12:End
