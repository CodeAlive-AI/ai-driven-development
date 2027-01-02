## F.11 - Distinguish Method, MethodDescription, Work and Outputs

**“Start with what the reader needs to establish about a way of working, its description, its performance or its outcome. Follow the relations that answer that question.”**

**Type:** Architectural pattern.

> **Status:** Stable

**Builds on:** E.10.D1 **Recovering What “Context” Means in Use**; A.3, A.3.1, and A.3.2 for `U.Method` and `U.MethodDescription`; A.13 for actual-performer admission, then A.15 and A.15.1 for dated `U.Work`; C.2.1 for the identity of each claim-bearing episteme or report.

**Coordinates with.** F.0.1 and F.17 for exact source-local meaning and an optional durable cell; F.4 for local system-role-kind descriptions; F.5 for naming; A.2.1 for system-role assignment and F.6 for precise performed-Work attribution; F.9 only for an actual relation between distinct local meanings; F.10 for status and windows; B.1.5 for Method composition and Work enactment.

**Aliases (informative).** *Method, description, Work, and control-output split*; *design and run distinction*.

### F.11:1 - Intent & applicability

**Intent.** Give the reader four practical questions that prevent common category errors:

1. What **`U.Method`**, the way of doing, is meant?
2. Which **`U.MethodDescription`** concerns that Method alone and makes a substantive claim about it, even just a precondition? Which edition, if any, did the performer use?
3. What dated **`U.Work`** occurred?
4. Did that Work produce a domain-specific output that matters to this claim?

These questions are a reading aid, not a universal four-kind ontology. The fourth answer is whatever value and relation its direct control or transformation pattern defines; F.11 does not mint a universal `U.Actuation` kind.

**Use this when.** A sentence risks mixing a way of doing with its specification, a design with an occurrence, an approved description with evidence of results, or a Work occurrence with one of its outputs.

**Do not use this when.** The statement already names one exact value and direct relation unambiguously. F.11 does not prescribe files, tools, workflows, or a generic fact-transfer relation.

### F.11:2 - Problem frame

1. **Design-time and run-time blur.** A BPMN process description is cited as though it happened.
2. **Description mistaken for result.** Approval of an SOP is treated as proof that later Work met a target.
3. **Work mistaken for output.** A log of setpoints is treated as the whole Work occurrence.
4. **Word drift.** *Activity*, *task*, *execution*, *process*, and *command* change meaning across sources.
5. **Agency blur.** A Method or description is said to act, or a vague “System-in-Role” replaces the actual System, local system-role kind, assignment, Work, and performed-Work attribution.

### F.11:3 - Forces

| Force | Tension to resolve |
| --- | --- |
| **Fidelity and didactics** | Keep the four questions memorable without inventing four universal kinds. |
| **Reuse and locality** | The distinctions recur across disciplines, while each source-local expression retains its own meaning. |
| **Evidence and approval** | A description may be approved, but evidence about Work outcomes remains separate. |
| **Occurrence and output** | Work and a control output may co-occur without being the same object. |

### F.11:4 - Core idea (didactic)

Use the questions that bear on the receiving task. Reading the procedure can settle what it prescribes. To find what a team achieved by using the procedure, start with the outcome in question. Which contributions did the procedure require (§6.1)? Trace what the team actually did and what it used from elsewhere (§§6.3–6.4). For the whole job or the part in question, check which Method that Work enacted. Check use of a particular edition separately when it matters (§6.5).

* **Method — the way.** A.3 and A.3.1 govern the way of doing, such as a welding technique.
* **MethodDescription — the description episteme.** An episteme is a `U.MethodDescription` only when A.3.2 finds one admitted Method as its exact `EntityOfConcern` and at least one substantive claim about that Method as a way of doing.
* **Work — the occurrence.** A dated occurrence is `U.Work` only after admission under A.15 and A.15.1. Work is the occurrence itself, not a record of the occurrence; a record or report is a separate episteme or carrier.
* **Control or transformation output — if present.** Identify the output under its direct pattern and relate it to the Work only when that relation obtains.

F.11 allows the plain sentence “this MethodDescription describes the Method” as shorthand for that A.3.2 constitution and membership judgement. It does not add a binary description relation.

Several epistemes may each have the same Method as their exact `EntityOfConcern`; one episteme may concern one admitted composite Method; and one document or publication may present several separately identified epistemes. One MethodDescription episteme cannot have several Methods as its `EntityOfConcern`.

Every admitted Work enacts at least one Method. To claim that it enacted the Method in question, identify that Method and the performance history supporting the claim. Recover the actual performer through A.13 and admit the Work independently under A.15.1; add F.6 only when precise attribution to the same obtaining assignment is needed.

A claim that a System or Work used, followed, deviated from, conformed to, or relied on a particular MethodDescription edition is separate. Cite the pattern that defines or tests that claim; use A.10 or B.3 for evidence reliance, and return A.6.RCD `missing-governor` when no current pattern supplies the needed relation after its participants and sentence are explicit.

### F.11:5 - Minimal vocabulary

* **Method** — a `U.Method`, the way of doing.
* **MethodDescription** — an episteme whose exact `EntityOfConcern` is one admitted Method and which makes a substantive claim about it, such as a precondition (A.3.2).
* **Work** — a dated `U.Work` occurrence.
* **Control or transformation output** — the exact signal, command, value, output, or changed entity defined by the direct domain pattern when the case contains one.
* **Description use** — the exact claim that a System or Work used, followed, interpreted, or departed from a MethodDescription; do not assume one universal relation.
* **Enactment** — the exact relation between Work and Method under B.1.5 and A.15, when supported.
* **Performed-Work attribution** — F.6 `performedUnderAssignment` between already admitted Work and the same obtaining assignment recovered through A.13; the actual performer is the assignment's holder, not a third relation participant.
* **Window** — the time or condition envelope used by an F.10 status or evaluation claim.

### F.11:6 - Solution — four questions

#### F.11:6.1 - Which way of doing?

Work back from the intended result or the condition the method should maintain. If you have only a trace of what happened, pick an action and recover what the performer could tell before acting. Use A.3.1.MR §4.2 to propose and test a possible rule. To consider replacing a submethod, follow what it supplies to the operations that need it. Vary that contribution and trace the consequences for the whole, including any required way of obtaining it. Retain the conditions a replacement must meet. Try the proposed replacement with what each performer will actually have when called on to choose. For a promised guarantee, follow every permitted outcome into the remaining work, including what happened to the time, materials and options available there. If a later choice is due, start before the replacement commits any of those resources. Does that preparation still leave every promised option open until the chooser can act, even if the same performer decides again? An external supplier can provide a result that the method uses. Identify the supplier’s own method as a constituent only when the construction of the whole includes it. Use B.1.5.CM when the boundary is in question. Do not identify it merely by a file name, notation, or local expression. If a stable method kind or composition is claimed, use A.3, B.1.5, and any required kind pattern.

#### F.11:6.2 - Which description?

Name the episteme, the one admitted Method that is its exact `EntityOfConcern` and a substantive claim it makes about the way of doing. Give the edition when it matters.

Several epistemes may each concern the same Method. One episteme may concern one admitted composite Method, while a document or publication may present several separately identified epistemes; one MethodDescription episteme never has several Methods as its `EntityOfConcern`.

Saying that the episteme *describes* the Method is A.3.2's plain shorthand for this membership judgement. Approval is a separate claim. To use it as evidence of performance or success, establish what had to be shown for approval and whether those grounds held for the Work in question (F.10 §4.7).

#### F.11:6.3 - Which Work occurred?

For every claimed actual performer, recover the A.13 core: the admitted System, local agential system-role kind and classification, obtaining assignment, and the scope, situation, window and evidence needed by the claim. A.15.1 then independently admits the dated Work.

For a claim about how several performances made up a job, identify the contribution of each to that same occurrence. A result from earlier work can be used again without its production being part of the later job (B.1.5.EW). Use F.6 only when this account needs precise assignment-bound attribution through that same assignment; a missing attribution alone leaves independently admitted Work intact. Recheck a consumed admission premise and its dependent conclusions if the same finding invalidates it, as F.6:4.2 requires. Do not replace these objects with a behavioural “mask” or a `System-in-Role` pseudo-object.

#### F.11:6.4 - Which output matters, if any?

Start at the result the question concerns. For each operation trace what it receives and what it supplies. The same value may be the output of one operation and an input to another (§11.2). Trace what the performer supplied and, if relevant, whether it reached the recipient. For a command, check the point of issue. To check the response, trace the command to the affected system and inspect what happened there (§12, step 8). To attribute the change to this command, check what else could have produced it and what would distinguish the explanations (C.28). Name the signal, command, setpoint, transformation output or resulting value that the evidence links to this Work. State how it relates to the Work under the direct control or transformation pattern. Some Work has no control output; the fourth question does not require a universal output kind.

#### F.11:6.5 - Which evidence and status claim?

Keep approval or validity claims about a MethodDescription distinct from observations of Work and verdicts about Work outcomes in a window. For conformance, recover the requirements in force at the time, including alternatives and exceptions. Compare what they required in the circumstances with what the performer did. For actual use of a particular edition, trace what reached the performer in time and how it informed the work (B.1.5.EW §§4.2, 4.4). Several editions can prescribe the same action. State which findings the evidence supports. For each claim use the rule that tests it. If no such rule exists after the claim has been made explicit, return A.6.RCD `missing-governor`. Use C.16 for observations and measurements, A.10 for evidence use and B.3 for a named assurance claim, and F.10 and F.12 for status or promise evaluation.

### F.11:7 - Source-local harmonisation map

Use the following examples as prompts for recovering local meanings. They do not declare identities.

* **SPEM and ISO 24744:** inspect whether a selected *task definition*, *activity definition*, or process description denotes a Method, a MethodDescription, or another value in that exact passage.
* **BPMN 2.0:** a process diagram is ordinarily a design description; do not call it the Work that later occurred.
* **PROV-O:** an Activity is a time-bounded occurrence under the PROV scheme. Do not identify it with `U.Work` by label; when a report uses that source-local claim for a Work occurrence, state the exact semantic or representation relation established for the case.
* **IEC 61131-3:** distinguish the runtime task execution, the program or program description, and output commands or setpoints.
* **SOSA/SSN:** an Observation and its Result provide measurement structure; reporting on the Work does not make either one the Work.

Use F.17 only when these local meanings need stable addresses. Use F.9 only if an actual semantic relation between two exact local meanings must be stated. A relation between a description and Work, or between Work and an output, belongs to its direct pattern rather than to a generic Bridge.

### F.11:8 - Invariants

1. **Method and description distinction.** Apply A.3.2 to the episteme’s exact subject and substantive content (§4). Saying it *describes* the Method adds no binary relation.
2. **Occurrence distinction.** Work is an actual dated occurrence, not its plan, report, record, or output.
3. **No universal actuation kind.** A control or transformation output is typed and related under its direct pattern.
4. **Supported enactment.** Assert that Work enacts a Method only when the exact relation and its basis are established.
5. **Explicit description use.** MethodDescription use, following, conformance, deviation, interpretation, and reliance are separate claims under their defining or testing patterns; absent such a rule, return A.6.RCD `missing-governor`.
6. **Exact agency.** Each claimed actual performer has the A.13 core, including the obtaining assignment, before independent A.15.1 Work admission. F.6 is required only for precise assignment-bound attribution; no vague `System-in-Role` substitute.
7. **Evidence separation.** Approval of a method description can establish the approval itself. A conclusion about performance of the method described or its outcome requires evidence bearing on that further claim.
8. **Source-local wording.** Ambiguous expressions are recovered with F.0.1; F.9 is conditional on a real relation between local meanings.

### F.11:9 - Micro-examples

For each dated Work named here and in §11, take independent A.13/A.15.1 admission as a case premise. Its actual performers and obtaining assignments are recovered through that basis. Add F.6 only when a case also needs precise assignment-bound attribution.

1. **Data pipeline deployment.** Method: delta-load transformation. MethodDescription: the account of this transformation expressed by `etl_delta.py@v3` and its documented rules. Work: the nightly run on 2025-07-14. No control output is material. Approval of the description and measured rows processed are separate claims.
2. **Valve control.** To judge settling time, match the temperature history to the change, allowed band and persistence criterion. To establish tuning, look for the work of choosing the gains (§11.2).
3. **Clinical assay.** Robot commands are outputs. The batch verdict needs assay observations (§11.3).

### F.11:10 - Anti-patterns & remedies

| # | Anti-pattern | Symptom | Why harmful | Remedy |
| --- | --- | --- | --- | --- |
| **A1** | Design as occurrence | “The process achieved X” points to a diagram. | MethodDescription becomes Work. | Name the description and the actual Work separately. |
| **A2** | Approval as evidence | “Approved SOP, therefore target satisfied.” | A status about a description replaces outcome evidence. | Use observations of Work and the relevant evaluation relation. |
| **A3** | Work as record | `U.Work` is described as the record of an event. | Occurrence, episteme, and carrier collapse. | Keep Work actual; model report or record separately. |
| **A4** | Work = control output | A setpoint log is treated as the full execution. | Conditions, delays, and other Work facts disappear. | Name Work and its outputs separately. |
| **A5** | Universal Actuation | Every case receives an `Actuation` box or kind. | Domain-specific outputs are forced into a false umbrella. | Use the direct control or transformation pattern and actual output kind. |
| **A6** | Generic Bridge transfer | A Bridge is said to transfer facts between Method, description, Work, and output. | Different relation families collapse. | State MethodDescription membership, enactment, performed-Work, description-use, output, observation, or evidence claims under their own patterns. |
| **A7** | Source-word collapse | *Task*, *activity*, and *process* are interchanged by label. | Source-local claims vanish. | Recover exact meanings; use F.9 only for an actual semantic relation. |
| **A8** | Recipe as system role | A description is said to assign responsibility. | MethodDescription and system-role assignment collapse. | Use A.2 for the local system-role kind and A.2.1 for the assignment; F.4 only for a separately needed kind description and F.6 only for precise performed-Work attribution. A.3.2 governs the MethodDescription. |
| **A9** | `System-in-Role` shorthand | The acting participant is a mask-like pseudo-object. | System, kind, assignment, and Work attribution disappear. | Name those four claims separately where material. |
| **A10** | Retroactive description | A new description version is assumed to change past Work. | Historical occurrence claims become unstable. | Keep the edition used at the time identifiable. Correct an earlier account when new evidence warrants it. |
| **A11** | Signal-only compliance | Commands are treated as proof of outcome. | An intended effect is taken for an actual one. | Check what issuing the command itself settles. For a later effect establish what happened (§12, step 8). |
| **A12** | MethodDescription as kind | A description vocabulary is treated as a taxonomy of Methods. | Description and kindhood collapse. | Establish any kind claim through C.3 and A.3 and keep the description separate. |

### F.11:11 - Worked examples

#### F.11:11.1 - ML service rollout

* **Method:** canary deployment strategy.
* **MethodDescription:** CanaryGuide-v3 specifies traffic slices and the reusable rollback rule. Tuesday's WorkPlan selects that edition and reserves a rollout window.
* **Work:** two dated canary deployment occurrences.
* **Outputs:** traffic-shifting commands, if material to the claim.
* **Agency:** the deploying System and its A.13 core, including the exact local agential kind, classification and obtaining assignment, are part of the independent Work-admission premise. Add F.6 only for a precise attribution through that same assignment. Any responsibility claim keeps its own governor.
* **Evidence:** latency and error-rate observations about the Work; the plan’s approval is separate.

Tuesday's effective plan selects CanaryGuide-v3. The guide requires restoring the prior traffic share when a declared threshold is crossed. To check conformance in that event, establish the crossing and compare the actual allocation afterwards with the required share and timing. If the previous guide gives the same instruction here, restoration alone leaves open which edition the engineer used. A second rollout may reuse its traffic decision if that decision actually determines the later allocation. Both deployments can also use the same guide independently. F.12 evaluates the service promise from outcomes in its stated window.

#### F.11:11.2 - Industrial furnace control

* **Method:** PID with feed-forward.
* **MethodDescription:** the account of this control method in the program description. Check separately whether the tuning sheet describes this method, explains how to tune it or just records settings.
* **Work:** the PLC cycles from 18:00 to 18:30, using the recorded gains, setpoint and measured temperature.
* **Outputs:** PWM valve-duty commands from this loop. Its input setpoint can be an output of an identified higher loop. Attribute a tuning result to the work that selected the gains.
* **Evidence:** temperature observations and their scale and unit basis.

If the IEC task expression and a PROV Activity expression are related for reporting, state that exact F.9 relation and loss. It does not create the Work-to-output or evidence relations.

#### F.11:11.3 - Clinical assay

The Method is ELISA, its MethodDescription is kit IFU v7, and the Work is the assay run on batch B217. In this run the robot issued commands. They are outputs. Absorbance observations support the quality verdict. Any deviation from the IFU is an explicit description-use or conformance claim, not a property inferred from the four-question layout.

#### F.11:11.4 - Incident response

The Method is triage-first incident handling; the MethodDescription is the playbook and diagram; the Work is the handling of INC-3421 from 09:10 to 10:02. The handling duration, 52 minutes, is computed from observations of that Work. Command invocations are included only if a direct control or transformation claim needs them.

### F.11:12 - Reasoning with the four questions

1. **Choose the subject from the question.** Which Method, description, Work or output matters, and does the reader need to know how some of them were connected? Use the defining relation to select the relevant whole or constituent.
2. **Keep design and occurrence apart.** A design claim does not establish a Work outcome.
3. **Check membership.** Identify the episteme’s one admitted Method as its exact `EntityOfConcern` and at least one substantive claim it makes about that Method as a way of doing. For this A.3.2 judgement, say that the episteme *describes* the Method.
4. **State enactment only when supported.** Name the Work, Method, and basis for the enactment claim.
5. **State description use separately.** Say whether and how the Work or performing System used, followed, deviated from, or conformed to the versioned description, and cite the rule that defines or tests that claim; if no such rule exists return the bounded missing-governor result. If the rule exists but the evidence leaves the question open, identify what would settle it (§6.5).
6. **Locate outputs.** Relate a signal or changed value to the Work through its direct pattern.
7. **Bind agency at the scale claimed.** Use A.13 for the performer of the job or the contributors whose work is in question and A.15.1 for the actual Work. To credit a participant with choosing the Method, determine which options or advice were supplied and what that participant chose. Use F.6 for a precise attribution of a contribution under its performer's obtaining assignment.
8. **Use evidence of the outcome in question.** Check who issued the command or approval and whether the rule gives that act the force of authorization. Follow it to a changed state, completed work or usable result only where the evidence or governing relation supports that further conclusion.
9. **Preserve history.** Use the edition that governed the action to judge conformance at the time. New information can correct our account of what happened.
10. **Recover words locally.** Use F.9 only when a relation between local meanings is part of the question.

### F.11:13 - Relations

**Builds on:**

- Use **A.3** and **A.3.1** for `U.Method`, **A.3.2** for `U.MethodDescription`, **A.13** for the actual-performer basis, and **A.15** and **A.15.1** for dated `U.Work`.
- Use **B.1.5** for Method composition and Work enactment, **C.2.1** for the identity of every claim-bearing episteme and report, and **E.10.D1** when vague *context* wording hides the actual source, scheme, scope, use, situation, or evidence basis.
- Use the direct transformation, observation, or control pattern when an output claim is made; F.11 creates no universal actuation kind.

**Constrains:**

- **F.4 and F.6:** a local system-role kind, its description, an assignment, and performed-Work attribution remain distinct from Method, MethodDescription, Work, and output.
- **F.5:** use distinct designations when one source expression hides different subjects. Add a Plain counterpart when the intended readers need it to recognise the same subject in terms they already know. Check which cases each name includes and excludes (F.5).
- **F.7 and F.9:** compare exact local claims or F.17 cells and cite F.9 only when a semantic relation obtains. A shared heading creates no identity, relation, or use licence.

**Used by.** Part C examples and the A.3, A.15, and B.1.5 method-and-work stack. Every MethodDescription membership judgement, enactment, performed-Work attribution, description use, observation, output, evidence use, or publication claim still uses the pattern that defines or tests it.

### F.11:14 - Migration notes

1. **Split conflated process.** Separate MethodDescription from actual Work; add only the exact relations the case supports.
2. **Repair statuses.** Keep approval and validity claims about descriptions distinct from Work-outcome verdicts and their windows.
3. **Expose actual outputs.** Replace a universal Actuation box with the precise signal, command, value, or transformation output and direct relation.
4. **Repair agency.** Replace `System-in-Role` or behavioural-mask language with the actual System and its A.13 core before independent Work admission; add F.6 only when precise attribution through the same obtaining assignment is needed.
5. **Version fences.** Preserve the description version actually used or referenced by past Work.
6. **Repair hidden transfer.** Replace generic Bridge language with MethodDescription membership or the direct enactment, description-use, Work, output, observation, evidence, or source-local semantic relation. Return A.6.RCD `missing-governor` instead of inventing a relation when no defining or testing rule exists.

### F.11:15 - Acceptance tests

#### F.11:15.1 - Static conformance

* **SCR-F11-S01 (four questions).** The statement identifies what its recipient needs to establish. Where the answer depends on several contributions, their connection at the required scales is recoverable. One identified value suffices for a request confined to it.
* **SCR-F11-S02 (Work actuality).** `U.Work` is an occurrence, not a record, plan, or output.
* **SCR-F11-S03 (no universal actuation).** Outputs are typed and related by their direct patterns.
* **SCR-F11-S04 (agency).** Every claimed actual performer has the A.13 core before independent A.15.1 Work admission; any precise assignment-bound attribution has its later F.6 basis through the same obtaining assignment.
* **SCR-F11-S05 (separate claims).** MethodDescription membership, enactment, description use, output, observation, and evidence claims use their defining or testing patterns and are not replaced by a generic Bridge or invented description relation.
* **SCR-F11-S06 (evidence).** The grounds concern the outcome actually at issue. Does this command or approval by this issuer constitute authorization under the applicable rule? A claim about subsequent execution or effects has grounds reaching those events.

#### F.11:15.2 - Regression

* **RSCR-F11-E01 (description update).** A later edition leaves past Work unchanged. Trace each claim of actual use to the instructions that reached the performer and guided that Work (§6.5). Agreement alone with an instruction shared by both editions cannot distinguish them. Evidence of which text was available and used may still settle the question.
* **RSCR-F11-E02 (source drift).** When wording changes, recheck the affected citations, F.9 relations and conclusions that relied on the earlier meaning.
* **RSCR-F11-E03 (status drift).** New statuses do not migrate between description and Work outcome without a new direct claim.
* **RSCR-F11-E04 (output growth).** Added output detail does not erase or replace Work.

### F.11:16 - Didactic distillation

> “Start with what the reader needs to establish. To recover the **Method**, follow how the result is to be obtained or the condition maintained. If you have only a record of actions, start at §6.1. A **MethodDescription** concerns that one Method as its exact `EntityOfConcern` and makes a substantive claim about it. A precondition can suffice. To establish what happened, trace dated **Work** to any control or transformation output the question concerns. For a claim about the edition used, check which instructions reached the performer and guided the work (§6.5). These are not four universal boxes. Work is the occurrence, not its record. MethodDescription membership adds no binary relation. Every admitted Work enacts at least one Method. Identify the Method or Methods supported by the performance history. Establish the A.13 performer at the scale claimed and independently admit the occurrence under A.15.1. For each contribution attributed to a particular assignment, establish the corresponding F.6 link. For an outcome, check what the governing rule and evidence establish. Use F.9 for a question about correspondence between distinct local meanings.”

### F.11:End
