## SYSE.29 - Decide Whether and How to Migrate or Retire a Supported Platform Path

> **Status:** Stable

> **Normativity:** Guidance within the stated engineering use; examples are illustrative.

### SYSE.29:1 - Problem frame

Use this pattern when deciding whether or how to change or retire a supported provision on which users, retained state, dependencies or support promises rely, or when an external change already affects those uses. Start by finding the affected uses and what must remain obtainable or transferable. Identify separately what users still need, what each provider has undertaken and who can agree a change. Use those grounds to judge continued support, any proposed receiving path or an authorized end of reliance.

Decide what to keep, change or end for the uses in question. Identify any missing information about users, permission to move, compatibility or recovery that prevents the decision. When a change is selected, show who can move first, what they need and what the rest will still use.

Use SYSE.27 when the old/new interface meaning is still undecided. A private unused prototype with no retained state or external obligation does not need this migration Method. A live provision cannot be treated as that prototype merely because recent traffic is zero.

### SYSE.29:2 - Problem

A new path can be technically available while existing users cannot perform their work through it. Old records may remain readable only through the retired service; infrequent recovery tasks may be absent from recent usage logs. A nominal rollback can restore an old executable while leaving incompatible data behind.

Keeping every old path indefinitely is not a solution either. Unsupported dependencies, security risks and maintenance burden can make continuation unacceptable. State how each remaining use or obligation will be supported, transferred or ended under the applicable authority, or say what remains unresolved.

### SYSE.29:3 - Forces

| Force | Practical tension |
| --- | --- |
| Improvement and continuity | A better path may change the assumptions of users who cannot move immediately. |
| Retirement and retained state | Stopping new requests does not remove stored information, evidence or future recovery use. |
| Coexistence | Two paths can lower transition risk while increasing maintenance and compatibility burden. |
| Complete knowledge | Actual consumers may be hard to enumerate; uncertainty must be handled without inventing either zero risk or an endless support promise. |

### SYSE.29:4 - Solution

#### SYSE.29:4.1 - Recover the affected use and obligations

Combine use observations with evidence of dependencies: configured clients, templates, scheduled and recovery work, retained records and provider commitments. Name the population and interval the evidence covers. A quiet observation window does not establish absence of infrequent use.

For each use, find what the consumer still needs to do and what the provider has undertaken to supply. Check which configuration, records, rights and support the work depends on. What would that consumer lose if the old service stopped today? Where a reference to the old service survives, find out whether anyone still uses it or has the right to call on it.

Who can authorize a change, who can provide the replacement and whose agreement does the change need? Use SYSE.18 where an independent provider controls availability, notice or withdrawal. When a provider can withdraw an operation while users still have a claim on the result, identify who has to arrange another way to supply it or agree a remedy.

**Find which users can move independently.** Suppose one moves and another stays. Could work through one version change data, occupy a fixture or consume support time the other needs? Try the reverse order. Check access, interchange of results and recovery for both users in each arrangement. For more users, check combined demand, including those who must stay on the old version. A common dependency can allow both uses if the resource can serve them together. Where a proposed order would prevent one use, consider changing the order, protecting that use during the transition or moving the dependent users together.

Establish what users must still do after the last ordinary request. Use the evidence that can reveal each consequential dependency, including interface contracts, records of use or the account of a user who knows an infrequent task. Recovery, interpretation of retained results and reproduction of an earlier configuration can create a future need even when no new production work is planned. When information about a consumer remains unavailable, state what observations were possible and which consequential reliance is still uncertain.

#### SYSE.29:4.2 - Compare the transition choices

Consider continued support, narrowed support, coexistence, adaptation, replacement and retirement against the actual user result and constraints. Include the burden and risks of keeping the old provision as well as those of moving.

Where can the old and new configurations work together? Take a task still due. Follow a saved result through the operations that wrote it and those that must interpret it. Try reading and updating the same case in each permitted order. Compare the effects, including any choice or distinction the other version cannot express. Identify shared interfaces and operations only the new version can perform. Restoring the old executable leaves the intervening writes in place. Use [SYSE.34 §4.6](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3446---derive-the-transition-from-compatibility-in-both-time-directions) to decide how far back you can go with those data and how long you need a reader for them. For physical recovery use the applicable domain Method.

If the choice of replacement turns on how to obtain an engineering contribution, compare the complete alternatives in SYSE.24. Migration planning does not prove that the proposed replacement is the better arrangement.

For a proposed transition, work forwards from the old state and backwards from the receiving use. Identify the first point at which the new path can supply the user's result, and which old dependencies remain necessary until then. Decide where old and new provision may both be available, which one accepts changes to shared state, and how effects made on one side become usable on the other. Where conversion or synchronization is necessary, identify a qualified way to carry it out. A promise to keep two stores in sync leaves that operation unspecified.

After each change that could affect return, trace the work needed to restore the old use from the state then possible, with the tools, rights and time still available. New-only data, a removed decoder, a revoked permission or consumed material can prevent return. A later conversion may make it possible again. If the loss is permanent, work back from it through the time and means needed for return. Is any start still feasible? At the latest limit, check whether return can still succeed. If it has to start strictly earlier, secure an earlier opportunity. For each interval without a usable way back compare forward repair, a separately qualified restoration with a stated loss and an authorized interruption. Include those limits in the choice of transition.

Choose how long to keep both services by identifying the work each consumer and provider still has to do. Can the available staff, services and tools cover preparation, normal service, the move and recovery together in the time available? If a provider’s withdrawal date leaves too little time, compare temporary assistance, a narrower service, an alternative provider and an authorized end to the use. Establish which changes the existing agreement allows and which need a new decision.

#### SYSE.29:4.3 - Construct one executable next increment

Start with a use that can move under the actual permissions, together with any uses that have to move with it. Work back from withdrawal of old support. Fit the remaining moves, notices, checks and possible recovery around continuing work. Before the trial outcome is known, choose preparations that leave a way to finish whatever happens. At each later choice, find one action that works for all outcomes the participant still cannot tell apart, including when a report is late or missing (§4.1 and SYSE.20 §4.1.4). If you propose widening the change later, include a case that tests what the next group shares with the first. Identify the old and new configurations and state, what to transfer or convert, the dependencies and help needed, how the consumer can check the result and when return would cease to work.

Specify what will stop expansion: an unusable result, an unqualified variant, unknown partial effects, a lost support commitment or a violated constraint. Retain the previous path only where its continuing risk and obligations allow it. If no safe return exists, make the forward-repair or outage condition explicit before the change.

Explain the change where users rely on the provision. Give them the information they need to act, including any replacement entry, differences that affect their use, their required action and where to get any support they will need or have been promised. A date alone cannot establish that a replacement works for their use or that they may move.

Supply the means of moving as part of the increment. Establish which inputs the migration tool can convert, how the operator can recognize a usable result and how to recover from material partial effects. If the transition depends on assistance or support has been promised, establish who can supply it when needed. Supply the change its actual consumer needs. A program may need an updated adapter and a way to verify the resulting operation. Who must learn to perform an action or decide how to work during the move? Arrange the practice or other help that participant needs. Demonstrate a specified action where that will help. If a team, individual or AI agent needs practice in choosing or developing the way of working, let them try with the task, inputs, access and help they would have during the move. Leave that choice to them and give feedback on what they do. Establish readiness from evidence of the required capability, including prior work where applicable.

Arrange the increment with the users and providers who must perform it. Confirm the available window, preparation, access and resource demand together. If the same specialist must support ordinary use and the trial, reserve a feasible interval or change the increment. This is coordination of existing responsibilities; redesign assignments only when the existing ones cannot supply the work.

#### SYSE.29:4.4 - Exercise the receiving use and its failure branch

Establish qualified receiving use before widening reliance. Trace a representative consumer’s operations with the old state, permissions, variants and partial failures the transition must cover. Reuse a matching qualified result or derive what the conversion preserves from the two formats and the conversion rules. If a remaining question about performance warrants a trial, use the receiving conditions or identify the exercise as a rehearsal. Carry out any separately agreed exercise even if earlier evidence already establishes readiness, unless the parties change that agreement.

After an interrupted step, identify what could have changed and which effects matter to the next use. Resolve any uncertainty that could make the proposed continuation unsafe. An authorized retry may proceed when the procedure is qualified for all remaining states. Test a claimed return or forward repair under its applicable conditions. An ordinary successful case does not qualify an unexercised failure or infrequent-use branch.

Compare what the consumer can now do with the intended use and check any promised result separately. Observe how the burden shifts between users and providers. If a change affects compatibility or recovery, pause only the move that depends on it. Restore the missing support where possible or take the gap and its effect to those who can change the transition plan or terms.

Use each trial result only for matching receiving conditions. A shared qualified conversion can cover several identical input classes, while an unexercised data format or different permission model remains separate. Expansion should either stay within the qualified class or obtain the missing evidence for the new class. Recheck joint provision when expanding, even within the same class. Sampled success does not establish that every consumer moved; establish actual transition from the states and uses that changed.

After a move, observe the next consequential use, including delayed tasks where feasible. Retain only the former provision needed by the selected recovery or residual obligation. When a new defect appears, reopen the affected conversion, access or receiving operation rather than rerunning unrelated successful migrations.

#### SYSE.29:4.5 - Give retirement an explicit scope

For each use still covered, establish how the user can obtain the result after the change. Check an actual transfer, continued support for that use or an available outside service. Where the use will end, identify who can decide, what the parties have agreed and which rights and obligations remain. If any use is unresolved, identify how this affects the proposed closure.

Decide separately when to stop new requests, remove an interface, release resources or delete records. Who might need to interpret retained records later? Check whether that user can still identify, read and use them with the tools and permissions that will remain. An export may also need a decoder, configuration information or continued help.

Update instructions and support information as availability changes. Remove access or resources only under the applicable authority and retention terms. Where an authorized decision accepts uncertainty about residual use, state what loss could still occur and how to respond. Return what can end now, what still has to run and the evidence or decision needed for each remaining change.

### SYSE.29:5 - Archetypal Grounding

This example illustrates how to choose who can move first and when the old service can close. Three teams use recipe v1 to create preview environments. Two use it daily. The third uses it for quarterly recovery exercises. The agreement covers all three uses and permits equivalent replacement once each team has verified its use and the agreed notice period has elapsed. Recipe v2 is available for routine work.

Thirty days of logs show no requests from the recovery team. What would happen if the provider stopped v1 today? The recovery procedure names v1 and the records needed for the next exercise are in the old format. Trace each item needed for recovery from the old record through the available decoder to the operation on v2. Ask the team about any use the procedure leaves unclear.

The daily teams need a configured environment they can connect to. Suppose the provider can run both versions during the transition, the teams have the necessary access and support, and their changes cannot affect each other’s state or the recovery exercise. The agreement allows each team to try v2 and move voluntarily while v1 remains available to all three. The first team can move without committing the others.

In a trial the first team requests the same service artifact, synthetic data and test on v2. It checks the returned configuration and connects successfully. In a second trial the request times out after allocating resources. The operator locates the partial environment, checks what changed and either completes the configuration or uses the tested return to v1 after accounting for the partial allocation.

The first team confirms the result and moves. The second checks its own environment configuration and connection before moving too. The recovery team still needs to restore an environment from the retained metadata. A successful connection to a new environment would leave that question open.

The agreement requires the recovery team’s own verification. Once it has a way to read the old records, the team can verify recovery by trying its procedure on v2. If it cannot recover, keep v1 for that use where possible, find another provision or agree to change the undertaking. If the exercise succeeds, check who can authorize the move and which notice and retention terms still apply. A decoder or qualified conversion can remain necessary after the old request endpoint closes.

Suppose the provider supplies a tested decoder for the metadata. It preserves the identities of the artifact, recipe and synthetic data and the references to earlier results. The recovery team uses it in a successful exercise on v2 with its own access. All three teams now have working alternatives. They confirm their moves. The provider gives notice and waits for the agreed period to expire. It can then stop accepting v1 requests and close the endpoint. Keep the decoder and protected evidence available for the applicable retention period. Deleting the records remains a separate decision.

Now suppose an external provider withdraws the old endpoint before the exercise. Even if the provider were to restore the endpoint, v1 could not read new records written only in v2’s format. Postponing the write can preserve the data in a readable format. Who can now run the recovery procedure? Check what each provider still owes and which remedies the agreement allows. Compare an outside recovery service, delaying the change of format until the team has a qualified way to use the old data, and an interruption agreed with those entitled to decide. If the old endpoint is already gone, delaying the write alone leaves a gap in recovery. Report it and keep the unaffected daily uses running where their own arrangements permit.



For a physical example, compare two orders at the end of a machining contract. If the parties agreed to transfer specified equipment in working order, programs and the rights to use them, establish delivery, usability and transfer of those rights. If the customer ordered conforming parts and permits another setup, a successor can supply them with its own qualified equipment and rights. For work already in progress, identify the lots and evidence still needed and who remains responsible. Material already removed may call for segregation, inspection, rework or replacement under the applicable engineering decision.

For each use, establish what has moved and whether the consumer can do the work. For each remaining obligation, find out who will honour it or on what authority it has changed or ended. These answers determine which parts of the old provision can close.

### SYSE.29:6 - Bias-Annotation

Daily traffic makes ordinary users visible and hides infrequent recovery, archived-data and seasonal uses. The team funding the replacement may understate coexistence burden, while the team maintaining the old path may overstate the need to preserve it forever. Compare both risks at the actual reliance boundary.

### SYSE.29:7 - Conformance Checklist

- The evidence covers the users, dependencies, retained state and support obligations included in the decision. A complete record of requests can settle a question about traffic in its period. For retirement, account also for any right to make a future request.
- The comparison identifies what each consumer can still do during coexistence and after the change. It explains which uses can move separately and which depend on one another.
- The selected move fits the available permissions, support and capacity alongside continuing work. The receiving users can check its result.
- Partial effects, return and forward-repair limits are explicit.
- Retirement distinguishes interface availability, resource removal and retained information use.
- Remaining obligations receive a truthful disposition, including any authorized residual exposure.

### SYSE.29:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Zero traffic proves that a path is unused. | Inspect configured and infrequent uses and qualify the observation window. |
| The new endpoint exists, so migration is complete. | Trace how each use can obtain its result with the relevant prior state and permissions. Reuse matching evidence and carry out any further exercise needed or owed (§4.4). Establish who actually moved from the changes in state and use. |
| Rollback means reinstalling the old binary. | Recover data and interface compatibility and the qualified recovery operation. |
| Keep the old path forever to avoid every risk. | Compare continued-support risks and select a bounded disposition with the actual holder. |
| A file export completes exit. | Check retained meaning, identity, rights and the receiving capability. |

### SYSE.29:9 - Consequences

Users can move through bounded qualified changes, and removal can proceed without silently abandoning state or support. Coexistence and interpretation of old records can remain costly. Explicit withdrawal may still be necessary; it is a decision about actual consequences.

### SYSE.29:10 - Rationale

A supported path connects users, results and continuing obligations. Changing its interface does not by itself change all those relations. Evidence of the receiving users’ results, from prior work or needed trials, and explicit decisions about remaining obligations establish which support can end and which must continue.

### SYSE.29:11 - SoTA-Echoing

**Adapt** the operations and feature-removal treatment in the [CNCF Platform Engineering Maturity Model](https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/). It includes migration assistance, responsibility and ongoing operation. Its levels are contextual guidance, not a required target or a retirement timetable.

**Adopt the distinction**, from the [Kubernetes deprecation policy](https://kubernetes.io/docs/reference/deprecation-policy/), between ending a served version and retaining the ability to decode stored information. Its version-conversion and rollback conditions are useful comparators for coexistence. Kubernetes' own guarantees and notice periods remain local to Kubernetes.

Against that developed provider policy, this pattern adds a way for consumers to identify uses that must move together, obtain a receiving result with its old state, and find when return is feasible, when it could cease or become feasible again and which obligations would remain. If an existing provider-managed transition already supplies these results and covers the consumer’s use and conditions, you can use it directly.

The practical alternatives are bounded continued support, coexistence with qualified conversion, replacement and an authorized end of reliance. Choose from their actual capability, support burden and consequences. Reopen on an overlooked consumer, changed state correspondence, failed receiving use or changed withdrawal terms. Physical transfer still needs its own tooling, rights, process qualification and recovery result.

### SYSE.29:12 - Relations

SYSE.27 supplies the old/new interface decision. SYSE.13 identifies configurations, SYSE.14 supplies release decisions and SYSE.18 handles independently governed providers. SYSE.24 compares ways of obtaining an engineering contribution. SYSE.34 supplies software/data recovery; SYSE.25 uses later task evidence to choose the next improvement.

### SYSE.29:End
