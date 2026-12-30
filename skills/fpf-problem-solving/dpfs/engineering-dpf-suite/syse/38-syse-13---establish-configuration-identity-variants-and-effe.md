## SYSE.13 - Establish Configuration Identity, Variants, and Effectivity

> **Status:** Stable

### SYSE.13:0 - Use This When

Use this pattern to establish which actual or intended System, unit, configuration or description an engineering question concerns. To which subjects, conditions and times does a description apply? A common part number, version, baseline or status can leave the composition of an installed unit open.

What do you need to establish? Do you need to identify the unit that did the work, qualify a replacement or both? What would change your answer for a second unit of the same design, or for this unit after a repair? Trace the property at issue to the parts, connections, settings or operating history that could account for that change. Use an established configuration basis when it identifies those features for the subject and time in question. Otherwise select the item boundaries you need and establish how the records of units, variants, installations, editions or baselines correspond.

The **configuration basis** is an account that identifies the actual units, intended systems or descriptions in question. What does the evidence establish about them, where does each claim apply, what conflicts or gaps remain and what could reopen the question? Where a decision depends on the answer, include the distinctions it needs (**decision-specific configuration basis**). Distinguish claims about existing configurations
from proposals for an intended System. Descriptions carry the claims; evidence supports them. Track release decisions and
performed Work separately. Use the governing FPF pattern directly when one identity, structure, characteristic, edition,
or temporal claim already answers the question. Use `SYSE.7` when several descriptions must be made jointly usable, `SYSE.14` when a proposed
or performed change must be connected to release, and `SYSE.19` when a changed source may reopen earlier decisions.

#### SYSE.13:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| actual configuration | The constituents, relations and characteristic values that obtain in one identified System during the interval and matter to the question. A configuration description carries claims about that configuration; a database value or dashboard status is not the configured System. |
| configuration item | A designation given to an identified entity for this use because its identity, its place in a whole or a change to it matters. The entity may be, for example, a System, physical part, software-package episteme, or description episteme. The designation creates no universal kind. |
| physical or serial unit | One actual System individual. Its part number, family description, bill of material, variant name, and status record are separate descriptions or claims. |
| product family | A stated grouping of actual Systems or possible-future System referents under a classification and variation scheme. The current claim must say whether it concerns a kind, set, lineage, or description. |
| variant | A combination of design or configuration claims, normally carried by a description and possibly realized by actual units. A variant label does not prove realization. |
| software package and installed realization | In this pattern, a package or build episteme specifies software content. The content installed in a unit and its actual operation in that unit are separate world-side facts whose correspondence to the package needs evidence. |
| description edition | One episteme related to an earlier edition only under an edition-continuity relation. A changed filename, timestamp, or revision number is insufficient. |
| baseline | A selected reference episteme or claim set used for one comparison. Actual configuration, evidential support, authority, and release require their own claims or decisions. |
| effectivity | A claim that a description, change, release, or configuration claim applies to identified subjects and conditions—for example, Systems, serial units, lots, sites, intervals, operating conditions, or a stated combination. A date alone is insufficient when the subject or condition is unknown. |
| status | A claim or decision value about a subject for a use and interval. A value such as *approved*, *released*, *installed*, or *current* in one tool does not establish the corresponding world-side fact. |
| comparison labels such as *as-designed*, *as-realized*, *as-integrated*, or *as-maintained* | Source terms for local comparison roles of configurations and descriptions. Identify the comparison in which the label is used; the label imposes no lifecycle and guarantees no correspondence. |

Record a performance account when the receiving question depends on which Work occurred, how it was performed
or who was responsible for it. Include the performer, assignment and Method only as needed to support that claim.
Keep preparation of the configuration basis distinct from the receiving decision when different Agents have
those responsibilities.

### SYSE.13:1 - Problem Frame

Which design was selected, which variant was manufactured and what is installed now? What alternatives remain under study? Engineering, production, operations and maintenance can each divide the product differently. Determine which distinctions the inquiry needs before trying to connect their records.

A product-data system, bill of material, linked-model infrastructure or naming standard can
preserve identifiers and their links. Identify what each denotes, which
differences matter and what evidence links the record to its subject. For an installation claim,
the subject is the actual unit. One label can hide incompatible granularity; different
labels can denote the same unit under different schemes.

### SYSE.13:2 - Problem

What would settle your question or change your decision?

1. Which actual or intended subject are you investigating—for example, a System, part, serial unit, lot,
   or site?
2. What must you identify separately and why?
3. For each identifier, what does it designate in this record, who issues or maintains it, and which rule or assignment holds over the interval at issue?
4. Which variant and software-package claims are candidates, and which actual units have evidence of realizing
   them?
5. Which constituents and relations obtain for each unit and interval, and which characteristic values are
   supported—for example, installed realizations or parameter values?
6. To which subjects and conditions does each description or change apply—for example, units, lots, sites,
   intervals, or operating conditions?
7. After transfer to another tool, can you still identify which units, connections or settings a claim covers? What supports the match, what else could fit and what would that change for
   receiving Work such as build, integration, release, operation, service, or modernization?
8. Who, if anyone, can settle a disputed identity or mapping? What work relies on the answer and what
   change reopens it?

Without the answers the decision needs, every local record can be internally consistent while the engineering decision
is wrong. Firmware can fit one board variant and fail another; an engineering bill of material can disagree with
an installed unit; a release can name the right part number but omit the units to which it applies.

### SYSE.13:3 - Forces

These tensions recur in configuration decisions.

- A change can preserve or end an entity's identity; reusing its earlier label settles neither case.
- Design, manufacturing, integration, operation, and maintenance need different item boundaries, while receiving
  Work needs supported mappings among them.
- Family descriptions enable reuse; release, service, and failure decisions often depend on serial units and
  installed configurations.
- Extra fields and links cost maintenance, while one omitted unit, edition, condition, or correspondence can
  invalidate the choice.
- Several descriptions can agree with each other and still be wrong about the actual System.
- Automated comparison exposes differences among identifiers, bills, hashes, and editions quickly. Check
  what each identifier denotes, whether the result applies, and which loss the receiver can accept.
- A selected reference basis aids comparison while experimental, installed, and service configurations can
  legitimately coexist.

### SYSE.13:4 - Solution

Identify the systems, variants and descriptions you need to distinguish and where each claim applies. What would it cost to keep that account usable?

Use an established configuration-management arrangement directly when its records, supported mappings and
verification already answer the receiving question. A query or existing report can supply the whole basis.
When something is missing, name the claim that cannot yet be supported and construct only the needed addition.
For bills of materials that group parts differently, [trace the part into the assembly](38-syse-13---establish-configuration-identity-variants-and-effe.md#syse1341---perform-the-move). For an inspection, establish how long its findings support a claim about the installation.

Compare a checked manual reconciliation with maintaining a reusable mapping when either could supply that
addition. Use the same subjects, claim and period for both; include checking, correction and later maintenance
work. A one-off question can justify the manual result, while recurring use can justify maintaining the relation.
Keep the result in the existing account when it can carry the required meaning and evidence.

Use [the record-and-time explanation](38-syse-13---establish-configuration-identity-variants-and-effe.md#syse1344---use-a-record-for-one-configuration-dependent-claim) when the correspondence is unfamiliar; continue with an adequate existing basis when it is already established.

#### SYSE.13:4.1 - Perform the Move

1. **Which differences could change the answer?** What do you need to establish, about which system, unit or description, for what use and over what interval? For a decision, identify who decides and what it depends on. Identify the unit or intended assembly. Trace the operation through its inputs and settings to the part that supplies each. Match that part to the design or to the unit and its installation history (§4.4). What can vary under one design name? Even when a test passes, what differences in build, fit or settings could the result hide? To explore what else could work, consider a substitution or new use that [depends on one of those differences](../../../sections/08-part-b---trans-disciplinary-reasoning-cluster/36-b-5-qd---develop-a-question-from-a-result-or-construction.md#b5qd422---what-can-i-ask-when-everything-works). Would the change work in each configuration? What would tell you before you make the change? A change to one part can affect some claims and leave others intact. Check separately which distinctions an agreement or rule calls for. Use existing item boundaries where they suffice.

2. **Identify actual and intended subjects.** Name the subjects of the inquiry—for example, an actual
   unit, part, site, or possible-future referent. State needed part–whole and structure relations; a product code
   or bill-of-material row is not the bearer.
3. **Choose item boundaries for this use.** Start with what the engineer must locate, replace, authorize or explain. Could the same inventory describe a permitted installation and an incompatible one because the items are connected differently, assigned to different positions or fitted at different times? Keep the distinguishing relation. If parts can move, do you need the history of the position, the individual part or both? Link installation and removal to each affected position. [Which observations follow the same part?](../../../sections/05-part-a---kernel-architecture-cluster/03-a-1-ri---reidentifying-an-object-across-observations.md#a1ri41---recover-the-continuation-question) If the relevant property holds for every interchangeable member of an identified lot, the lot and evidence of membership can suffice. Identify the individual when the question, the action or a traceability obligation requires it. Relate the item boundaries used in design, installation and service to the configuration or correspondence at issue. For a proposed configuration, identify the intended parts and interfaces. Establish the installed relations for a claim about an actual installation.

   **Can either part replace the other?** For each assembly that takes the old part, try the new one against its mating parts over the allowed combinations of tolerances. Can it be fitted without special adjustment or modification on either side? Check the specified form, function and limits on performance, safety and reliability in that assembly. Use common design bounds wherever they cover the combinations. Repeat in the other direction, starting from all assemblies that take the new part. Only if both substitutions work throughout can you draw freely from a common stock on these grounds. Keep any restrictions on selection or traceability. If an adapter or a special setting makes a substitution possible, qualify that configuration. [What to do with stock and installed units](39-syse-14---make-a-release-decision-for-named-engineering-work.md#syse1441---perform-the-move) remains a separate decision.
4. **Resolve identifiers and check the direction of each mapping.** Identify the bearer of each entry under its issuing or maintaining Agent, effective interval and applicable assignment or rule. When relying on a correspondence between entries, state its direction and evidence. A serial number can lead to a part definition used by many units. To identify one unit from that definition, recover the additional binding that selects it. Record any information the correspondence loses.

   **Which assemblies could a design change affect?** For each applicable revision, locate the changed part in the engineering bill of materials. Which manufacturing definitions implement it? Follow each into the assemblies that use it. Check the drawing references, positions and quantities against the build instructions. Could a different grouping account for the same parts? To work backwards, which designs still fit that assembly? A build record may distinguish them. What shows which assembly was actually fitted?

5. **Separate variants, units, packages, installations and editions when they matter.** Identify relevant variant descriptions and any units claimed to realize them. For
   software, identify the package and relevant description edition. When a claim concerns an installation, distinguish the installed realization from
   the package and state its evidence or the gap.
6. **State actual configuration and effectivity.** For a claim about an existing configuration, identify the constituents,
   relations and characteristic values the claim depends on, such as installed parts, interfaces, software or parameter
   values. Give their evidence and interval. State the subjects and conditions to which each description or
   proposed change applies. Identify candidate and intended configurations as proposals.
7. **Choose a baseline only for comparison.** If the comparison needs a baseline, identify the reference description and what you are comparing against it.
   Keep it unchanged for that comparison. An installed state or a decision right requires its own basis.
8. **Check collisions and return the basis.** Align bearer, boundary, scheme, edition, interval, and tolerance
   before comparing. Classify each problem by the action it requires—for example, repair an actual
   incompatibility, reconcile contradictory descriptions, qualify a lossy mapping, obtain missing evidence, or
   accept a harmless naming difference. Identify any work that relies on the answer, who can authorise a revision if needed, any blockers and
   the conditions for reconsidering the affected claims.

**Decide what can be inferred for another unit.** Take the reason the result held for the first unit. For a test result, establish [what was actually tested and with which equipment](38-syse-13---establish-configuration-identity-variants-and-effe.md#syse1344---use-a-record-for-one-configuration-dependent-claim) to the extent that the argument depends on it. Which parts of that reason follow from the shared design and which depended on how that unit was built, fitted, set up or used? For the second unit, check the common premises once against the applicable design and establish its membership and conformity where needed. For the remaining premises, look for evidence about that unit or grounds covering the whole group. If a difference defeats the argument, identify the affected claim and obtain or qualify only the missing part. An agreed inspection of each unit remains due on the agreed terms.

**What identifies a group in use?** A decision can depend on how units are connected or what they share. Trace each unit to the equipment and services it will use. Which units need the same support at the same time? Which draw on one allowance even if they run in sequence? Include other work that competes for the same support over the period that matters to each limit. Could the same list of units describe two arrangements that differ on the property at issue? If so, identify the connection, assignment or timing that distinguishes them. When the operator can choose the arrangement later, identify the combinations that the release decision will need to cover in `SYSE.14:4.1`. A rule identifying the relevant combinations can suffice.

Identification, design, realization, integration, observation, and change Work may overlap. Receiving Work can
rely only on claims whose bearer and effectivity are known for that use.

#### SYSE.13:4.2 - Record the Result

| Field | Required for this use |
| --- | --- |
| receiving use | The question, the interval, any work that relies on the answer and differences that could change it. For a decision, state who decides what. |
| subjects and item boundaries | The actual or intended system of interest or other subjects of the inquiry, the items that need separate identities, the reasons for those boundaries and any required part–whole or structure claims. |
| identifiers and mappings | Entries and their bearers, assigning or maintaining Agents, applicable rules or assignments and effective intervals. For each mapping relied on, give its direction, evidence, what it preserves or loses and its use limits. |
| variants, units, software, and descriptions | Identify the variant descriptions, actual-unit realization claims, software packages, installed realizations and description editions relevant to the inquiry. State any unresolved claim about their correspondence. |
| configuration and effectivity | For a claim about an actual configuration, give the relevant constituents, relations, characteristic values, evidence and interval. Identify the subjects, relevant combinations and conditions to which each description or proposed change applies. |
| reference and collisions | Any comparison baseline and its purpose. For any collision, distinguish incompatible elements, contradictory claims, unsupported or lossy mappings, missing evidence and harmless naming differences, as applicable. |
| maintenance and return | What work relies on this answer, and within what limits? If a revision is needed, who can authorise it? State any obstacles and when to reconsider the affected claims. |

The basis may be published in a form such as text, a table, a product-data query, a model view, or a generated
report. To identify the basis across forms or repositories, follow its edition and provenance. Assess its claims from the evidence for the configured subjects.

#### SYSE.13:4.3 - What Changes in Practice

An engineer can use a result for the product family where its grounds hold across the family. For release or service, which units, variants and operating conditions does it actually cover?

Tools may expose a mismatch without deciding what it means. Engineers address conflicts that could change the answer and leave unrelated inventory alone. When a source changes, reconsider the affected claims;
retain the reference baseline for its stated comparison.

#### SYSE.13:4.4 - Use a record for one configuration-dependent claim

Which state, event or period does the record support? What do you want to establish? An adequate established correspondence can be used directly.

What actual or intended subject does the record describe? Check the edition, how the identifier was assigned and what ties this record to the subject of the claim. A matching name or a later date does not establish that link. Different identifiers can refer to the same unit. What evidence of installation is there beyond a design, plan or status label? Could the same installation have done the job with different parts active? Trace the operation through the connections and settings that selected its path. Which component supplied each relevant setting and which applied it? If you replaced a part, which value would then apply? Use the evidence about the configuration and its connections to find which sources or combinations could actually have supplied the setting. Work out what response each could produce. Keep the possibilities consistent with the trace of the operation. If several remain, seek a record of selection and execution or leave the source open. If none fit, check the configuration, prediction and trace. A selection command alone may leave execution open.

**Distinguish three questions about time.** When was the record made or the account entered? When did the reported state or event obtain? At what time, or over what interval, must the claim apply? The answers can coincide, but one answer does not establish the others. Recover only the distinctions needed by your claim.

An entry date helps recover the history of an account. Use evidence of installation to establish or bound when it occurred. A quotation has its own subject and conditions: it can be written before installation yet cover the subsequently installed configuration, or be written later and still cover a different configuration. Its issue date does not establish the period for which its terms apply.

Place the relevant states and events on the interval in question. Attach an observation to the supported state at its observation time. To extend that observation, look for a replacement, reset or change of setting that could have altered the property. Use an operating constraint or evidence covering those changes to justify the extension. A blank history helps only if a relevant change would have been recorded. Split an interval at a configuration change that affects the claim. Keep unsupported parts qualified.

When a later record supplies a supported correction of the earlier account, revise the affected correspondence and retain the earlier account as history. Entry of that correction is not another physical installation. When the sources do not settle the state or event, state what remains possible and which conclusions that uncertainty affects.

When the traces admit several accounts, [test what the records establish together](../sie/25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together).

**When records concern several units**, check whether the evidence for one unit depends on where the others were fitted or tested. If you cannot tie each test to a unit, can you still establish the property for the group? Conversely, a count of units that passed may leave you unable to select one for use.

##### SYSE.13:4.4.1 - When the change time is uncertain

For a single instantaneous change, which times are possible? Check whether each bound is attainable. If the new state starts at the change, the old state holds at an observation only if the change comes later. Can the change have occurred by the observation? Can it still be ahead? If both are possible, does the answer depend on which state held? If a stopped meter or coarse time stamp hides the order, look for evidence of the sequence ([MNT.12 §4](../mnt/23-mnt-12---maintain-maintenance-information-and-configuration.md#mnt124---solution)).

**How long did each part run?** Use the same change time for both. If the change can occur at any instant `τ` from `a` through `b`, the state is uncertain on `[a,b)`. Consider a run `[u,v)` containing the switch. If the first part alone runs up to `τ` and the second alone from `τ` until `v`, their running times are `τ−u` and `v−τ`. The first runs longest at the latest change, the second at the earliest. Unless those times coincide, adding the separate maxima counts the uncertain interval twice. Every possible split must add up to `v−u`.

If the evidence rules out some intermediate times, use only the remaining possibilities. For several changes, reversals or gaps reconstruct the histories that fit. Count the intervals when each part actually ran, including any overlap. Different duties or measures of exposure can call for a different calculation.

If no history fits, check the records, their interpretation and the assumed changes. Report any unresolved conflict. If at least one history fits, keep each conclusion shared by all that fit. Where the answer differs between histories, identify what you would need to learn about the event and whether that inquiry is worthwhile. For a decision about a single reading, it may suffice to establish whether the change had happened by then. Use a midpoint estimate only on grounds that justify that estimate.

**Return to your task.** Bring back the supported correspondence, its time limits and any remaining uncertainty. Explain which record supports which claim and which changed fact would change the answer. Use the receiving method to decide whether any gap matters, whether a further result is worth obtaining, and what further evidence or permission the task requires. Retain unrelated usable results.

If you came from [EAM.3's first use (EAM.3:4.1)](../../management-dpf-suite/eam/12-eam-3---establish-the-asset-information-and-configuration-ba.md#eam341---first-use-with-two-quotations), return to its quotation task and discussion. If you came from [MNT.12's first use (MNT.12:4.1)](../mnt/23-mnt-12---maintain-maintenance-information-and-configuration.md#mnt1241---first-use-with-a-replacement-history), return to its event and exposure task for the worked calculation. Otherwise return to your original question.

### SYSE.13:5 - Worked Case: Pump-Controller Variants and Ten Installed Units

This example illustrates why one change can call for a design check shared by several units and a separate check of each installation. The manufacturer first needs to decide which of ten installed pump controllers to prepare for a cold-start protection update. The export gives all ten the same product number and status *current*.

Work back from the cold-start decision. The new logic reads temperature through the IO-B input circuit and uses the TS-2 response curve. The package's compatibility statement covers that pairing. Check which units actually have it. Near the switching temperature, calibration error could reverse the cold-start decision on one unit while the other operates correctly. The manufacturer's procedure calls for current calibration evidence for each unit. Finally, can the installer apply the update to the software now on that unit? Check its installed version against the supported upgrade paths.

The following evidence concerns the initial selection for preparation. The decision about monitored service comes later in `SYSE.14:5`.

| Installed units | Evidence at selection | What the manufacturer can prepare |
| --- | --- | --- |
| S001–S004 | IO-A and older firmware. | Exclude these units from this update. The package needs IO-B. |
| S005 | IO-B and TS-2. Current calibration evidence is missing. | Check calibration and the installed software before reconsidering the unit. |
| S006–S008 | IO-B, TS-2, current calibration evidence and verified starting versions on supported upgrade paths. | Prepare these three for installation and verification. |
| S009–S010 | IO-B and TS-2. The database says *installed*. Calibration evidence and confirmation of the software actually present are missing. | Identify the installed versions and obtain current calibration evidence. |

The hardware compatibility statement covers S005–S010 because all six have the specified pairing. Only S006–S008 also have evidence for calibration and the supported upgrade path at this point. The calibration of S006 belongs to its own measurement path. The engineer relies on the respective calibration results for S007 and S008. If a unit already has the changed package, verify that installation. Otherwise check the upgrade path from the installed version before proceeding. Use operating observations for any claim about what actually ran.

Consider moving the sensor from S006. Suppose the channel met its accuracy limit with a correction specific to that sensor. Would the correction move with it? Even if the controller applies it, the controller might read it from the sensor or use a value stored for that input. Trace where the value comes from and which one the new pairing would use. Does the calibration evidence cover that pairing?

A query of a competent CM arrangement could return these groups with their evidence and applicability; that
would be sufficient for this configuration question. Here the existing records supply the unit and inspection
facts, but the export does not supply the correspondence between the two bills of material. The engineer
compares checking that correspondence once with maintaining a reusable relation for later queries. For this
one-off ten-unit comparison, the team accepts the manual checking effort and keeps the checked correspondence
with its existing change account. It does not undertake continuing mapping maintenance without a use that
justifies it. Both alternatives need the same calibration and installation evidence.

The engineering bill of materials identifies a board item. For each applicable manufacturing revision the engineer traces that item to the board and harness entries in the manufacturing bill and checks which assemblies were fitted to the units. Several harnesses can go with the same board. A board item alone leaves the choice of harness open. To identify the engineering item from the assembly, check the correspondence for that manufacturing revision. The two bills together still leave installation routing open. For this choice the manufacturer has established that the supported harness arrangements preserve the input connection used by the logic. A change involving cable routing would need that additional detail. The engineer leaves individual fasteners outside this comparison because their identity has no bearing on the input circuit or upgrade path. Check the correspondence again if the bills or the question change.

Suppose a new board accepts either harness. The old board lacks the socket for the new harness. The boards therefore cannot be issued interchangeably from stock. With the old harness, both boards passed the same fit and performance tests over the specified operating range. Did the technician have to adjust a connector? Which combinations of mating dimensions did the trials cover? If the new board fits every assembly that takes the old one, across the allowed tolerances, without special adjustment or modification on either side and meets the product specifications in each (§4.1, step 3), it can replace the old one. The reverse still fails. Keep the harness restriction even if both boards appear under one catalogue heading.

The proposal identifies S006–S008, the package edition, the operating temperature range and the installation and verification work to undertake. S001–S004 are incompatible with this package. For S005 and S009–S010 the stated evidence is incomplete. A reference configuration can guide the comparison. Inspection and installation records establish which units match it.

What if the supplier corrects the temperature range covered by the calibration basis? Keep the supported identification and installation results. Reopen the temperature claim for the part of the range that lost support. In `SYSE.19:5.2–5.3` the team has since installed the package on S006–S008 and obtains new evidence for cold operation before the service decision.

The configuration basis can inform `SYSE.14` and bound the integration Work in `SYSE.11`. A claim that installation occurred or operation succeeded
needs evidence for that unit and use. Permission and release require decisions under the applicable authority. A changed board,
sensor, package edition, calibration source, inspection, or release question reopens only the affected unit and correspondence claims.

**When the full pattern is unnecessary.** If a laboratory engineer needs only to know whether one already
identified controller contains IO-B at the current inspection time, direct System, structure, temporal, and
evidence patterns answer the question. A product-family configuration basis adds no value.

### SYSE.13:6 - Bias Annotation

A practitioner can mistake a configuration record, including a selected baseline, for the configuration of a physical
unit. Software-centred records can hide installed hardware and effectivity; hardware-centred records can collapse software packages and description
editions into part numbers. For a claim about an installed configuration, identify the physical unit and the interval the claim concerns. If the claim is about operation, [what actually ran?](38-syse-13---establish-configuration-identity-variants-and-effe.md#syse1344---use-a-record-for-one-configuration-dependent-claim)

A signal such as an official identifier, required form, vendor schema, digital-thread label, or declared
conformance status supports only the claim it records. Project use and configuration
correspondence require their own evidence. Use expert judgment with an explicit
epistemic status when broad field evidence is unavailable.

### SYSE.13:7 - Conformance Checklist

- [ ] The account answers the engineering question or states what it leaves open. What differences could change the answer? Which distinctions does an agreement or rule require?
- [ ] Item boundaries and identifiers resolve the subjects the work must distinguish. For a family or lot, establish which claims follow from shared properties and which premises need evidence for each unit. Check the membership and operating conditions on which that conclusion depends. For joint use, the configuration basis distinguishes the arrangements whose differences can affect the result.
- [ ] A substitution claim covers the stated direction, mating parts and operating range. For [unrestricted interchangeability](38-syse-13---establish-configuration-identity-variants-and-effe.md#syse1341---perform-the-move), either part fits and meets the product specifications in all those assemblies across the allowed tolerances, without special adjustment or modification on either side.
- [ ] What ties each description, package, installation or observation to the configuration in question at the relevant time? If the evidence leaves the history open, [what can you still establish?](38-syse-13---establish-configuration-identity-variants-and-effe.md#syse13441---when-the-change-time-is-uncertain)
- [ ] Each load-bearing effectivity claim names the units or lots, sites, intervals, and conditions required by
      the use.
- [ ] Cross-scheme mappings state direction, preserved meaning, loss, evidence, and use limits.
- [ ] Any baseline serves the stated comparison; configuration claims carry their evidence limits; a required
      release or permission is distinguished from performed installation.
- [ ] The basis records any collisions, unsupported correspondences or missing evidence, along with the work affected, any authority needed for revision and when to reconsider the claims.

### SYSE.13:8 - Common Failures and Repairs

These recurring failures can change the engineering decision:

| Failure | Repair |
| --- | --- |
| Treat one identifier as one bearer everywhere | Resolve the entry under the rule or assignment governing each use. State which correspondence the available evidence supports and in which direction. |
| Treat configuration item as a universal kind | Use it as a local designation of an already identified System, part, software package, or description selected for this use. |
| Treat a variant as an installed unit | Keep the variant description and unit separate and require realization evidence. |
| Treat latest as applicable | Name the edition and effectivity; current publication does not establish compatibility with the unit. |
| Treat a baseline or green status as reality | Keep the reference or status episteme separate from the observed configuration. |
| Make one product-data system the ontology | Trace one change of part or connection in the installation and the records it produces. If the same entries fit different installations, seek the missing distinction in build, inspection or service evidence (§4.4). |
| Inventory everything before deciding | Start with what the engineer must locate, replace, authorize or explain. Could changing a connection, position or installation date change the answer without changing the inventory (§4.1)? Distinguish items only as far as the answer or traceability obligations require. Where either approach suffices, compare the effort of checking once with that of maintaining and correcting records over the required period. |

### SYSE.13:9 - Consequences

Release, integration, service, and modernization decisions can identify the units and descriptions they concern.
An engineer can reuse a family result while retaining the differences that matter for each unit, and cross-tool automation can support comparisons
through identified entries and supported correspondences between their referents.

The cost is maintaining selected identifiers, mappings, evidence, and effectivity claims. Some questions remain
unresolved until actual-unit observation or authority is available. Application profiles may need specialized Methods for domain relations—for example, interchangeability,
software-package identity, regulated genealogy, ship configuration, or electrical
qualification.

### SYSE.13:10 - Rationale

Each record can be correct and still leave it unclear which unit an engineer could change or release. Which differences could change the answer? These tell you where you need separate identities and evidence linking the design, package, installed configuration and status to the right unit. Leave out distinctions with no bearing on the work or the obligations to keep records.

Effectivity is load-bearing because change rarely applies uniformly across a family. Time is only one condition;
another condition—for example, serial unit, lot, site, installed part, software realization, environment, or
operating envelope—may determine applicability.

### SYSE.13:11 - SoTA and Source Use

**Working question:** How can an engineer obtain a configuration basis for an engineering question while keeping the
necessary correspondence work affordable?

The selected line is tailored configuration management whose result is qualified for the receiving use.
Use a competent existing CM query or report when it already supplies the needed subjects, configuration,
evidence and applicability. An established linked-model view can likewise suffice for a description comparison
whose correspondence to the receiving subjects is already supported. Use those sufficient results directly as described in :4; another configuration account would add
maintenance without improving the answer.

When those results leave a consequential gap, use :4.1 to connect the selected item
boundaries, directional mappings and effectivity to that question. Section :4.4 develops the record/event/use
time distinction and uncertainty treatment needed for a time-dependent claim. A shared model can supply some
of these relations; it needs additional evidence when a description comparison is being used to claim an
installed state or a historical interval. A CM arrangement that already supplies that evidence remains
sufficient.

A single comparison may need only a direct check. Keep the evidence the work and any traceability obligations require. Before maintaining a mapping or shared model, compare what it would save in repeated checks with the cost of establishing it and keeping it valid as each side changes ([SYSE.7 §4.1](28-syse-7---keep-engineering-descriptions-usable-together-for-d.md#syse741---perform-the-move)).

| Source answer considered | Disposition in this Method | Scope of the comparison |
| --- | --- | --- |
| [NASA Systems Engineering Handbook §6.5](https://www.nasa.gov/reference/6-5-configuration-management/), official CM guidance on identification, change management, status accounting and verification | **Adopt** the connection between product information, controlled change and verified incorporation; **adapt** it to the decision-specific basis at :4. Use its existing implementation directly when it supplies that basis. | The maintained page was updated in 2023 and presents NASA's programme practice. Its phase baselines and organizational arrangements are not required for every use here. The guidance supplies a serious CM answer, not comparative effectiveness evidence. |
| Frank B. Watts, *Configuration Management for Senior Managers* (2015), pp. 35–38 on interchangeability, and treatments of part changes, bills of material, effectivity and field changes | In §4.1 step 3 and §5 distinguish two-way interchangeability from one-way substitution. Trace actual incorporation separately. Its online processing and coordination can support a competent existing arrangement. | This historical practitioner treatment supplies substantive CM methods. Its particular numbering, departmental and approval policies require their own fit; they are not universal conditions of this configuration basis. |
| [Meta, Inside Prometheus, “The 72-GPU Failure Domain” and “Fault Recovery”](https://engineering.fb.com/2026/10/19/data-center-engineering/inside-prometheus-meta-gigawatt-scale-supercluster/) | In §4.4 distinguish the equipment installed from the equipment doing the work. A spare GPU can take over while the rack remains assigned to the job. | Rack allocation alone cannot identify the active GPU. This account describes possible transfers, not the history of any particular run. |
| [Brovar, Sadeghzadeh and Fortin 2024](https://doi.org/10.1017/pds.2024.40), §§3–4, engineering/manufacturing relations | **Adapt** the explicit relations between differently grouped descriptions in :4.1 steps 3–4 and :5. Use an adequate existing mapping result directly. | The engine-front-mount construction follows engineering changes into manufacturing assemblies. The implemented direction does not establish reverse use or general scale; the controller case retains that directional qualification. |
| [Wu et al. 2025](https://doi.org/10.1016/j.aei.2025.103490), heterogeneous-model integration and versioning | **Adapt** shared semantics, traceability and model-version relations where they supply the required description comparison. Retain this as a competing construction for repeated model use. | To use the landing-gear model result for a physical unit or its effectivity, establish the corresponding evidence in :4.1 steps 5–6 and, when time matters, :4.4. |

Reopen only the affected conclusions or choices when a new use needs a lost mapping detail, changed evidence alters effectivity,
or recurring work makes another adequate arrangement worth its maintenance cost. A better source procedure
changes the relying step only where its subjects, conditions and result fit.

### SYSE.13:12 - Relations

- `A.1` and `A.1.SCR` distinguish actual Systems from intended referents. `A.22` governs selected structures,
  `A.19.SPR` state-like claims, and `C.27.TA` temporal aspects. Use the relevant identity, structure and temporal results when preparing the
  configuration basis.
- `C.2.1` keeps descriptions, editions, subjects, reference schemes, carriers, and publications distinct. `A.10` and `B.3` supply the applicable evidence and assurance methods. Connect
  the evidence to the subject, conditions and interval of the configuration claim. An installed-state claim needs evidence for the identified unit.
- `F.10`, `A.21`, `A.2.8.PER`, `C.11`, `A.15.1`, and `A.3.4` distinguish status, gate, permission, choice, Work,
  and transformation from configuration claims.
- `SYSE.6` can supply applicable architecture constraints. To use them for another configuration, establish the part, interface or operating-range relation on which the constraint depends. Identify actual configuration through evidence for the relevant item.
- Identify which configuration facts carry over to the change, release or integration increment considered in `SYSE.14` or `SYSE.11`. Use separate authority for release and unit-specific evidence for a claim that a change was carried out.
- `SYSE.7` coordinates several decision-usable descriptions. `SYSE.19` revalidates decisions after a relied-on
  source changes. Co-use creates no additional dependency or temporal order.
- Application profiles—such as software, electrical, mechanical, manufacturing, medical-device, ship, or
  building profiles—may specialize item identity, effectivity, interchangeability, evidence, and release when
  the kinds or uses of Systems designated as project systems-of-interest change the working move.

### SYSE.13:End
