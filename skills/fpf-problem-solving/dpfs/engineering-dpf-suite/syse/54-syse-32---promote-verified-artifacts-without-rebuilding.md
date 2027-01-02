## SYSE.32 - Promote Verified Artifacts without Rebuilding

> **Status:** Stable

> **Normativity:** Guidance within the stated software-engineering use; examples are illustrative.

### SYSE.32:1 - Problem frame

Use this pattern when a tested software package must cross an environment, storage service or provider boundary and someone needs to rely on it being the same qualified result. Start with the artifact that was exercised, the evidence needed at the destination, and the conditions under which that evidence remains applicable.

The first result is an artifact-specific basis for promotion, or an identity, evidence or trust condition that has not been met. Promotion here means making the selected artifact available for a next use without silently replacing it. Use SYSE.41 for installation and verification of the resulting runtime when that work is needed.

If the consumer already has the unchanged artifact and the evidence needed for this use, use that result. For a missing build procedure, use SYSE.30. For missing observations of application behavior, use SYSE.31. Check who can accept the result under the applicable agreement.

### SYSE.32:2 - Problem

A version label or source revision can remain unchanged while the bytes change. A later stage may resolve different dependencies, embed another configuration or receive a substituted package. Tests of the earlier package then accompany a different result.

Authenticity is a separate question. A signature can be valid while the signer, source, build procedure or artifact is not the one the consumer expects. Conversely, a package can have the expected digest while the only evidence for that expectation came through an untrusted channel.

### SYSE.32:3 - Forces

| Force | Practical tension |
| --- | --- |
| Reuse and local adaptation | Reusing tested bytes preserves their identity; qualify the destination configuration when the next use involves running the artifact there. |
| Convenience and evidence reach | Mutable names simplify selection but can hide substitution after a test or check. |
| Verification and trust | Cryptographic checks establish particular relationships; apply the trust and acceptance conditions that govern the consumer’s use. |
| Continuity and change | Old evidence can be reused for an unchanged subject, but a new artifact or material condition requires evidence applicable to that subject and its material conditions. |

### SYSE.32:4 - Solution

#### SYSE.32:4.1 - Recover the artifact and the claim being carried

Trace the earlier result to the job that exercised the package, image or other deliverable. Follow what that job actually obtained back to the producing job, including any selection from a bundle. If the records leave several candidates, keep that uncertainty (§4.6). Use an identity appropriate to its form, such as a digest of the specified bytes, together with a retrievable immutable object where available. State which bytes the identity covers; a directory name or a mutable image tag is not that definition.

Start with the consumer’s decision. What might make one package suitable and another unsuitable? For each reason, identify what was checked and what would change the answer. A behavior test might concern the executable with a particular configuration. A vulnerability report might identify a library version present in several packages. Check which packages contain it and where the affected operation is available. A rule about the producing job concerns the build that supplied this copy. Recover the relevant test, dependency check, build record, policy decision or evidence of origin. A source test can leave the behavior of the packaged binary open.

When a label leaves the tested package uncertain, compare all the assignments still consistent with the records. If none fits, investigate the conflict. Otherwise keep a conclusion that holds under every one of them. If the named package itself is required, establish its identity. Return any unresolved attribution or missing evidence. The team may re-establish evidence for the selected artifact or select the artifact already covered. Relabeling the new output with the old version is not a repair.

#### SYSE.32:4.2 - Separate the artifact from destination configuration

Keep destination-specific values in an independently identified configuration when the software supports that separation. Define the compatible artifact/configuration combination and protect secrets through the applicable authorized mechanism; do not publish them merely to make the build look reproducible.

If the destination needs different compiled bytes, identify the new artifact. Establish which earlier results still apply and obtain the missing evidence for it. If another job instead rebuilds identical bytes, identify that job as well. A behavior result for those bytes may still apply under the same operating conditions. To answer who produced the delivered copy, trace this job and the transfer. Check whether the consumer permits reconstruction or calls for delivery from a particular build.

Preserve access to the selected artifact for the intended interval. A digest without obtainable bytes is not a usable delivery path. Establish whether the selected bytes will remain available and whether their distribution is permitted.

#### SYSE.32:4.3 - Transfer and verify the subject at the relying boundary

Determine where substitution can occur between the earlier check and the next use. Check the actual artifact delivered at the boundary where reliance is made, or establish a controlled chain that preserves both identity and the applicability of the earlier result. SYSE.28 helps place that control.

A failed transfer, incomplete download or digest mismatch leaves this attempt without the required match to the earlier artifact. Check any previously delivered copy separately before relying on it. Preserve the expected identity and inspect the actual result; do not repair the mismatch by silently changing the expectation to match the received package.

A matching digest establishes identity relative to the expected digest and its trust basis. It does not establish that the original artifact was correct, non-malicious or fit for this target.

#### SYSE.32:4.4 - Apply the authenticity Method when that claim is required

Use [SLSA v1.2, Verifying artifacts](https://slsa.dev/spec/v1.2/verifying-artifacts) with the consumer's configured trust roots and expectations. Its operative verification includes the signature, the actual artifact's correspondence to the provenance subject, the expected provenance type, and the recognized builder's trust basis. Compare the claimed build with the expected builder, canonical source, build type and external parameters; a valid signature alone is insufficient.

Obtain the expectations from the authority the consumer trusts for this decision. Use a verifier qualified for these formats and that trust arrangement. SLSA recommends rejecting unrecognised fields in `externalParameters`. Allow a range for a known parameter only on grounds that the whole range is safe.

Distinguish missing provenance, invalid verification, an unexpected but correctly signed build, and unavailable verification. Each may require a different investigation or authorized exception decision, but none establishes the missing trust claim. If an authorized holder permits a bounded use without that assurance, retain the limitation and its scope.

#### SYSE.32:4.5 - Return a usable, bounded promotion basis

Use the selected artifact where it is already available to the consumer, or make it available there. Give the consumer the artifact’s identity, its applicable evidence, any separately specified configuration it requires, and any unresolved conditions. An existing delivery mechanism or record can supply these facts.

Use applicable results for the consequential substitution and missing-evidence cases, or exercise the cases that remain unresolved for the chosen mechanism. Establish that the consumer obtains the intended bytes. Compare the reports and records available there for each outcome in §4.4. Can the consumer tell a successful check from rejection or a check that could not run, and identify what still needs attention? Reuse a result while its subject, required claim and material conditions remain the same.

If the next use requires deployment, give its operator the selected artifact, its verification results and the limits of any authorized exception for use with SYSE.41. For that deployment, establish the target's effective configuration, dependencies and observed behavior. Use SYSE.14 when a separately authorized release decision is needed; artifact promotion does not widen exposure by itself.

#### SYSE.32:4.6 - Build a promotion mechanism whose evidence reaches actual use

Begin at the next consumer and work backward. Which object will it obtain, and who can change that selection between verification and use? Prefer selecting an immutable content identity for the consumption itself. Merely verifying a tag and then asking the runtime to fetch that mutable tag again leaves a substitution interval. Where direct immutable selection is unavailable, the delivery mechanism must retain and verify the selected object through the last mutable boundary; otherwise report the remaining identity gap.

Separate the package's stable identity from its changing eligibility. A package can keep identical bytes while an expiring test condition, revoked builder trust, incompatible target or newly known defect changes whether it should be used. Keep evidence discoverable by artifact identity, with the scope and time of each result. A later policy decision can withdraw use without rewriting the artifact's history. Conversely, a new policy label cannot turn an untested binary into the subject of an old passing test.

Use [SYSE.28 §4.3](49-syse-28---place-qualified-controls-in-a-supported-platform-u.md#syse2843---compare-placements-by-the-question-they-answer) to decide where to verify. Publication checks can reject a build early. A monitor can publish results for many consumers. Compare its expectations with yours and confirm that the package you receive is the one it checked. A controlled store can preserve that link. After an uncontrolled transfer verify what arrived. Repeat a sufficient check only where required or where it answers a further question worth the cost.

Which results cover a multi-platform package? An image index may select different platform-specific images. A test on one architecture supports the actual selected image and its conditions, not every image mentioned by the index. For a second target, establish which child artifact will run and obtain its applicable evidence. If a distribution system repackages files, determine whether the relied-on tests concern the retained payload, packaging behavior or the entire delivered bytes. Reuse only the results whose subjects and conditions survive that transformation.

Construct the failure path as part of the same mechanism. An absent artifact returns unavailable, a mismatch leaves the expected artifact identity unconfirmed, an unrecognized provenance returns an unresolved origin, and a failed required test returns an unqualified candidate. Each result should point to the contribution that can repair it. Retain the last permitted usable selection when that remains a valid option. Do not silently fall back to an older package whose permissions, compatibility or known defects have changed.

### SYSE.32:5 - Archetypal Grounding

This example illustrates which parts of a qualification a consumer can reuse. At ParcelWorks integrated source revision r17 produces package h1. The address-transformation tests exercise h1 under their stated conditions. A staging job later rebuilds r17 and obtains h2 because a build input changed. Here h1 and h2 identify packages by their distinct digests.

The team wants the tested package for a trial on a candidate runtime. The trial procedure accepts a package only with applicable address-transformation results for that package and origin evidence meeting the operator’s policy. Which bytes did the tests exercise, and which will the consumer receive? The answer can settle the transfer decision before anyone knows how well the runtime will serve users.

| Candidate situation | What is established | Next action |
| --- | --- | --- |
| The consumer receives h1, and the required results concern h1 under applicable conditions. | Identity and those stated evidence relationships are preserved. | Return the promotion basis. To establish runtime usability, deploy and test the target separately. |
| The consumer receives h2 with h1's test result. | The source label matches, but the tested artifact does not. | Select h1 or qualify h2 as a new candidate. |
| Provenance names h1 while the consumer receives h2. | Artifact/provenance correspondence fails. | Stop the dependent authenticity claim and inspect the mismatch. |
| Provenance is correctly signed but names an unexpected builder or source. | Signature validity does not meet the consumer's expectation. | Resolve the unexpected origin through the configured trust decision. |
| The verifier is unavailable. | This attempt yields no verification result. | Use an applicable earlier result if the controlled chain covers this delivery. Otherwise restore verification, use an exception if one is authorized for this case or withhold that use. |

For the normal branch, the consumer obtains the retained h1 bytes through the supported artifact store. The expected identity comes from the qualified build/evidence result, not merely from the same mutable label used for downloading. The consumer verifies the required identity and authenticity conditions. Destination configuration c2 remains separate and has not yet been exercised in a runtime.

The consumer can take h1 to the trial. To establish runtime usability, the operator uses SYSE.41 to install h1 with c2, observe the target state and perform the bounded deployment test. To check what users see on the form, the team still needs the display observation in SYSE.31.

In the adverse branch the staging system rebuilds the package. The team can change the delivery mechanism to take retained h1 or qualify h2 for the trial. If h1 is no longer retrievable, the first route is unavailable. To take h2 forward, obtain its own address-test results and verify its origin. SYSE.41 §5 continues this branch once the team has both results.

Now vary the example to isolate the question of origin. A different job reproduces the h1 bytes. The earlier address-test results still apply to those bytes under the same test conditions. The operator verifies the match against a trusted record. That settles the identity of the content. The operator still checks the origin of this copy under the trial policy. If the operator also calls for delivery from the original job, the new job cannot meet that term. Obtain the original output or ask the authorized party to decide whether to change the term.

A second supplier signs a package with a valid key, but the supplied build uses an unapproved source location. Automatic acceptance based only on signature success would admit the wrong origin. The consumer rejects this build for its unapproved source despite the valid signature.

Suppose package h1 passed on a supported Linux target and a release job creates a multi-platform bundle containing h1 and a newly compiled Windows package h3. The whole bundle is new even though h1's bytes remain. The Linux consumer can reuse the applicable h1 behavior evidence after verifying its selection; the Windows consumer needs h3 evidence. Checking the bundle against a security policy answers a separate question. Follow each result to the member or combination the consumer will actually use.

For each result, establish what stayed the same through delivery. For each condition of admission, check what the consumer has agreed to accept. A change to that agreement belongs to the parties authorized to make it.

### SYSE.32:6 - Bias-Annotation

Teams can mistake familiar version names, a green pipeline or a prestigious builder label for evidence. Consumer trust expectations can also be so broad that verification accepts nearly anything the supplier signs. Identify what the authority trusted by the consumer requires (§4.4). Could a different item, source or build configuration pass the same check yet fail those requirements? Compare the selected item and its intended use with what the evidence covers (§4.6).

### SYSE.32:7 - Conformance Checklist

- The artifact identity covers the actual bytes or object form used by the consumer.
- Each result applies to the content, build, delivery or use in question. Where the producing job matters, the evidence identifies the job that supplied this copy.
- Destination configuration is separate, or a changed artifact is openly treated as a new candidate.
- Transfer does not silently rebuild, substitute or relabel the result.
- Required authenticity uses configured trust and artifact/provenance correspondence, not signature success alone.
- Missing, invalid, unexpected and unavailable results remain distinguishable.
- The promotion basis does not claim actual runtime usability or release permission.

### SYSE.32:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Rebuild the same source in every stage and reuse the first test result. | Carry the tested artifact or establish which results still apply to each rebuild. Even for identical bytes, check any terms about the job that supplied this copy (§4.2). |
| Compare two mutable labels. | Compare the delivered artifact against a qualified expected identity. |
| Accept any correctly signed provenance. | Apply the consumer's expected origin, build and trust conditions as well. |
| Treat a missing verifier result as a successful control. | Check whether existing evidence covers this delivery and whether another verification is due. If assurance is missing, hold the affected use or follow an authorized exception. |

### SYSE.32:9 - Consequences

The pattern can reduce unnoticed substitution and avoid unnecessary rebuilding between environments. It requires artifact retention, evidence attribution and maintained trust expectations. It can expose that an apparently convenient delivery mechanism changes the candidate at every stage; repairing that mechanism or qualifying each output costs work.

### SYSE.32:10 - Rationale

Evidence travels through a valid subject-and-condition relationship, not through a shared label. Preserving the artifact makes that relationship easier to maintain. Separating destination configuration and actual deployment prevents a successful storage operation from standing in for an observed running System.

### SYSE.32:11 - SoTA-Echoing

For artifact origin and integrity, **adopt** the consumer procedure in [SLSA v1.2 Verifying artifacts](https://slsa.dev/spec/v1.2/verifying-artifacts), including configured trust and expectations. The procedure checks the delivered artifact against the provenance subject and the expected build, in addition to verifying the signature. Section 4.4 uses those checks for the origin claim. Application behavior requires its own evidence.

For promotion, **adopt and adapt** the same-artifact practice in [DORA Deployment automation](https://dora.dev/capabilities/deployment-automation/) and the [Continuous Delivery pipeline](https://continuousdelivery.com/implementing/patterns/). Rebuilding per target can supply legitimately different outputs, but each then needs its own applicable evidence. Section 4.6 follows verification through the last mutable selection. For a multi-platform package, identify the selected member and reuse the evidence applicable to that member or to the package as a whole.

Compare consumer verification with a qualified shared verification boundary by substitution risk, trust, freshness and cost. Reopen reliance when packaging, retention, consumer selection, trust roots or applicable conditions change. An unchanged artifact identity does not imply unchanged permission to use it.

### SYSE.32:12 - Relations

SYSE.30 supplies the build result and its inputs; SYSE.31 supplies engineering feedback. SYSE.13 identifies the artifact/configuration combination, and SYSE.28 places controls at the relying boundary. An operator can use the promotion result for deployment under SYSE.41. SYSE.4 governs evidence reliance, and SYSE.14 governs release.

### SYSE.32:End
