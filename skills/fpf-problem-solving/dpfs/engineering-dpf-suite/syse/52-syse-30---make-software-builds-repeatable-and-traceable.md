## SYSE.30 - Make Software Builds Repeatable and Traceable

> **Status:** Stable

> **Normativity:** Guidance within the stated software-engineering use; examples are illustrative.

### SYSE.30:1 - Problem frame

Use this pattern when two builds of “the same source” produce unexplained differences, a package cannot be rebuilt after a worker disappears, or nobody can recover which inputs produced a tested artifact. Start with the package the next user needs. Take one build attempt if available. For a first build or a missing history, work back from the required output (§§4.1–4.3, 4.6). Does the user need to recover a particular earlier package or to make future builds agree? For an existing attempt recover its source, resolved dependencies, instructions, toolchain and environment.

Return the procedure for building the package, the account of how one package was made, or a comparison of fresh executions, as the question warrants. Identify any missing input or unexplained difference. To make reconstruction possible, arrange access to the inputs. To supply a retained package, arrange access to that package. Use the identity of the actual package for subsequent tests and checks of origin.

If the needed artifact already exists and the task is to transfer that exact artifact, use SYSE.32. If separately developed changes still need integration into a checked mainline, use the direct CI source route in SYSE.31; reproducible isolated branches are not an integrated application.

### SYSE.30:2 - Problem

A source revision omits many influences on a build: dependency resolution, generated inputs, tool versions, platform defaults and ambient state. “Run the same command again” can reuse yesterday's output or resolve a different dependency today. The command may succeed in both cases without reproducing the claimed artifact.

Without an explicit output and comparison criterion, a team can also confuse repeatable execution, equivalent behavior and byte identity. Each supports a different later use.

### SYSE.30:3 - Forces

| Force | Practical tension |
| --- | --- |
| Reconstruction | Recording more inputs helps recovery; irrelevant detail increases maintenance and hides the inputs that change output. |
| Fast builds | Caches reduce delay but can hide an undeclared dependency or a build that never ran. |
| Byte identity | Strict comparison detects unexplained variation; some outputs deliberately contain separately varying operational information. |
| Availability | Pinned inputs stabilize meaning, but a version name is not enough when its bytes later disappear. |

### SYSE.30:4 - Solution

#### SYSE.30:4.1 - Fix the output and the claim

Name the artifacts needed by the next consumer: for example an executable package and its dependency bundle. Distinguish them from build logs and other ancillary results. State whether the current need is to repeat the procedure, explain provenance, compare functional behavior, or reproduce the specified artifacts byte for byte.

For recovery, establish what the earlier build produced while that evidence is available. Retain the package or a trustworthy record of its identity and the means to obtain its inputs. For a new procedure, ask which properties the next user relies on and how the user checks them. If the recipient has agreed to accept only a particular package, establish who can accept a replacement before offering a change of recipe as the remedy.

Use the Reproducible Builds meaning of a reproducible build only for the byte-identical specified artifacts under the declared source, environment and instructions. If a comparison deliberately ignores selected metadata, state that narrower equivalence and why it is enough for the receiving use; do not report the same result as byte reproducibility. Do not exclude a differing file merely to make the result pass.

#### SYSE.30:4.2 - Recover what the build actually consumed

Begin with the source revision and any uncommitted or generated input included in the attempt. Recover the exact build instructions, resolved dependency versions and content identities, toolchain, build configuration and relevant environment conditions. A dependency declaration and the dependencies resolved for this build are separate evidence.

Inspect influences that can change the selected output: local files, network downloads, compiler flags, environment variables, locale, paths, timestamps, random values and ordering. Remove an unnecessary source of variation when the operation permits it. Control or record the influences that still matter to the specified output. A container image can help identify a toolchain without describing every relevant host or external-service condition.

Retain the inputs or a usable authorized acquisition route for the intended reconstruction interval. A recorded URL that no longer supplies the identified bytes is a recovery gap. Reuse existing build metadata and configuration records when they answer these questions; no particular manifest format is required.

#### SYSE.30:4.3 - Construct one controlled execution

When a build procedure is needed, use an adequate existing one or turn the recovered instructions into an executable procedure with explicit inputs and outputs. To fill a gap, start with the required package format. From the tools’ supported operations choose one that produces it. Work back through its required inputs as in §4.6, then try the operations in dependency order. Keep such a reconstruction distinct from evidence of an earlier run. For a controlled execution, start in a clean workspace and obtain the named inputs. Prevent an undeclared local file or an unbounded “latest” dependency from silently changing the result. Keep secrets outside public logs and use the authorized access mechanism.

Treat caches according to their role. An identified dependency cache can supply a known input; an old final package cannot demonstrate that the present build procedure works. For the reconstruction check, execute the relevant build work rather than copy a previously produced output. If complete isolation is expensive, state which remaining influences are controlled, observed or unresolved.

Link the resulting artifact identities to the execution that produced them and to the inputs it used. SYSE.13 supplies configuration identity. A successful exit without the promised output is not successful construction.

#### SYSE.30:4.4 - Compare independent repetitions and explain differences

When the receiving use needs reproducibility, compare applicable evidence from independent executions. If that evidence is missing, build again from the identified inputs in a fresh execution. Where the claim includes transfer between builders, use the relevant independent builder or environment, not just a second invocation on the same dirty worker.

Compare the specified output bytes, commonly through a suitable cryptographic digest followed by a useful difference inspection when they differ. Trace a differing output back through the operations that produced it (§4.6). Change one suspected influence at a time when that can discriminate the cause. If the effect may depend on a combination, compare those conditions together. Explain the variation before accepting an equivalence claim.

Before removing a timestamp, find out who reads it and what they do with it. If the time only helps diagnose the build, keep it in the build record. If the package needs a date from the source revision, supply that date from the identified source. If the consuming application needs the actual build time in the package, retain it and decide which output can usefully be compared across builds. A tool-specific fixed-date mechanism works only where the tool supports it. Changing a clock globally can affect behavior that depends on elapsed time.

Rebuild and compare after the repair. Two fresh executions of the revised recipe can establish agreement on a new output. For recovery, compare a fresh result with the earlier package or its recorded identity. If a particular procedure also matters, check which procedure actually ran. Keep any outstanding request for the earlier package open when the new output differs.

A matching pair is bounded evidence, not proof against every future environment. If a dependency, toolchain or specification of the output to compare changes, qualify the affected build again. Preserve a useful partial result: “the build runs from these inputs, but archive order remains uncontrolled” is more informative than “reproducible” with an unexplained exception.

#### SYSE.30:4.5 - Return the right result to the next use

Return the result for the receiving question: the procedure, the correspondence between a build, its inputs and its artifacts, or the comparison and conditions for a reproducibility claim. Include the parts needed to support that result. If an input is missing or a difference remains unexplained, identify it for the recipient.

For each earlier result you plan to reuse, identify what was checked. A check of an unchanged source property may still apply after repackaging. For a package test, compare the new package with the one recorded by the test run and check whether the circumstances that affect the tested behavior have changed. Use SYSE.31 for missing behavior checks, SYSE.32 for authenticity and promotion, and SYSE.41 for actual runtime installation.

#### SYSE.30:4.6 - Turn an inherited build into a maintainable construction

An inherited build often starts with one working developer command. Follow that command backward from the promised package. For each generated file, determine whether it is deliberately supplied as an identified input or produced by this build. Recover the producing actions for the latter; for each action, identify the files, tools and parameters that can affect its result. Continue until the remaining inputs are deliberately supplied source, acquired dependencies or declared environment conditions. This forms a build dependency graph: an edge says that one action needs another's output, not merely that it happened later in a log.

For each unrecorded dependency decide whether to supply it explicitly, remove the dependency or accept a limit on reconstruction. Include downloads during the build and settings read from the worker. For private inputs preserve the authorized means of obtaining them and state what future access the build requires. Keep credentials out of the archive.

Separate input acquisition from transformation where that makes the construction more inspectable. Run the transformation with only the chosen input set and necessary services available, then inspect a failure for a genuinely missing prerequisite. A strict sandbox is useful for exposing hidden reads, but a successful sandboxed invocation is not a proof of deterministic output. A container can fix a user-space toolchain while still sharing a kernel or depending on a remote generator. Choose these controls for the actual claim instead of treating one packaging technology as a guarantee.

The same account governs caching and parallelism. A reused intermediate result must correspond to the relevant action, input contents, toolchain and effective parameters. If its lookup key ignores a compiler option that changes output, the cache can return a package that no action in this attempt produced. Independent actions may run together when their inputs are ready and they do not communicate through an unmodelled scratch file or mutable service. A build system can schedule a graph efficiently only to the extent that its declarations represent the dependencies between the actions.

When two clean builds disagree, trace the required output difference back to its earliest contributing differences, possibly on several branches. Leave aside differences that disappear before the output. Compare inputs and execution influences, correct the responsible actions and rerun the affected construction. When intermediates match but the final archive differs, examine the packaging action, including member ordering, file attributes and embedded signatures. If signing intentionally introduces fresh values, define a separately reproducible payload and a separately verified signed envelope before using that distinction; it does not make the entire signed file byte-identical.

A practical qualification uses the variations the promise covers: a fresh workspace without final-output cache, another supported worker, and relevant differences such as path, locale or time. Where stale cache reuse could conceal a changed input, use evidence that the build consumes the change, or vary that input in a fresh execution to test it. Keep an agreed reconstruction or retention check as required. Add recurring checks when they protect a real future use. The ordinary delivery path can reuse an already qualified artifact; reconstruction capability and artifact promotion solve different problems.

### SYSE.30:5 - Archetypal Grounding

This example illustrates how the choice of output changes the remedy. At ParcelWorks two workers build service revision r17. Both succeed, but the packages have different digests. The developer wants to submit a package for testing that another worker can reproduce. The team can still choose which package to submit. It names the service package as the output to compare and keeps the execution log as evidence.

Inspection recovers build recipe b3, dependency set d9 and runner image i7 from both attempts. The package contains the same service files but also a generated line, “built at 10:02” in the first attempt and “built at 10:07” in the second. The source label was correct but incomplete: wall-clock time changed a specified output.

Only the support team uses the time. To compare a failure with service logs, support staff look up the build time by job identifier. The team changes recipe b3 to b4, which puts the time in that record and omits the line from the package. The two workers each run b4 afresh with r17, d9 and i7 and obtain identical package bytes. The team submits this new package for testing and records the job identifier and package digest alongside the recipe and inputs.

Now suppose the request was to reconstruct the first b3 package. Its “built at 10:02” line is part of the requested bytes. Both b4 packages fail that comparison. Recover the original inputs, including the value written by b3. If the packaging tool can reproduce that value, try it and compare the entire result with the first digest. For a request simply to supply the first package, use a verified retained copy if available.

Now change the case: a dependency named “stable” resolves to different bytes on the second worker. Removing the timestamp cannot repair this difference. Identify which dependency changed and, for reconstructing the earlier package, which bytes that build used. Use their identity to obtain or pin the corresponding input where available. If the original dependency cannot lawfully be obtained, you cannot repeat the build with those inputs. If only the package bytes matter and a substitute is permitted, compare the entire rebuilt package with the original. Treat a different output as a new candidate.

Suppose a font compiler downloads the latest font during the build. The archive needs the identified font as a permitted input or a way to retrieve that version again. A generated header copied from another machine poses a choice: supply the header itself or recover how to produce it.

To see which actions to repeat, consider a reporting tool that generates a parser from a grammar, compiles it with a library, and packages the executable with templates. An inherited build tracks only the source files. The recovered construction adds the grammar generator, grammar, library bytes and template contents to their actual consuming actions. A template-only change need not regenerate the parser, but it must change or revalidate the packaged result. If an upgrade changes the generator's output, earlier parser tests cannot be inherited solely because the hand-written source stayed unchanged.

For a cache example, suppose a third worker’s log records a cache hit for the first b4 package. Matching digests support identity of the specified package bytes. The log establishes how the third worker obtained them. The two fresh b4 executions already support reproducibility for their inputs and environments. If the third worker's history is missing, the same bytes could have come from a fresh build or the cache. Check that history when the requested account or a decision depends on which occurred. An existing qualification can still cover use of the identified artifact.

The question determines which comparisons to make. Compare builds to check reproducibility, compare with the original to check recovery, and follow the submitted package into the test record to establish which bytes were exercised. For a later failure, investigate the behavior, the test and its execution conditions.

### SYSE.30:6 - Bias-Annotation

Successful builds on a familiar worker can hide dependence on its local state. A focus on byte equality can also distract from malicious or incorrect but deterministic output. Include the environment transfer relevant to the real use, and keep correctness and builder trust as separate questions.

### SYSE.30:7 - Conformance Checklist

- The specified output and comparison criterion are explicit before differences are judged.
- The account identifies the source, resolved inputs and relevant environment used by the build, or the specific gap that limits recovery.
- For a claim about controlled construction, identify the clean execution, its stated conditions and its output. To trace an existing artifact, identify the execution that produced it and its inputs to the extent established.
- A reconstruction check does not substitute a cached final artifact for execution.
- Any difference is explained or identified for investigation. If the recipe or comparison changed, state which output was recovered, replaced or still sought. Name any fields excluded from the comparison.
- Correctness, authenticity, mainline integration and deployment remain separate results.

### SYSE.30:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| A source commit is treated as the complete build input. | Work back from the output through the steps that produce it (§4.6). For an actual build, use evidence from that run to establish which dependencies each step resolved, which generated inputs it used and the environment conditions that could affect the result (§4.2). Identify what you cannot recover. |
| Two successful exits are called reproducibility. | Establish independent build executions with the declared inputs, environment and instructions. Compare the specified outputs byte for byte (§§4.1, 4.4). Retrieving the same finished package twice cannot establish a second build. |
| A build report names an available version but its bytes cannot be recovered. | Preserve the identified input or state the unavailable reconstruction dependency. |
| Equal digests are accepted as proof of safe software. | Use the separate behavior and trust questions for the actual artifact. |

### SYSE.30:9 - Consequences

Differences become diagnosable and tested bytes remain identifiable. Controlled inputs and retention cost storage, maintenance and sometimes build speed. Apply stronger reconstruction controls when the receiving claim needs them; an already verified artifact can be transferred without rebuilding it when the receiving conditions permit. Check its identity and the evidence the destination needs.

### SYSE.30:10 - Rationale

A build is an operation over more than a source-tree name. Recovering its actual inputs closes a practical explanation gap, while an explicit output criterion prevents a weaker comparison from being reused as a stronger result. Independent reconstruction and artifact trust then contribute different evidence.

### SYSE.30:11 - SoTA-Echoing

For constructing recoverable builds, **adopt** the specified-input and byte-comparison criterion in the [Reproducible Builds definition](https://reproducible-builds.org/docs/definition/), with its [environment recording](https://reproducible-builds.org/docs/recording/) and [timestamp](https://reproducible-builds.org/docs/timestamps/) treatments. **Adapt** the isolation reasoning in [Bazel Hermeticity](https://bazel.build/basics/hermeticity/) without requiring Bazel. These professional approaches already address hidden dependencies and nondeterminism.

The construction here connects the chosen build claim to an inherited dependency graph, cache reuse, diagnosis of differing intermediates and the downstream tested artifact. A hermetic execution and a byte-reproducible result answer different questions. A retained artifact is often the economical delivery input; independent reconstruction costs additional execution and input retention and is selected for the claim that needs it.

Reopen the affected construction when a required input disappears, a toolchain or generator changes, an independent builder disagrees, or the receiving use needs another output/equivalence claim.

### SYSE.30:12 - Relations

SYSE.13 supplies configuration identity. SYSE.31 explains change feedback. When checked branches still need a shared-mainline result, its §4.5 gives the DORA continuous-integration method. SYSE.32 covers artifact-specific trust and promotion, SYSE.33 reconstructible development and test conditions, and SYSE.41 runtime deployment. SYSE.4 governs reliance on evidence for a named engineering claim.

### SYSE.30:End
