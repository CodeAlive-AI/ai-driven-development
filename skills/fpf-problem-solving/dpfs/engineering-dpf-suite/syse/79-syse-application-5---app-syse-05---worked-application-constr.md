## SYSE.Application:5 - APP-SYSE-05 - Worked application: construct a supported software build-and-delivery path

When teams can solve the same problem locally or share a service, find out which work they could do once for everyone. Follow one common change through the tasks each team still has to perform. Which results could they reuse, which would they need to check separately and what would happen if several teams needed help at once? The answers can change the choice even if everyone gets the same result in ordinary use.

ParcelWorks is a constructed example of this comparison. A second question runs through it. When a platform supplies a working installation, what can the application team infer about the work its users can do? The figures, trials and observations below are illustrative.


### SYSE.Application:5.1 - Initial situation and available means

ParcelWorks has six teams maintaining twelve internal service applications in Go and TypeScript, with PostgreSQL 18 data stores. Developers already use a managed CI service and an artifact registry. The provider offers version-addressable runner images and artifact storage by digest. Several teams frequently change a common staging environment.

Among twenty recent illustrative release attempts, six required repeated infrastructure contacts, four included failed tests that later passed on unchanged inputs, two used different staging/production bytes despite the same source revision, and one attempted application rollback failed after a database-column rename. These counts overlap; they do not describe thirteen distinct failed attempts. Burst submissions can wait without useful status.

The user need is to take a service change to bounded production use with meaningful feedback and a usable recovery option. Existing constraints prohibit production personal data in preview environments and release credentials in untrusted branch jobs. Product release holders authorize production changes; platform operators maintain provision but cannot waive those constraints.

The team will construct the delivery path, reliability objectives, exposure rules and data-change mechanism using the following source Methods: the DORA continuous-integration route under `SYSE.31`; configuration and release Methods in `SYSE.13` and `SYSE.14`; whole obtaining comparison in `SYSE.24`; independent-provider integration in `SYSE.18`; SLSA v1.2 artifact verification; and the PostgreSQL 18 engine primitives and recovery Method named in `SYSE.34`.


### SYSE.Application:5.2 - 1. Derive an improvement and compare repaired obtaining arrangements

Applying `SYSE.25`, the team asks what developers can infer from a passing test when recommending a release. If staging and production receive different packages built from the same source, developers need to identify the package tested and check which one they will deliver. Even a reliable verdict on a different package can mislead them. If the verdict changes on unchanged inputs, investigate the test and its environment. The team proposes to carry the tested package through delivery and to isolate the tests. Try changing each contribution separately. Can developers trace what was tested through a failed transfer? Does a test still depend on other users’ activity? Use both results when assessing the release recommendation. A portal would still need those operations behind it.

The team uses `SYSE.24` to construct three whole arrangements. The comparison holds constant the service class, source change, provider capabilities, artifact identity, isolated test data/environment, permission, deployment-test question and observation horizon. To find alternatives the team asks which operations each application team could keep, which are common enough to share, and whether developers also need a different way to request them. In each arrangement it includes the work of support, recovery, variation, maintenance and exit.

| Arrangement | Constructed provision | Choice-changing burden still to observe |
| --- | --- | --- |
| A: repair and retain local pipelines | Each application team maintains the workflow and environment recipe in its repository. The workflow carries the verified artifact unchanged and creates an isolated test environment. The team supplies the procedure for support and recovery. The original identity and shared-staging faults are repaired here too. | Each consumer maintains and qualifies its implementation. Duplication and support difficulty are questions, not assumed defects. |
| B: thin shared provision over existing services | A versioned shared workflow/module supplies the same artifact/environment operations. Consumers pin their selected version and retain explicit service configuration. The provider supports the shared contribution and its compatibility path. | Shared-component maintenance, consumer qualification, coordinated support, migration and correlated failure remain real work. |
| C: portal plus its required backend | The interface exposes the same artifact and environment operations. The comparison includes the underlying support and recovery work. | Its additional user gain must justify another interface's implementation and maintenance. That gain is not yet established for this CI-familiar cohort. |

A matched trial of ordinary successful changes gives the same limited result for A and B: each carries the intended artifact unchanged, provides an isolated environment and completes the same bounded deployment test for the same ordinary changes. Both improve on the faulty baseline.

The six teams expect several provider updates. Would editing one shared workflow save work across the twelve applications? Qualification may take as much work on both paths. If each application team checks its own configuration under either arrangement, count that work on both sides. If one check can cover several applications, establish what they share that makes the result transferable. Check whether the teams can still meet their commitments if a common failure calls for help from the same maintainers at the same time.

The managers judge that the choice warrants a matched trial before migration and authorize one within their available maintenance time. Try the same toolchain update on A and B and observe how both handle the same recoverable failure. Over the same interval compare the work of developers, maintainers and support providers, including requalification across all affected applications. Find out which teams lose service together and whether each gets the promised help in time. An arrangement can save effort overall and still leave a team without the support it needs.

The rest of this example follows the work on B needed to compare it with A under change and failure. The team defers C until it can assess what the portal would let developers accomplish beyond the other two arrangements. A requested build language remains outside this trial. Its users retain their existing local path with its known limits.


### SYSE.Application:5.3 - 2. Construct the supported interaction and provider relation

Under `SYSE.26`, the developer identifies the source, configuration, service variant and requested environment. If the package already exists, identify which one to test. If this request starts a build, carry the identity of its output into testing and delivery. Where the service variant determines the recipe and synthetic data, the provider can supply both. The developer can follow the same attempt through waiting, execution, failure and completion and can obtain help. The returned configuration and test result identify the package actually used.

For example, the response is lost after the provider has created the environment. The caller kept the original request identifier. Retrieve that attempt and check the environment, data, effective access and remaining time together. A running environment with only two minutes left cannot support a ten-minute test. Arrange an extension or another suitable interval. If the provider cannot yet establish what happened, take that attempt to support before requesting another environment. On cancellation, check which effects remain. The test decision depends on what the developer can still complete.

Check whether the requested build language lies outside the offer or the service has failed to supply a promised variant. Restore agreed support in the latter case. Here the language lies outside the offer. Explain the limit and what would enable an extension. Under `SYSE.27`, ask the contributor to supply a qualified build for the new language and show how it identifies the result or reports failure. The maintainers supply old and new requests to try, a way to test without release privileges and feedback about any affected consumer. Agree who will maintain the build and who will handle failures before offering support. Use OCE.6 to obtain a missing assignment.

The managed CI provider controls some runner changes, while ParcelWorks controls the selected image and workflow. Using `SYSE.18`, the team establishes which party controls each decision. It uses the version-addressable images, identifies the affected commitment and notice condition, exercises the provider interaction and retains an alternative way to obtain the required service. The whole obtaining comparison remains with `SYSE.24`.


### SYSE.Application:5.4 - 3. Produce trustworthy integration, build and artifact results

The application team can integrate a small change into the shared mainline. It has permission, a working build and tests. To decide what to test on the combined revision, ask what users could lose when the changes take effect together. Use DORA’s continuous-integration method through `SYSE.31` to check the combination on the current mainline and restore a usable revision if integration fails.

For example, consider two changes to parcel weights. In this service at least one weight must remain available. The service accepts every whole number of kilograms between its positive integer limits, inclusive. At least one weight remains available if the minimum is at most the maximum. Mainline M0 accepts 1 through 10 kg. One team raises the minimum to 8 kg. Another, also working from M0, lowers the maximum to 5 kg.

| Checked source state | Range | Result |
| --- | --- | --- |
| Raise the minimum on M0 | 8..10 | Branch check passes. |
| Lower the maximum on M0 | 1..5 | Branch check passes. |
| Lower the maximum after raising the minimum | 8..5 | The combined limits leave no available weight despite a clean text merge. |
| Withdraw the lower maximum and retain the higher minimum | 8..10 | A fresh build and test can qualify the restored mainline. |

Checking the lower maximum against the current mainline would stop that change before integration. If the team uses stale branch results, the post-integration check blocks qualification of that revision’s artifacts. The authorized application team withdraws the change to the maximum and verifies that 8 through 10 kg are available again. Check that range against the service agreement. Ask the parties to resolve any uncertainty about its terms. Before trying a lower maximum again, reconcile the purposes of the two changes. At least one option survives in each branch. The two branches leave users different options with none in common. This is why the test concerns the combination.

Apply that reasoning to the address form. An operator needs to see the whole address and save an edit without losing a line. The team selects the revision with the compatible storage change and the new form. In this application h1 identifies the package already serving users and h2 will identify the replacement. Which evidence will let the team take a new package to a deployment trial?

Using `SYSE.30`, the team recovers the resolved dependencies, toolchain, runner and generated inputs. Two clean builds differ in an embedded build time. Support can retrieve that time by job identifier. The team moves it into the build record and compares two fresh builds under the revised recipe. They agree byte for byte. The team retains one of these packages as h2. Ignoring the time during comparison would have established only agreement outside that field.

The team uses `SYSE.31` to investigate a test that sometimes loses a row when another test removes it. Giving each test its own row eliminates the interference. A deliberately wrong transformation still fails. The team exercises h2 with the corrected tests and obtains passing address-transformation results. How the form displays the lines and how the database stores them still call for observations in the running application.

Using `SYSE.32`, the consumer verifies that the delivered bytes match the h2 test record and checks the provenance for h2 against the expected builder and source. The trial policy would reject a build from an unapproved source even with correctly signed provenance. Here verification succeeds. Together the address results and origin checks meet the trial policy for selecting the package in §5.6. The operator still needs the environment, compatible data and permission for that trial.

The platform team uses `SYSE.33` to prepare an isolated test environment from the versioned configuration and synthetic records. The team needs to compare the edit chosen in the form, the value submitted and the value read back after saving. It arranges separate test rows, a browser, access to the saved version and time to reopen the record. Before relying on the environment, the team checks that it can follow a test edit through submission and read back the saved version. It exercises clean creation, a change of service endpoint and partial creation. After interruption it identifies existing resources by attempt before retrying and checks the remaining time and access. Cleanup covers only resources it owns and data it may remove.

Under `SYSE.28`, work back from each action the policy governs. An untrusted job could use a release credential as soon as it starts. Keep the credential outside that job’s access throughout execution. A check after completion would come too late. The package can be substituted in transit. Verify the bytes the consumer receives and preserve that identity until use. The example uses synthetic data for previews. The product release holder decides whether to permit a production change.


### SYSE.Application:5.5 - 4. Construct a compatible data change and its recovery boundary

What can a user change through the new form and still recover using the old application? One non-partitioned PostgreSQL 18 table has an immutable row ID and non-null Unicode text delivery_address D. Old applications read and replace D as a whole. The new form lets users edit the first display line L and remaining text T separately. Both versions save a whole replacement in write order. If separate concurrent edits must survive together, the team needs the conflict handling discussed in SYSE.34 §5.2.

Other address-writing triggers, replicated writers that bypass local triggers and external side effects of these row updates are absent in this bounded construction. If inspection cannot establish those premises, the mechanism below is not qualified.

Following `SYSE.34`, split D at its first line feed, LF. With no LF, L = D and T = null. Otherwise L contains the text before that LF and T contains everything after it, including any further line feeds. An empty tail after the first LF is different from an absent tail. Recover D as L when T is null, otherwise as L + LF + T. L cannot contain LF.

For example, edit only the number in “12 Oak St” and in the same text followed by LF. The line break option in §5.1 of SYSE.34 stays clear in the first record and selected in the second. Compare each submission with that choice, then compare the stored value and what the old application reads. If the form sent empty text for both blank fields, the converter would receive identical inputs. Revisit the return to the old application if a later change normalizes text, infers postal structure or adds a value the old field cannot express.

**What if both forms remain available during recovery?** In this example every writer leaves the same fact for the next reader. A line feed in D records the break even when nothing follows it. Splitting at the first line feed therefore recovers the choice after any whole replacement, whoever submitted it. No reader needs to know which application wrote the address. A version label alone would not restore that choice if the form had discarded it before submission.

During coexistence, D remains the single write authority. Old applications write D. The new adapter validates L/T, joins them and writes D. A row-level BEFORE INSERT OR UPDATE trigger derives L/T from NEW.delivery_address and returns the row. [PostgreSQL 18 trigger semantics](https://www.postgresql.org/docs/18/trigger-definition.html) supply synchronous same-row execution in the triggering transaction.

The authorized operator briefly fences new address writes and drains in-flight writers for schema/trigger installation. Before writers resume, actual roles must be unable to bypass the trigger or independently write derived columns. Inspect broad table grants, inherited rights, ownership and superuser access under [PostgreSQL 18 GRANT](https://www.postgresql.org/docs/18/sql-grant.html); a column revocation does not cancel a table grant.

Backfill uses bounded Read Committed transactions over stable ID ranges. For each named row it performs the equivalent of `UPDATE address SET delivery_address = delivery_address WHERE id = the_named_id`. The trigger derives from the current row being updated, never from an earlier cached D/L/T tuple. [PostgreSQL 18 Read Committed](https://www.postgresql.org/docs/18/transaction-iso.html#XACT-READ-COMMITTED) supplies the waiting-updater behavior for this stable-ID construction.

Advance the range position only after commit. An aborted transaction rolls back its changes and leaves the range unfinished. A lost acknowledgement permits replay from current values only because no other update side effect makes that repeat unsafe.

| Constructed history | Preserved result |
| --- | --- |
| Backfill derives A, then an old writer commits B. | The trigger derives B with the old write; neither reader prefers stale A. |
| An old writer holds the row, changes A to B and commits while backfill waits. | Backfill operates on current B rather than restoring an earlier observation. |
| Backfill commits A, acknowledgement is lost, an old writer commits B, then the range is replayed. | Replay derives B; a failed first transaction would retain neither its changes nor an advanced position. |
| The new form submits L = PO Box 7 and T = North Depot. | The adapter writes their exact joined D; the trigger reconstructs the same pair. |

Before enabling readers of L/T, complete the backfill for the records they will use, check the correspondence and verify that continuing writes preserve it. This release keeps D, the trigger and both reader contracts. Test the return by having the old application read the current addresses after new-form edits. If the other compatibility checks pass, it can resume work with those edits intact.

Contraction is later work. Fence and drain all old writers and compatibility adapters, select the new write authority and validate its consumers before removing the old contract. If writes have lost data or compatibility required by the old contract, the old binary alone cannot restore that contract.

The separate [PostgreSQL 18 point-in-time recovery Method](https://www.postgresql.org/docs/18/continuous-archiving.html) requires an appropriate base backup and continuous required WAL archive, not a logical dump substituted into that mechanism. Restore the whole cluster into an appropriately isolated recovery arrangement, inspect the result and compare achieved loss/time with the authorized limits. Later business events require their own reconciliation. An archive gap blocks that fallback, not an independent non-data-changing artifact test.

Before using this data-change mechanism, exercise the schema, roles, concurrency, load and recovery arrangement in their deployed conditions.


### SYSE.Application:5.6 - 5. Produce and test an actual runtime

The service has an old serving pool, a separate two-instance candidate pool and an operator interface that can install an identified package, set configuration, start a process and read back actual runtime state. Its data use is the compatible state above. A release holder permits isolated deployment and a synthetic address write/read test, not general user exposure.

Following `SYSE.41`, the operator keeps ordinary traffic on the observed h1/c1 installation, prepares the candidate resources and connections, and installs the h2 package verified in §5.4 with configuration c2. The operator checks what actually runs on each target and exercises the permitted write/read test using the address correspondence in §5.5.

In the first history the operator sends a test to each instance, confirms which one handled it and verifies the saved version. Both run h2/c2, can reach the database and pass the test. Together those observations let the team assess usability for this exercise under `SYSE.11`.

In the interrupted installation, the first instance passes. The second request times out. Readback finds h2 with c1 and a failing database connection on the second instance. Keep ordinary traffic on the old pool. Check whether the installer is still applying c2 or a queued operation could restore c1. Here the installer has stopped, no further command is pending and the operator has authority to apply c2. The operator applies c2, checks the loaded configuration and tests the connection. Before repeating a data change, establish what the first attempt did or why the repeat is safe even if that attempt is still pending. Here the operator checks the saved version and the service log. The timed-out request ended without writing the address. The operator now repeats the address test on the second instance.

If direct readback is unavailable, seek an independent authenticated report of what is running there. Check which instant it covers and what could have changed since then. If only the first instance is known to work, keep the other out of use and retain the limit on the result for the pair.

A return to h1/c1 is available only because the old data contract remains valid and the runtime restoration test succeeds. Wider release requires the release holder's decision.


### SYSE.Application:5.7 - 6. Measure the right tasks and evaluate exposure

When one service supplies another, follow each promise to the task its users perform. With `SYSE.36` the platform team asks whether developers obtained a usable installation. The application owner defines what parcel operators need to see and save. If the team uses one trial for both questions, check which users, timing and outcomes it covers for each.

| Subject and users | Eligible attempt and good result | Missing observation or decision |
| --- | --- | --- |
| Supported deployment path used by developers, with its path/configuration edition named | One authorized request for an already verified artifact/configuration in a supported class. Good means actual requested runtime identity and bounded deployment test returned within that class's agreed response limit. A pre-backend platform failure remains a failed eligible attempt. | Missing user-entry observation, unknown runtime or absent test prevents the good claim. Platform users/providers agree the objective and response policy. Without an agreed response bound, timeliness is not qualified. |
| Address application h2/c2, compared with the named h1/c1 control, used by parcel operators | One authorized view/edit/save of a supported address. The form displays the intended components, sends the chosen edit and preserves the text in the acknowledged save within the application's agreed time. Compare that version before any later edit or use a snapshot. | A missing observation of the display, choice, submission, saved version or serving application can leave the outcome open. The application owner specifies success. The release holder decides whether to proceed. |

For the two application versions, compare correct address use under each form's supported contract. Their layouts can differ. Check which outcomes the instrumentation can distinguish. Apply each error budget and any alert rule from `SYSE.37` to the service and task population for which it was agreed.

So far the release holder has permitted isolated deployment and synthetic tests. To illustrate the next decision, suppose the holder has checked that the duty engineer can halt use and return the sessions to the old form. The holder now permits the limited sessions in `SYSE.35:5` and delegates stopping to the duty engineer. Before considering a trial under ordinary load, the holder wants to see a successful edit in each of three cases. The first line can end the address, a line break can follow it with no more text, or further text can follow that break. Check the agreed comparison and response limits for each. A single hidden non-empty line calls for a stop.

In one interval h2/c2 serves nine general requests. None uses the changed form. The ten observed platform deployment attempts all succeed within their own response limit. This gives the team evidence about deployment and leaves the form untried in that interval. If the agreed observations are still missing at the end of the authorized interval, stop exposure unless the holder authorizes an extension on adequate grounds.

In a separate example of the stop rule, the form hides a non-empty tail even though the platform deployed h2/c2 and the backend preserves D/L/T. The duty engineer halts use of the form, checks which edits took effect and applies the qualified recovery procedure in `SYSE.35:5`. That observation settles the stop decision even while an edit with an empty tail remains untried. The platform deployment result still stands. Conversely, failed CI workers can interrupt developer tasks while the old application continues serving parcel operators correctly.


### SYSE.Application:5.8 - 7. Recover, reduce burden and resolve migration

For another example of recovery, suppose a developer is waiting for a deployment result. Long tests occupy all eight workers. The team follows the accepted request under `SYSE.38`. The dispatch record places this request in the queue before its first dispatch. The worker calls the deployment service only after dispatch. A permitted probe can reach that service. The duty operator checks that the developer still needs the deployment, then uses the agreed priority rule to pause new heavy tests and reserve the next free worker for this request. The original job runs and the developer receives its result. Check that result against the promised time, including the wait. If the job had already changed a target, use the recovery decision in §5.6 and check any uncertain data effects under `SYSE.34`.

To prevent a recurrence, the team asks how long control work can wait. Under the proposed trial in `SYSE.40`, reserving two slots could let six simultaneous control tasks finish within six seconds. This depends on a two-second bound through the shared services and immediate access to both slots. Lending one to an uninterruptible test could delay its return past the time the control work needs it. Check the bound under the combined load. If that reservation leaves too little capacity for agreed test work, compare a change of capacity with a change of the offer. The latter needs the parties’ agreement. Report what happens to refused requests as well as to accepted work.

For an example of judging the work saved, suppose developers trying B contact support less often to identify a package. What work has disappeared? Can developers now identify the tested package themselves, has someone else taken over the investigation, or do some users give up? Compare the work of completing the task across all participants under `SYSE.39`. For a decision about continuing B, compare the work of operating and maintaining B over the remaining period with the work of switching to the alternative and supporting it over that period. Include the trial when assessing the original investment.

Repeated requests about the unsupported build language raise a second question. An automatic answer can tell users whether support exists. To build a service in that language, they still need a working path. Compare an extension with retaining the local path, including the people who maintain each. Use `SYSE.25` to choose which difficulty to address.

Which teams could move to B while the requested language still lacks support? Under `SYSE.29`, examine a proposed move by a team that uses a supported language. Would the old local path for the other language retain its tools, access and maintainers? Check any shared state, support and recovery use before choosing the order. Keep that local path where it remains qualified and the terms allow. Moving its users calls for a working alternative for them or an agreed change in what is supplied.

A team may have had no occasion to recover anything in the observation period. For a question about continued practice under `SYSE.21`, find out who faced a recovery task, which paths were available and which one was used. A separate exercise can establish readiness for future recovery. Report the conclusion the observations support.


### SYSE.Application:5.9 - Result, stop and direct-entry variations

Which decision does each part of the example support? The package identity from §5.4 lets the operator check what was installed in §5.6. The test of each instance then supports a claim about that installation. To decide about use of the new form, the release holder also needs the observations of edits in §5.7. One interval had no eligible edits and the separate adverse case triggered a stop. `SYSE.14` keeps the release decision with the authorized holder.

Return to the choice between local and shared provision. The team has constructed B as a candidate for the agreed comparison with A for the selected service class. On the ordinary changes tested, both delivered the intended package and ran the agreed test. The comparison under change and failure is still open. Use it to find which work sharing actually saves and whether the teams can still obtain the help they need. For teams that could benefit, check that the proposed move preserves the work of those staying on a local path. The unsupported build language remains a separate improvement question.

A practitioner with an adequate SLO but no alert rule starts directly at `SYSE.37`; another with a failed job starts at `SYSE.38`.

For example, to decide whether to interrupt the duty engineer, SYSE.37 §5 uses a separate service with a 99.9% objective over 30 days, 15,000 eligible events an hour at a constant rate and a trigger of 2% of the budget in an hour. The burn-rate threshold of 14.4 corresponds to 216 failures in that hour. The policy also asks whether at least 18 occurred in the last five minutes. The same hourly loss can therefore lead to different responses. At ten events an hour, reconsider the harm and the available response before selecting an alert rule.

Ask the release holder for missing production permission. Revalidate the results that depend on a changed source, provider condition, representation, task meaning or observation gap.
