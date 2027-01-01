## SYSE.28 - Place Qualified Controls in a Supported Platform-Use Path

> **Status:** Stable

> **Normativity:** Guidance within the stated engineering use; examples are illustrative.

### SYSE.28:1 - Problem frame

Use this pattern when you know which property an action depends on and need to decide where to check or protect it. What could still change after a successful check? At what point would it be too late to prevent the effect?

Work back from each action that relies on the property. Where could the item be replaced, the property change or permission expire, even during use? Place checks or protection so that the property holds when needed or a permitted response can still take effect in time (§4.2).

The first result is a design for checking or protecting the property. Identify the subject, the operation, what each outcome means and who can respond to failure or uncertainty. When the rule or the authority to decide is in doubt, settle that question with its source. A release decision belongs to the holder of release authority.

### SYSE.28:2 - Problem

Controls placed too early can report a property that is later lost. Controls placed too late can discover a prohibited effect only after it occurs. Repeating the same check at every step can add delay without covering the actual point of loss.

A second failure is to merge different results: advice, an observed property, a technical block and an authorized decision. A successful mechanism does not create authority, while an authorized exception does not turn a failed observation into a pass.

### SYSE.28:3 - Forces

| Force | Practical tension |
| --- | --- |
| Early feedback | Early detection reduces rework, but later transformations can invalidate the result. |
| Reliance protection | A final check can protect a receiving action, but may arrive too late to explain a preventable failure cheaply. |
| Reuse and currentness | Reusing a matching result saves effort; stale subject or condition identity makes the reuse unsound. |
| Availability | A failed checker can block useful work; silently bypassing it can permit the exact reliance it was meant to prevent. |

### SYSE.28:4 - Solution

#### SYSE.28:4.1 - Recover the supplied constraint and decision

Which action depends on which property of which item, at what time? Establish why it matters. A physical dependency can rule out a use. An acceptance rule can exclude a candidate. An agreement may also call for someone to perform a specified check. Identify the applicable source, the decision holder and any provision for exceptions. Changing the design can remove a physical dependency. Check separately what happens to an agreed inspection when the design changes.

Identify what evidence or qualified procedure can answer the property question. If the available evidence is insufficient and the necessary domain procedure is missing, identify the procedure still needed.

Use SYSE.4 for the relation between evidence and the engineering claim, and SYSE.14 when the consuming action is a release decision. This pattern determines where the supplied control can usefully act.

#### SYSE.28:4.2 - Find where the property can change or be lost

**Find the interval the check has to cover.** Start with the first action that relies on the property. Trace the subject back through its production, transfer, installation and any alternative or recovery route. Where could the property change, a different item be substituted or the permission to use it expire? On each route identify the steps and intervals in which this can still happen. Can it happen right up to use?

Now trace the response forward. Who receives the finding and when can they act on it? Include the time to interpret the finding and intervene. If they would learn of a failure too late, move the check earlier and protect the remaining interval, hold the action until the result is known or change how the work is done. Where the property can change during use, trace a loss into the work it would interrupt. Take the earlier limit imposed by that work or by the applicable rule. Try a loss just after an observation and include the wait for detection, reporting and correction. Cover all possible delays, including a missed or delayed observation where allowed. If delays can approach a strict time limit, check whether any can reach or exceed it. A design that prevents the loss may be needed.

An earlier observation can still settle the question. Establish continuity of the relevant property for the item in use. If the property changes, use a qualified relation for this item, configuration and interval to bound its later value. Compare the whole resulting range with the receiving limit. If the range straddles a limit, find out which values can actually occur or obtain a better observation. An expiring permission has its own period of validity. Identify any question still open before relying on the result.

#### SYSE.28:4.3 - Compare placements by the question they answer

Compare evidence reach, response time, user/provider burden, failure behavior and the remaining opportunity for change after each candidate placement. An input check, a provider check and a consumer check may answer different questions.

When another service publishes a verdict, find out what it tested and against which criteria. Could the service pass something you must reject? Start from what your rule would reject and try to meet all the service’s criteria while keeping that reason for rejection. Allow dependent features to vary together. Reverse the comparison and trace the effect of a refusal. Could the service reject an item your rules say to accept, or leave the user without a usable option in time even though no particular item was promised? Where that is possible, test the refusal or combination of refusals that would produce that effect. Establish that its finding covers the item you will use and reaches someone who can act in time. A late notice may help limit further effects without preventing the first one.

Reuse the earlier result when the relevant property is preserved, or derive a result for the later subject or state through a qualified relation. Establish the receiving criterion that follows at that reach. If a particular later observation has been commissioned, account separately for carrying it out.

Start with the checks already required. For a loss still possible on a route in §4.2, try a placement that lets the responsible participant prevent it or limit it as required. Follow the route again with that check in place. Can the participants perform the checks and respond in time when demands coincide? If a gap remains, try adding or moving a check or changing the route. An early advisory check may cheaply find a repairable error. A protected result transfer may let a later receiver reuse its evidence. A decisive control may prevent reliance after an unprotected change. What loss or rework could each additional check prevent that the others would miss? Is that gain worth the effort and delay? Before dropping a check, establish that the remaining combination covers the same subject and reliance and that no separate obligation to perform the check remains.

Compare complete alternatives. A receiver-only check can suffice when it observes the actual subject in time and its qualification covers the question. An early check plus protected continuity can suffice where the protection preserves the relevant property and evidence. Early feedback plus a receiving check can be worth its extra effort when late failure is costly or the transfer is not trusted. Continuous observation may be necessary for a property that changes after entry.

Bind the result to what the action will actually consume. If the action reads a mutable name after verification, it can receive a different subject. Pass a stable identity, hold the relevant state under a qualified mechanism, or re-establish the condition at consumption. Also protect the governing expectation and the checker's authority to attest: an altered trust configuration can invalidate a previously reusable result even when artifact bytes are unchanged.

#### SYSE.28:4.4 - Define every consequential outcome

Describe how to obtain the observation and what the user can decide from it. Can the user distinguish a failed check from a lack of evidence? In the first case, identify which property or acceptance criterion failed. In the second, identify what would resolve the question. If a rule does not apply, establish why. If the checker is unavailable, find a permitted alternative or a still valid result for this use.

When the applicable checks are satisfied, report which criterion the item meets. Establish any permission needed to proceed. If a missing result prevents a decision, hold the affected action and keep independent work available.

Keep advice, enforcement and authority separate. An advisory warning informs a decision. A technical block can prevent an action. An authorized holder may permit a bounded exception under the applicable rule. Record that exception's real subject, extent and conditions where needed; the failed or missing factual result remains failed or missing.

Explain a rejected attempt in the user's terms: which required property was not established, for which subject, and which correction, evidence request or authorized alternative is available. Provide detail sufficient to correct the use without disclosing protected material. Repeated unintelligible rejection creates pressure to bypass the path without resolving the underlying condition.

Treat an exception as a different authorized continuation with its own scope and expiry. Decide how the dependent mechanism recognizes it and what continues to be observed. A later request must not inherit the exception simply because it shares a project label. If an emergency or checker outage needs a fallback, use a fallback already authorized for those conditions, or obtain authorization from the applicable holder before relying on it.

#### SYSE.28:4.5 - Exercise the control where it will be relied on

Establish how the control behaves for its receiving use. Use applicable existing evidence and select any further cases needed, such as normal use, violation, subject substitution or checker unavailability. Confirm that the intended dependent action receives the right outcome and explanation. Check the conditions and result of any authorized exception path.

For consequential reliance, also inspect whether the controlled property can change between observation and use. Identify the actual subject and establish the property at use. Preserve it through the interval, derive it through a qualified relation or check it at use (§4.2). A green check followed by an uncontrolled substitution does not protect the receiving action.

Return the placement, mechanism, outcome interpretation, applicable conditions and remaining gaps. Safety or compliance claims that rely on the control require their own domain evidence; placing the check is not that qualification.

Use qualified evidence for the checker and for the connection between its observation and the dependent action. For a condition that can change during use, establish whether the response arrives in time. If the evidence leaves a consequential failure mode open and an exercise could settle it, or if a test is required, choose an exercise that addresses it, such as a substitution after an early pass, a change in applicability or another permitted entry to the same action. Use trials permitted by the domain. Where a direct trial would be destructive or hazardous, use an adequate safe substitute when needed. A desk walkthrough can test the proposed logic. To rely on the implemented control, use evidence of its operation and the domain property it is meant to establish.

### SYSE.28:5 - Archetypal Grounding

This software example shows how to choose where to verify a property when the item can be replaced in transit. The operator’s installation policy calls for the receiver to verify the origin and build history of the package to be installed. The responsible holder supplies the trust roots and the criteria for accepting that history.

The build service verifies package h1. A registry transfer then supplies package h2, with different bytes under the same version tag. What can the receiver reuse? The earlier verification concerns h1. Apply the verification Method in SYSE.32 to the bytes actually received and keep those bytes identified through installation.

Suppose the evidence identifies a builder that the current policy excludes. The package fails that criterion. If the only evidence available concerns h1, the receiver still lacks evidence about h2. If the checker is unavailable, the cause of the delay is different again. Hold installation in each case unless a separately authorized alternative applies. Seek a compliant build, obtain the missing evidence or restore verification, as appropriate. An unrelated qualified test can proceed.

In a separate delivery, a monitor reports that h2 passed. It accepts any of three builders. The receiver accepts only two of them. The verdict alone leaves the builder in doubt. If the policy permits reliance on the monitor, a trusted report identifying an eligible builder for the delivered h2 can settle that question before installation.

Reuse an identity check through a controlled transfer of unchanged bytes under the same trust conditions. A new download calls for confirming the bytes received. A change of builder policy calls for checking what evidence now qualifies. Production release remains a separate decision.

Compare the complete designs. Receiving verification alone would answer the immediate artifact question, but in this example an early failure can prevent costly transfer or downstream preparation. The selected combination keeps that early feedback and the receiver's verification because they serve different uses. Rechecking unchanged protected bytes at every internal hop would add no further coverage under the stipulated trust conditions.

Now consider a different change. The receiver still has the verified h1 package, but the responsible holder has withdrawn trust in its builder for new installations. Reassess h1 under the policy in force at installation. The earlier finding retains its original scope. The holder can select another qualified source or, where the policy permits, authorize an exception for a stated use.

For a physical example of carrying evidence through a change, the drawing agreed for acceptance specifies a finished coated bore of 20.000 ± 0.020 mm. A qualified procedure is available for measuring the finished part. An earlier measurement guides machining. Can it also settle acceptance after coating?

If only the uncoated part number and an earlier passing measurement are known, obtain a qualified finished-part measurement or other evidence of final diameter. Now suppose the diameter before coating lies in [20.008, 20.012] mm and the qualified process reduces it by [0.004, 0.008] mm. The bounds include relevant variation and measurement uncertainty for this specimen and process. Subtract the largest reduction from the smallest initial diameter and the smallest reduction from the largest initial diameter. The resulting interval [20.000, 20.008] mm fits inside [19.980, 20.020] mm. Every diameter covered by the calculation meets the tolerance, even if neither endpoint can occur.

This settles the dimensional question for the stated case. If the supplier has agreed to measure this finished specimen, perform that measurement or obtain an agreed change. If the process or specimen falls outside the qualified relation, establish its final diameter another way.

For either kind of transfer, specify which result the receiver can reuse, where its applicability ends and which work has to wait for more evidence. Check separately who has agreed to perform an observation.

### SYSE.28:6 - Bias-Annotation

Teams often place controls where tools make them easy rather than where the property can be lost. A preference for early feedback or for one final approval can hide complementary needs. Inspect the actual transformation and reliance, including physical effects that no later software action can undo.

### SYSE.28:7 - Conformance Checklist

- The constraint, subject, applicability and deciding authority are supplied.
- The observation or enforcement Method is adequate for its particular property, or its gap is explicit.
- For each route to use, the check or protection covers relevant changes and substitutions. Where prevention depends on a response, identify who can act on the finding and establish that there is time to do so, including during use where needed.
- Each reuse establishes the receiving criterion through continuity or a qualified relation across the change. A separately required observation is accounted for.
- Failed, missing and unavailable outcomes reach the dependent action with a usable explanation.
- An authorized exception leaves failed or missing factual results unchanged.
- A technical block stops only the dependent action and leaves unrelated work available.

### SYSE.28:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Check early and assume the property survives every later step. | Identify later changes and cover the actual receiving subject. |
| Run the same check at every step. | Separate the questions each check answers. Before dropping a check, establish what the earlier evidence still warrants for this use (§4.3) and whether the check itself is owed. |
| Checker failure means pass. | Preserve missing evidence and follow only an authorized fallback or stop. |
| A green badge grants release authority. | Return the bounded evidence to the actual decision holder. |

### SYSE.28:9 - Consequences

Checks can provide earlier repair feedback and a more credible basis for reliance. Some placements require additional observation or protected transfer, while others become unnecessary duplicates. Explicit unavailable-result behavior can delay the dependent action, but exposes the real constraint rather than disguising a bypass.

### SYSE.28:10 - Rationale

A property's truth at one time or location does not automatically survive transformation, transfer or substitution. Control placement is therefore a question about evidence reach and prevented reliance. Keeping that question separate from policy and authority makes the mechanism useful.

### SYSE.28:11 - SoTA-Echoing

**Adapt** [SLSA v1.2, Build: Verifying artifacts](https://slsa.dev/spec/v1.2/verifying-artifacts), particularly “How to verify,” “Forming Expectations” and “Architecture options.” It compares ecosystem, consumer and monitor verification, permits complementary placements and distinguishes the threats they address.

For engineering uses beyond artifact verification, trace where the required property can change and where an action relies on it. Choose a sufficient combination of observations, protected continuity and responses. For software provenance, SYSE.32 and SLSA supply the specialized verification. For the finished bore, the qualified measurement procedure is a separate supplied premise.

The alternatives differ by what they protect and what they cost. A receiving check can be enough for one use; early feedback is worth retaining when it avoids substantial rework; controlled continuity can support reuse; a changing property can require continuing observation. The selected combination accepts only the added burden that changes those results. Reopen when the subject, trust basis, invalidating operations, checker qualification, protected interval or consuming action changes.

### SYSE.28:12 - Relations

SYSE.26 supplies the supported interaction and failure feedback. SYSE.4 governs evidence reliance, SYSE.13 identifies configurations and SYSE.14 supplies release decision-making. SYSE.32 supplies software artifact verification and SYSE.41 supplies deployment observations. For a missing justification, authorization or specialist qualification, identify the source or holder that can supply it.

### SYSE.28:End
