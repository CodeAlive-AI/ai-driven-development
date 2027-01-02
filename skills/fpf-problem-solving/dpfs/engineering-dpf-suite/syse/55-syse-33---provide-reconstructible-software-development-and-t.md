## SYSE.33 - Provide Reconstructible Software Development and Test Environments

> **Status:** Stable

> **Normativity:** Guidance within the stated software-engineering use; examples are illustrative.

### SYSE.33:1 - Problem frame

Use this pattern when development or a test works only on one prepared machine, fails because of shared mutable state, or cannot be repeated after an environment is lost. Start with the named task and the conditions it needs, including the resources, dependencies, data and access that must be available.

Return a usable environment with the conditions and limits established for its task, drawing on a suitable existing result or on a representative execution. If a required resource, permission or data source is unavailable, describe what can still be reconstructed and identify the missing prerequisite.

Use an already adequate environment while it satisfies the task's conditions. Exact identity of every incidental machine property is unnecessary unless the task depends on it. This pattern concerns software development and test conditions, not the complete qualification of a physical laboratory or production process.

### SYSE.33:2 - Problem

A setup instruction can omit the package installed months ago, a manually altered service, a local credential or a shared fixture. Copying the machine then reproduces some of its history without explaining which conditions the task requires.

Infrastructure descriptions solve only part of the problem. A declared database is not its retained contents, a secret reference is not granted access, and a running machine is not evidence that the intended test can execute. Partial creation and configuration drift make these distinctions consequential.

### SYSE.33:3 - Forces

| Force | Practical tension |
| --- | --- |
| Fidelity and cost | A task needs representative conditions, not an unnecessarily expensive copy of every production component. |
| Isolation and cooperation | Independent attempts avoid interference while some integration questions require controlled shared dependencies. |
| Reconstruction and state | Replaceable infrastructure can be recreated; persistent information needs a separate retention and restoration basis. |
| Automation and authority | A mechanism may know the desired state without permission or capacity to produce it. |

### SYSE.33:4 - Solution

#### SYSE.33:4.1 - Define the environment for its task

Name the task, the software/configuration it exercises, its relevant dependencies, and the observations that will establish readiness for that use. Distinguish a local editing environment, a build worker, an integration test environment and a deployment target when the intended tasks, operating conditions or readiness criteria differ.

Recover the conditions needed for the claim from the applicable configuration, intended use, agreed operating limits and available records. Examine an actual attempt when behavior in use is at issue or a material dependency is still unknown. Identify the runtime and toolchain, resolved packages or images, network/service dependencies, resource needs, test data and access references. Separate relevant constraints from incidental machine history. Return any unresolved condition that could change what the test establishes.

Which outcomes must the test distinguish? Could the setup hide the difference? [Choose what to reproduce](55-syse-33---provide-reconstructible-software-development-and-t.md#syse3346---choose-a-fidelity-boundary-and-make-reconstruction-converge) and where to observe the effect. To test persistence, read the stored version afresh after the event it must survive ([§5](55-syse-33---provide-reconstructible-software-development-and-t.md#syse335---archetypal-grounding)).

A behavior test may need the same database semantics and fixture content on a machine with a different identifier. For a timing claim, also establish which load and resources the result covers. Keep the environment for the question it can answer.

#### SYSE.33:4.2 - Separate description, provision and information

Keep the desired configuration under a retrievable versioned identity together with the supported creation or reconciliation procedure. Name actual resources independently so that their current state can be observed and their ownership established.

Distinguish replaceable resources, persistent state, disposable fixtures and credentials. Use synthetic data or data explicitly permitted for this task. Supply credentials through the authorized access mechanism; a reference can be retained without exposing the secret itself.

Decide which information may be discarded, which must be retained, and what a reconstruction is expected to restore. If continued use depends on preserved data, obtain the relevant recovery result through SYSE.34 or the qualified storage Method. Recreating an empty database does not satisfy a promise to restore its former contents.

#### SYSE.33:4.3 - Choose a creation and change mechanism

When selecting a provisioning mechanism, compare the available arrangements under the actual resource and operating conditions. A push procedure can be adequate for a bounded short-lived test environment. Continuous reconciliation may help where drift and continuing desired state are material. Neither choice removes the need to observe the resulting environment.

If you choose the [OpenGitOps approach](https://opengitops.dev/), describe the desired state declaratively. Retain its complete version history with immutable contents for each version. Check that the agents pull the declarations automatically, observe the running system continuously and try to bring it into the desired state. Check the result on the system itself.

For either mechanism, define the operation's bounded target, permitted changes and behavior after partial completion. Know how to identify resources already created by an attempt. Repeat a step only when its replay behavior is qualified; a repeated creation request must not silently create a second independently chargeable or stateful resource.

#### SYSE.33:4.4 - Provide isolation, lifetime and assistance

Follow each attempt’s reads, changes and cleanup into shared resources. Try interleaving them so one attempt changes what another reads. Separate or schedule the conflicting operations unless that interaction is part of the test. This may concern files, database rows, queues, network names or whole resources. Shared use is possible when the interference conditions are understood and controlled.

Before resetting an environment, identify what starts anew and what the user expects to resume. For an independent attempt, use fresh resources or restore the agreed starting state. Isolate earlier effects that could change the answer. Keep the previous attempt’s evidence separately where authorized. For a test of recovery after interruption, preserve the partial effects the next operation will encounter. Check the starting state before attributing an outcome to the candidate.

Work out when each resource, permission and data set becomes available and when it can lapse. Allow time for setup, the operations that use them together and saving the result. If an interval is too short, find what can be prepared earlier or arrange more time. Check again after an interruption. SYSE.26 §5 illustrates how this can change the design of the service. Agree who will maintain the environment, help users and decide how long to retain information. Release unused resources and access when that is permitted.

Limit cleanup to the resources and data that belong to this environment and that you are authorized to remove. If ownership or retained-data consequences are uncertain, return the uncertainty before deleting. A broad naming convention alone is not proof that every matching resource belongs to the current attempt.

#### SYSE.33:4.5 - Exercise clean creation, change and partial failure

To establish readiness, use a qualified result for the intended environment, dependencies and task. A successful provisioning job establishes a task property only if the provisioning checks and their coverage entail that property. When a clean creation or a particular task performance is due, identify the qualifying execution and its result. Perform the missing work if an execution is still owed or needed to settle readiness.

If the provision must support changes of configuration, establish which changes it permits and which task properties must survive them. A qualified common mechanism may cover a class. Exercise a consequential transition where its effect remains open or a demonstration is due. If a manual intervention was needed, provide its effect in the supported procedure or identify the manual dependency. Coordinate subsequent reconciliation with that intervention.

Use a qualified response to consequential partial creation, or exercise that failure to establish the response. A permitted retry can converge on the intended resources if its contract covers every remaining state, including concurrent changes and duplicate chargeable resources. Otherwise determine which resources were created before acting on them, or hold the affected step. Retain, reconcile or remove resources only under the applicable ownership, access and data conditions. State any remaining uncertainty about the interrupted attempt.

Give the recipient the description and procedure, lifetime and support arrangements. For a readiness decision, identify the environments, tasks and conditions the grounds cover. For a performed trial, identify the instance exercised and its result. For a blocked task, identify the missing prerequisite and what has been established so far. Existing configuration and operating records can carry these facts.

#### SYSE.33:4.6 - Choose a fidelity boundary and make reconstruction converge

Follow one input to the result the test must establish and then to the observation. At each handover try a change that could spoil the result or hide its loss. If two accounts fit the observation but call for different repairs, compare what each predicts before the next handover. Arrange a separate observation there if it distinguishes them. For each interaction, check which differences matter. For a data store these can include how it compares values, which concurrent changes a reader can see and what survives a restart. Choose the actual dependency, a substitute that preserves the relevant behaviour or, where the answer is independent of it, neither. Keep a simpler environment for the questions it can settle.

When several tests need the same conditions, make them available as a supported environment profile. State what the tests can establish there. Derive profiles from shared configuration where feasible and retain the differences that affect the conclusion. Compare the cost of one environment for all the tests with the risk that differences between environments invalidate a comparison.

Treat reconstruction as convergence from a known starting condition. Establish how the mechanism identifies an existing resource, inspects its actual state and chooses create, change, leave, or stop. For a claim that the procedure will finish, trace each possible next state. For a fixed target keep the facts that determine which continuations are possible, including pending requests, waits, retries, failures and interference. In a finite diagram of those states, can any run stop or stall short of readiness? Can it reach a cycle without first reaching readiness, and stay short of readiness around that cycle? Excluding stops, stalls and such cycles guarantees arrival. In a finite diagram an endless run would have to visit some state twice, tracing a cycle between visits. To infer possible failure from a cycle, establish that its steps can repeat indefinitely under the actual scheduling rules. If the diagram allows extra paths, check whether the suspected failure can really occur. Check any deadline separately. Declarative desired state is useful only when those operations are supported for the relevant resource and state. A tool's state record can help associate resources with requests, but it is not the resource itself. If the record is lost while the resource survives, recover that association before creating another resource with the same business purpose.

Choose how to handle drift. Replacing a disposable worker is often simpler than understanding every manual change it accumulated. A shared stateful dependency may require an in-place repair that retains information and service continuity. Reconcile only the resources the mechanism is authorized and responsible for managing. When emergency work deliberately changes a managed value, either adopt the new intended value through the supported change path or restore the former value after mitigation; two competing controllers must not keep undoing one another. Continuing reconciliation adds value when ongoing drift matters; an observed one-shot construction is sufficient for many short-lived tests.

Information and access make this more than infrastructure recreation. A usable retained-data environment needs a recoverable data source, a restore/import procedure, compatible schema and a way to verify the required state. Credentials need valid scope and availability at use time. Provisioned capacity needs to last through the promised task. Keep the machine-reconstruction procedure when another prerequisite for the task is missing. Identify what it reconstructs and what still blocks the task.

When the question changes, review which differences between the test environment and the intended installation could change the answer. For a latency guarantee establish the relevant load and resources through [SYSE.40](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse404---solution).

### SYSE.33:5 - Archetypal Grounding

This example illustrates how to choose an environment that can expose a loss of information. At ParcelWorks address-service tests pass on a developer’s machine and fail on a shared worker. The team suspects an unrecorded runtime version or tests that overwrite the same address row.

The immediate task is to repeat an integration test. After an operator edits the first line, does a trailing line break survive saving and reopening? Follow the text from the form through the application and database and back to the display. The form could drop the break before submission. The database could store a different value. Another writer could change the row before the check. The form could also display the unsaved text after a failed write. That would look like a successful save.

For environment t7 the team identifies the application package, browser, runtime image, compatible database version, text settings, synthetic addresses and authorized test access. Each independent attempt gets its own rows. The test can observe what the form sends and read the saved version through a separate connection. The team has permission to use synthetic records and test credentials here. Production data and credentials are outside that permission.

The provisioner creates the resources and loads two addresses that differ only by a final line feed. The team observes the effective runtime and database settings. On each record the operator changes only the street number. The test compares the intended text with the submission, reads back the acknowledged version and reopens it in a fresh session. The form indicates whether a break follows the first line, as in SYSE.34 §5.1. At each observation both texts match the expected edit, including which one ends in a line feed. The team repeats the test in a fresh environment t8 from the same initial values without copying the developer’s home directory or t7’s modified rows.

Controlling both suspected differences can restore a usable test while leaving the cause of the original failure open. Examine the original runtime records and the order of writes. Vary one condition at a time in a new trial if that can separate their effects. To explain the earlier failure, establish which conditions and sequence applied then or show why the same explanation holds across the remaining possibilities. The two environments let the team make the same comparison despite their different resource identifiers. A later performance claim would need a new qualification of capacity and load; this successful functional test does not supply it.

A fast local substitute compares text differently from the production database. Keep it for splitting and rejoining text in memory. To test persistence, use a database with the intended comparison rules and include text on which the two comparisons disagree.

The team next changes the configured test-service endpoint from one authorized sandbox to another. The environment's effective configuration and dependency test must reflect the new endpoint. If the desired file changes but the running process retains the old value, the change is not complete.

| Adverse observation | Correct interpretation | Bounded response |
| --- | --- | --- |
| Creation times out; a check of this attempt confirms that the worker exists and the database has not been created. | The attempt partially took effect. | Reuse the identified worker and create the missing database only under qualified replay conditions that also cover any original request still able to take effect. |
| Lookup itself is unavailable. | Resource state is unknown. | Restore observation or obtain assistance before another potentially duplicating creation. |
| The database exists but the fixture-loading permission is absent. | Infrastructure exists; the test environment is not usable for its named task. | Return the permission gap. |
| A declaration requests the new endpoint, but the process uses the old one. | Desired and actual state differ. | Repair the application/reconciliation step and re-exercise the dependency. |
| An old test database contains retained results needed by a user. | “Temporary” does not establish permission to discard those results. | Resolve their disposition before cleanup. |

For this short-lived use, the team selects a controlled creation procedure with explicit observation rather than installing a permanent reconciliation service. Another environment with continuing drift could reasonably make the other choice. The test's result, failure recovery and data limits govern that decision.

The next user can reconstruct the environment and exercise the task without depending on the original machine’s hidden setup, or identify the missing prerequisite.

### SYSE.33:6 - Bias-Annotation

A familiar workstation can become an accidental standard, while a production-like environment can be assumed necessary for every task. Follow the task to the result the user needs. Could this setup hide a difference that matters there (§§4.1, 4.6)? Automation can also make provision failures less visible by reporting success before access, fixture loading or a dependent service has been exercised.

### SYSE.33:7 - Conformance Checklist

- The environment is defined for a named task and an appropriate equivalence criterion.
- Desired configuration, actual resources, persistent information and access are distinguished.
- Hidden setup is removed from the supported creation path or exposed as a remaining dependency.
- Isolation protects independent attempts. Shared work and resumption preserve the interactions and prior effects the test is meant to exercise.
- Clean creation and consequential partial failure have usable responses; relevant configuration changes are qualified when that capability is promised.
- For a readiness decision, the evidence covers the intended task, the resources, data and access it needs and the team’s ability to observe the relevant outcomes in the proposed or actual environment. A commissioned demonstration identifies the task performed and its result.
- Cleanup respects resource ownership, retained information and actual permission.

### SYSE.33:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Clone the one working machine indefinitely. | Trace the task to the conditions it needs (§4.6). Use qualified evidence from a matching clean construction or perform one if still needed or owed (§4.5). |
| Declare the environment in Git and report it ready. | Establish the required state and its use from applicable evidence. Run the named task when its performance was ordered or its result is needed to settle readiness. |
| Treat infrastructure recreation as data restoration. | Identify the information the task needs. Check whether the recovery procedure can restore it. For a claim of actual restoration, compare the recovered state with what the task requires. Run the procedure if still needed or owed (§§4.2, 4.5–6). |
| Retry all creation after timeout. | Retry only if permitted and qualified for every state still possible, including effects still to come. Otherwise establish the relevant effects and reassess, or hold that step (§4.5). |

### SYSE.33:9 - Consequences

Reconstructible environments can reduce hidden dependencies and make failures easier to compare. They require maintained descriptions, controlled fixture/access arrangements and attention to partial effects. Isolation can increase cost; excessive fidelity can slow feedback without improving the question being tested.

### SYSE.33:10 - Rationale

Readiness depends on conditions available for the task. Separate the desired configuration, resources observed in use and information that must survive reconstruction. Check whether the evidence for the provision covers the task (§4.5). Use a representative execution where needed or owed and identify any missing prerequisite. For a claim that prior information has been restored, compare the recovered state with what the task requires.

### SYSE.33:11 - SoTA-Echoing

For repeatable environment provision, **adapt** the shared-procedure and configuration practices in [DORA Deployment automation](https://dora.dev/capabilities/deployment-automation/) and the [Continuous Delivery pipeline](https://continuousdelivery.com/implementing/patterns/). Those approaches already treat environment variation as an engineering concern. Sections 4.5–4.6 derive the necessary fidelity from the task instead of requiring either a universal production clone or unrelated local setups.

**Adopt and adapt** [OpenGitOps v1.0.0](https://opengitops.dev/) when ongoing pull and reconciliation answer the drift problem. Compare it with a controlled one-shot or push procedure: continuing controllers can maintain desired state but add responsibility and need a clear ownership boundary. For either arrangement, establish that the data and access are usable, and observe whether the mechanism brings the environment to the state required for the promised task.

Reopen the profile or provision mechanism when provider behavior, dependency semantics, data permissions, expiry or the receiving task changes. Infrastructure reconstruction alone does not establish information restoration or performance under a new resource envelope.

### SYSE.33:12 - Relations

SYSE.26 supplies the supported practitioner path, SYSE.30 supplies recoverable builds, and SYSE.31 consumes credible test conditions. SYSE.13 identifies configuration; SYSE.34 supplies persistent-data compatibility and recovery. If application deployment is needed, use the deployment method in SYSE.41. SYSE.29 governs migration or retirement of an environment path.

### SYSE.33:End
