## SYSE.53 - Resolve a Usable Composition of Independently Released Components

> **Type:** Method
> **Status:** Stable
> **Normativity:** Guidance for the stated digital-component use; the worked catalogues are constructed examples.

### SYSE.53:1 - Problem frame

Use this pattern when choosing independently released software components or documents one by one leaves their joint use in doubt. Will the programs recognise one another’s objects? Will each calculation use a definition compatible with the one used to produce its inputs?

Do you need **one combination that works**, or should some components be updatable independently? Follow a value, file, call or definition to its use. [What must the components share](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5343---choose-what-must-be-shared) there: one loaded instance, the same release, compatible meanings? That tells you which choices to check together. If participants may choose versions freely, check all combinations they can bring about. Can each installer choose settings in time on what reaches that installer, so that their choices work together throughout (§4.5)?

Return a proposed configuration and the grounds for using it, an explanation of the conflict within the alternatives examined or a statement of what remains to be established or tried. If participants want to keep choosing independently, identify the choices they can retain and which ones they would have to coordinate.

In the wider work of engineering independently changing components, use this method to select or revise a **digital configuration** before realising it. Include executable packages, their data and definitions, and independently released documents. Distinguish the document, the software that reads it and the machine doing the work. Providing the environment and deciding the professional question in the documents remain separate jobs.

Use a fixed combination directly if it still works for this operation and the operator may use it for this recipient with the support the work needs. [What if only the operator or recipient has changed?](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5348---reopen-only-what-a-change-defeats) To rebuild known inputs, see SYSE.30. To provide known working conditions, see SYSE.33. A source sufficient for one reading does not need a package catalogue or resolution exercise.

### SYSE.53:2 - Problem

A dependency declaration can hide the work it serves. A citation can help a reader locate a source. A joint inference can also depend on two accounts using a common definition. A tool may allow two versions of a library to be installed even though objects made with one are rejected by the other. Treating every reference as a reason to install the same release everywhere restricts choices. Ignoring what is exchanged can make the selection unusable.

A resolver is a tool for selecting a combination from the available versions. It checks the conditions it receives. If those omit an interaction that matters, the combination it finds can fail in use. If they assume a shared component where separate instances would work, the resolver can exclude a useful arrangement.

A supplier can publish a new version while installations still run the previous one. Who can offer a change? Who can approve it, and what actually selects the release at each installation? Who has undertaken to keep the combinations working?

### SYSE.53:3 - Forces

| Force | Practical tension |
| --- | --- |
| Shared use and isolation | One shared instance can preserve identity and reduce burden; isolated instances can avoid a version conflict but require a supported exchange boundary when their results meet. |
| Precision and effort | Useful constraints expose failures early; an elaborate model of irrelevant relationships increases work without improving the decision. |
| Automation and judgement | Search can check declared relations; a qualified specialist may still need to establish what those relations mean. |
| Retention and change | A fixed composition supports reconstruction; a retained edition may lose a needed correction, source availability or permission. |
| Feasibility and preference | The newest or cheapest candidate may be attractive, but cannot compensate for a failed mandatory condition. |

### SYSE.53:4 - Solution

*Where do the results meet? What must still work there? What has to be shared? Who may change what, and when? What will each installer know in time? Which choices work together? What would we have to change to restore the choices we need?*

#### SYSE.53:4.1 - Recover the consuming use and release boundaries

Start with the [acceptance test for the operation](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). What does the receiving system or practitioner have to accomplish, under what conditions and for whom? Follow a value, definition, file or call to the step that uses it. What behaviour does that step depend on? What could fail if the component changed or disappeared? Check the answer against actual use and any interface the operation will rely on. Follow every contribution the operation needs. Where several uses can affect one another, include their joint conditions.

**Locate the choices.** Follow the release from the supplier’s offer through any local override to what starts on the installation. Compare the decisions each participant can make with the permissions and support in the agreement. Who can select a version, enable a feature, change a default or fall back to another provider? When must each choose, and what will they know then? Who has promised support for which combinations, on which installations, to which users and for how long? Check the right to use each combination separately. Two users of the same installation can have different rights. A release can work outside the support agreement. A failure within its scope can give grounds for repair or renegotiation.

Choose a release unit where a supplier can change or offer an independently selectable result. Keep tightly coupled files together when the receiving use has no meaningful independent choice among them. Separate a tool from its documentary account when either may change without the other. A citation need not introduce another package.

Identify the release and variant apart from where to obtain them. Keep the issuer, edition, features, target environment, content identity and acquisition conditions as needed. Equal labels or addresses can lead to different content, different addresses to the same content (SYSE.13).

The catalogue is the set of alternatives available for this decision, with its edition or observation interval. State its limits. If the task needs an unavailable component, a search over the present catalogue can identify that absence; obtaining or developing an alternative is a separate next result.

#### SYSE.53:4.2 - Derive selection constraints from the relations that matter

What would a preferred edition enable? Test the effect on the operation. Does an agreement or governing rule also name an edition? An agreement can exclude a technically sound alternative. Consent to try an edition cannot make an incompatible exchange work. Rank preferences only among feasible choices.

| Relation in the consuming use | What the engineer needs to establish |
| --- | --- |
| A release includes another artifact. | Which artifact belongs to that release, and whether it can be selected independently. |
| A build consumes a compiler, generator or library. | The versions, features and target conditions under which the specified output can be constructed. |
| One running component invokes another or exchanges values. | The required operation and behavior, including type identity, state, errors and resource conditions that can change the result. |
| Two arguments use one definition or interpret the same data. | The qualified meaning and scope needed for that joint use; an identical term is insufficient. |
| Work by one Method supplies an input to work by another. | What result reaches the second operation and whether it applies to the item and configuration in use. If the engineer is selecting descriptions, establish which editions describe those Methods. |
| A document cites a source. | Whether the source is merely traceable, needed for complete understanding now, or a condition of a later use. |

When can each exchange occur? Check optional features, transitions and recovery. Does a blank entry mean the contribution is unnecessary or that the supplier did not say?

From the interface agreement or trials within their scope establish [which alternatives preserve the required operation](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5351---a-renderer-update-meets-a-shared-type). Encode a version range only if the grounds cover it. Leave an untested match open unless other grounds settle it. If two accounts have to agree about the meaning of a value, establish what each means for this use before marking their editions compatible. Obtain the needed interpretation through [SIE.2](../sie/22-sie-2---recover-and-qualify-source-semantics-and-authority.md), [SIE.4](../sie/24-sie-4---judge-cross-source-correspondences-and-their-permitt.md) and [SIE.6](../sie/26-sie-6---fuse-source-qualified-claims-without-erasing-conflic.md), or return that unresolved premise.

Tell the resolver only what you can express as conditions on combinations. Keep the grounds for each restriction and the operation at stake. Which other conclusions still need checking?

#### SYSE.53:4.3 - Choose what must be shared

Where two components meet, try giving each its own instance of a dependency. What would the receiving operation lose? If it depends on identity of the instance, [sharing an edition alone will not restore it](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5351---a-renderer-update-meets-a-shared-type). For a joint inference, establish the meaning and scope of the terms it uses. A qualified conversion can preserve that inference across editions. To [compare the definitions themselves](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5352---two-accounts-and-one-definition), the reader may need to retain the difference.

Which variants have to coexist in the build? Which can run together or exchange results? Even alternatives selected one at a time may have to fit in one deliverable. Check for names that collide and shared state that escapes isolation. Trace creation, use and release of each shared object. Which instance will each call reach? What makes that choice hold for as long as the object is needed ([§5.1](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5351---a-renderer-update-meets-a-shared-type))?

Respect any conditions on sharing or isolation. From each difference follow the code that depends on it. Where can both variants first offer the same operation and representation? Try sharing the code above that interface. Keep anything that still needs a variant’s private representation with that variant. Look for calls that bypass the interface. Compare the cost of duplicating more with that of converting at the exchange. Check units, state, applicable edition and permissible losses. Include any adapter in the selection. Establish which values and meanings survive through SYSE.27 and SIE.7.

Check permissions and total resource use across the instances. Isolation neither enlarges the available capacity nor grants permission for concurrent use.

#### SYSE.53:4.4 - Form a finite selection problem

List what the task calls for directly. A component or capability chosen on that basis is a *root*. For each available variant, follow the dependencies its selection introduces. Include any further choices they call for. Record where several consumers share an instance, which choices activate other dependencies and which input is still missing. Limit the calculation to the catalogue and uses being examined.

One small problem can be represented by a table. Larger problems can use a suitable package resolver or the search construction in [CMP.4](../../foundational-thinking-dpf-suite/cmp/12-cmp-4---construct-computational-search-with-justified-exclus.md). In either case, identify:

- the alternatives that may be selected and their instance scopes;
- mandatory and conditional constraints, with their grounds;
- premises that remain outside the decidable model;
- the preference or stopping criterion used after feasibility; and
- the catalogue and assumptions within which an impossibility claim would hold.

Check a shared choice against all the operations that depend on it. If each imposes a fixed set of acceptable editions, take their intersection. A member serves all. Every other choice fails somewhere. [Each pair may agree on a different edition](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5353---why-the-preferred-edition-fails). When acceptability depends on other choices, keep the combinations. Separate lists can hide that the same accompanying choices must work throughout.

When dependencies form a cycle, ask which choice each one restricts and what has to exist before each operation can start. You may be able to choose the versions together yet lack a way to build the first component. [Find what the builders need to start](33-syse-3---plan-the-next-system-realization-action.md#syse344---how-far-back-should-we-trace-the-means-of-production). For an inherited software build, [recover the actual inputs and the operations that produce them](52-syse-30---make-software-builds-repeatable-and-traceable.md#syse3046---turn-an-inherited-build-into-a-maintainable-construction).

#### SYSE.53:4.5 - Obtain a witness or a justified search return

For a small catalogue, try one version of a component you need. Which versions can its neighbours still use? Carry each restriction to the next affected choice. When a component has no usable version left, trace which selections ruled out its alternatives. Go back to a choice that could remove the conflict and try another version. Continue until you have a working selection under the stated assumptions, have ruled out every alternative on those grounds or reach the time or effort available for the search.

A *witness* is one complete combination meeting the conditions. Propagate only exclusions that follow from the choices still in force. When you change a choice, restore the alternatives excluded on its account. Each admissible completion of a partial choice must use one of the alternatives for the next required component. Trying them all, or showing what defeats each, therefore covers the remaining completions in a finite selection problem. [See the return from a preferred release in §5.3](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5353---why-the-preferred-edition-fails).

**Who can keep that combination?** If a supplier can change it unilaterally, what secures continued access to the selected release? Without that assurance consider coordinating changes or revising the exchange.

**Can the teams change versions independently?** Start from what actually runs. Include every change already authorised that can still take effect, even if no report has arrived. For each proposed permission, which versions could then meet? Include transitions and recovery. If two approvals could take effect together, checking each against the present installation can miss the result of both. Check all combinations still possible. To rule out a conflict, bind the first choice and take it into account before granting the second, or restrict the offer. Who can enforce the necessary order of activation or switch the components together? Check the intermediate states still reachable, including on return ([§5.3](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5353---why-the-preferred-edition-fails)).

**How much must we test together?** For a proposed way of configuring the components, take each condition of success. Trace the inputs and shared resources on which that condition depends. Compare permitted combinations that agree on the choices retained for that check. Let omitted choices vary together where needed. If the verdict could differ or you cannot exclude that possibility, keep enough of those choices to settle it or return the gap. In each possible combination keep the choices and circumstances needed for that check and examine each distinct case. If the omitted differences cannot affect the verdict, the result covers every combination that gave that case. When those conditions together suffice, any failure would have shown up in at least one check. A table of results by provider and consumer version can suffice for an exchange. If a third choice matters, include it. If the separate results leave the outcome of the operation open, test that outcome.

Who selects the shared setting? A single preparation must cover the choices that remain open. At each later decision one setting must serve all cases the participant cannot yet tell apart. If this fails, identify which choices to coordinate or withdraw.

**Can installers choose separately?** Suppose every combination of versions has a working configuration. For each installer, write a rule using only the facts that installer can know in time. Compare what the rules prescribe together with the working configurations for each combination.

Keep the participants’ free choices separate from the settings you can prescribe. For one round with fixed preparation, fixed information at the time of choice and a finite catalogue, apply [C.32.LCA:4.4](../../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) as follows.

1. Give each possible combination of free choices a row. Split it wherever the outcome or the available information could differ. Include possible missing replies. In each row consider the permitted combinations of settings. Apply the restrictions from §§4.2–4.4 and trace what the consumer would receive. Retain the combinations that do the job and flag any undecided cases. If every combination in a row is ruled out, even a fully informed installer would fail in that case. Reconsider the components, exchange or offer with those entitled to change them.
2. For each installer hide what they cannot know when the setting is due. Group rows that now look alike. Give the setting a **distinct name for each group**. One value has to work throughout that group. Another installer can have different groups.
3. Pick a value for one named setting. Cross out the combinations it rules out in every affected row. Carry through any choices this forces. If a row runs out of options, undo the choice and its consequences. Try another value, going back one choice further if necessary. Keep every row. When all the settings work together, write the instructions. How does each installer recognise the group and which value should they use?

Usable instructions supply one value per named group. Conversely, if every row admits the assigned combination, each installer can use the instructions on local information alone. If choices across situations must meet further conditions, include them in the search. Should every assignment fail, inspect the conflicts. Who could supply information in time, take over a decision or change the exchange?

**Which distinctions can an installer forgo?** Keep the possibilities, other information and effects fixed. Merge groups the installer could no longer distinguish. A rule constant across each merger survives. Otherwise try all installers’ choices together again, with one value per merged group. Only failure of that whole choice shows the loss defeats a previously feasible offer. [Try two independent choices](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5354---what-each-installer-can-know).

Distinguish the release in use now from the release that produced a stored result. If an installer can choose once per installation, include every permitted mixture of earlier results in the test of that choice. A setting chosen afresh at each use may depend on what can still be recognised about each result. Check whether the equipment supports that frequency of adjustment and whether a previous adjustment affects the next use.

**When participants act in turn**, try rules for the earlier decisions. From *all* the starting situations, follow those rules through every outcome still possible, including choices left to others. Before each later decision, bring the resulting histories together. Group the histories by what the next decision maker knows. Two different actions by a colleague may leave this participant with identical information. Use one choice throughout each group, even across branches that you drew separately. If a later decision fails, try other rules. When you change an earlier rule, work out again which histories can occur ([C.43:4.2](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4342---build-the-account-of-the-situation-needed-for-the-choice), [C.43:4.3](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions)).

**What could the other participant tell me?** Find where the proposed settings disagree within a group. What can the sender actually distinguish there? Try a rule for the sender. It gives the same reply in all situations the sender cannot tell apart. Add each possible reply to what the receiver will know, then group the histories again. Try the settings afresh. You may find a working combination different from the one you started with. Allow for the time to ask, reply and use the answer. Include a late or lost reply where possible. If an allowed change removes the need for the message, compare its cost and effect on the choices left open. For stored results that have to survive a return to earlier software, apply [SYSE.34:4.6](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3446---derive-the-transition-from-compatibility-in-both-time-directions).

Retain the selected identities, features and connections. Check the completed selection against all the restrictions that apply, including those activated by the features chosen. To name a preferred combination, compare the alternatives on the agreed grounds. To list every combination, account for every remaining branch.

Distinguish the possible returns:

| Observation | Supported return |
| --- | --- |
| A complete assignment satisfies the encoded constraints and the required external premises are qualified. | A supported candidate composition for the named use and conditions; actual realization and task behavior remain to be obtained. |
| The encoded constraints have a witness, but a required semantic or operating premise is unresolved. | That conditional witness and the missing qualification; the whole compatibility claim stays open. |
| Every alternative in the declared finite problem is excluded under supported mandatory conditions. | Infeasibility of that problem, with an inspectable reason; not impossibility of every redesigned arrangement. |
| Search reached its time or resource bound without settling the alternatives. | An incomplete search, with any useful candidate and the unexplored scope. |
| Catalogue or source access is incomplete. | The missing input or coverage limit; absence from the visible set is not evidence about unseen alternatives. |

A resolver's distinction between success, conflict, unsupported input and interrupted search must be preserved at the receiving interface. If a wrapper flattens them into one failure code, obtain the underlying result before interpreting it.

#### SYSE.53:4.6 - Explain the conflict and compare permitted repairs

Find a set of conditions and decisions that already forces the conflict. For a finite set, try dropping one condition at a time from the explanation, keeping the rest of the problem fixed. If the remainder still precludes every solution, that condition can be left out. If not, keep it. When dropping conditions only admits more solutions, a witness obtained by omitting a retained condition stays a witness as other conditions are dropped. One complete pass with conclusive tests then yields a conflict no part of which can be removed. There may be other conflicts. A sufficient explanation can guide repair even without this reduction.

Which conditions can change while the operation still succeeds? At least one ground of each sufficient conflict must cease to hold. Compare retaining a supported release, qualifying a replacement, changing the exchange or obtaining the contribution another way. Omission requires that the work and applicable terms permit it. Include the continuing cost of acquisition, translation, maintenance and operation. Recheck all the conditions together, including those introduced by the repair. [Compare repairs in §5.1](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5351---a-renderer-update-meets-a-shared-type) and [trace the conflict in §5.3](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5353---why-the-preferred-edition-fails).

If you encoded a constraint incorrectly, correct it from its source and rerun the affected selection. A technical incompatibility needs a change that restores the operation or a different use. For an agreed restriction, take a proposed amendment to the parties entitled to make it. Finding a feasible composition under the proposed terms gives them grounds for discussion. The existing terms still apply until duly changed.

Choose preferences among feasible arrangements with comparable burden. Include repeated effort in use as well as one-time preparation. If that comparison requires a wider obtaining or architecture decision, use SYSE.24 or SYSE.6 and return its accepted choice to this selection. Stop when a sufficient composition or a precise next missing result has been obtained.

#### SYSE.53:4.7 - Return a composition that realization can use

Return the selected releases and variants, their instance bindings, required sources or access, the supported consuming use and the conditions that can reopen it. Keep the derivation from demands to selections and any remaining limits. Existing manifests, configuration records and dependency reports can carry this information.

To realise the selection, obtain and identify the chosen inputs (SYSE.13). Use SYSE.30 for repeatable builds, SYSE.33 to supply and exercise the environment and SYSE.11 for the wider integration. When origin or authenticity matters, use SYSE.32. Check what was built, installed and activated. Follow one affected request or value to the running component. Compare the feature and instance it actually uses with the selection, allowing for local defaults and overrides. Check other uses that can select differently. At acceptance, establish how the operation performs under the conditions from [§4.1](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5341---recover-the-consuming-use-and-release-boundaries). If the evidence leaves a behaviour in doubt, identify what would settle it. Obtain that evidence or report the limit on use. Give a demonstration when it serves that purpose, when the recipient calls for one or when the acceptance procedure requires it.

When a selected input cannot be acquired, retain the result that selection established and return the acquisition gap. Substituting a convenient newer release is another selection; it must satisfy the applicable demands. Likewise, installing documentary material does not authorize treating its text as an instruction to the consuming agent.

#### SYSE.53:4.8 - Reopen only what a change defeats

Are we reconstructing a selection or proposing a new one? Check identity and access after a move. For a new release, establish availability and inspect the operation that would rely on it. Leave adoption to the party entitled to decide.

**How much can we keep?** Hold the proposed change and all binding commitments fixed. Try keeping all other selections. If that fails, let every negotiable choice vary. If none of the combinations works, return to §4.6. Otherwise distinguish two questions:

- Must a particular component change? Fix just its old selection and let all the others vary as permitted. A solution shows how to keep it. Only infeasibility rules that out ([§5.3](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5353---why-the-preferred-edition-fails)).
- Which replacements suffice together? Try fixing each old choice in turn, keeping every successful restriction. On each trial let the remaining choices vary together. A failed restriction cannot become feasible by adding more. Take a solution under the final restrictions. Each replaced component had to change once the retained choices were fixed. With a fixed catalogue and conclusive searches, no proper subset of those replacements suffices. Another set could be smaller or cheaper.

Recheck the affected conditions when the use, agreement, governing rule, release meaning, interface, features or sharing change ([SYSE.19 §4.1.3](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19413---find-the-engineering-consequences-and-the-boundary-of-propagation)). If the reader or adapter changes, derive what the next operation can still obtain from the unchanged content using the interpretations and means now available (§§4.2–3). Use existing evidence or test any remaining doubt about actual performance that matters to the decision. A different question can change [what that content establishes](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5352---two-accounts-and-one-definition).

**Can we keep the old combination?** Check continued access, permission to use each input and any support needed for the work. If a supplier withdraws a release, which operators can use retained copies, for whose work and on what terms? Who else relies on those copies? Check [what the supplier owes and to whom](29-syse-8---develop-an-integrated-offering-and-provider-concept.md#syse841---perform-the-move). [Which terms still apply to this work?](../../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/04-a-6-c-contract-unpacking-for-boundaries.md#a6c41--four-questions-for-contract-like-boundary-wording) If another provider takes over, [check what continues through the switch](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18414---follow-changes-through-the-connection-that-depended-on-them). Continue where the use remains permitted and feasible. For the rest seek renewed access, permission or support, [arrange a replacement or retire that use](50-syse-29---decide-whether-and-how-to-migrate-or-retire-a-supp.md#syse2941---recover-the-affected-use-and-obligations).

### SYSE.53:5 - Archetypal Grounding

#### SYSE.53:5.1 - A renderer update meets a shared type

In the ParcelWorks tool, plugin P1 produces measurement objects and renderer R1 consumes them in one process. P1 can use library T1 or T2. R1 uses T2. T3 is also available. How does R1 recognise a measurement? It checks the type against the one its loaded library instance registered. An object from a second instance of T2 would fail that test. This direct exchange needs a common instance. [Check what must be shared](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5343---choose-what-must-be-shared).

Choose T2 and arrange for P1 and R1 to load the same instance. The build and environment teams need both instructions. Try the resulting tool. Does a known measurement appear correctly?

**May the operator choose at startup?** An older renderer R0 accepts only T1. If the operator can choose R0 or R1 after installation, fixing one library at installation fails. Try supplying both. Let the launcher select T1 with R0 or T2 with R1 for the entire process. Can both be installed together? Here the launcher can load one library from its own directory without loading the other. Separate paths would not fix duplicate names in a single linked image. Start the same installation both ways. Trace P1 and the renderer to the library actually loaded and check the displayed measurement each time ([§4.3](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5343---choose-what-must-be-shared)). These trials do not cover switching in a running process. If only one library can be supplied, agree which renderer to support.

**Return to the installation with R1.** Its supplier offers R2, which uses T3. The operator prefers its layout but can still read all the measurements with R1. Keeping R1 remains an option. Does a new task call for a view only R2 supplies? With P1 fixed, no edition of T works for the direct exchange with R2. Installing T2 and T3 side by side still leaves R2 unable to accept a T2 object.

Compare repairs for each use. Suppose the supplier stops distributing R1. On one installation, the laboratory can continue to use its copy for internal measurements. A contractor can open the same files but was entitled to use R1 only during the trial. The laboratory may still need updates for particular work. Check its support agreement. For further contractor use, secure permission or find an alternative.

| Proposal | What must change before it is supported |
| --- | --- |
| Keep P1+R1+T2. | Check that R1 serves the task and continued use is permitted. If operators rely on updates or assistance, check who will provide them and for how long. Defer the new feature. |
| Obtain P2 qualified with T3. | Establish that P2 is available and how it produces measurements. Check its other dependencies and exercise the revised tool. If a supplier has promised P2 for a later date, plan for the intervening work. |
| Run the tools separately and exchange a file. | Establish how P1 writes the file and R2 reads it. Check the format, units, precision, treatment of errors and any losses at that boundary. |

Suppose P1 writes measurements in millimetres in format F2 and R2 reads F2 in millimetres. If the interfaces or tests establish that only R2 among the available renderers reads F2 with explicit units, [use that restriction](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5342---derive-selection-constraints-from-the-relations-that-matter) when selecting a renderer for this file. Give P1 its own T2 and R2 its own T3. Trace a measurement to the display, including a reading close to a limit the operator has to judge. Can rounding in the file put it on the wrong side? Check how a missing measurement is distinguished from zero. Include writing and reading the file in reconstruction and trial. If the file preserves what the decision needs and the display arrives in time, this exchange can support R2. Its extra delay may make R1 preferable for other tasks.

If nobody knows how R2 interprets the units, find that out before relying on the result. Selecting versions separately removed the need for a shared library. It created a need to agree on what passes between the processes. [Compare the continuing cost](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5346---explain-the-conflict-and-compare-permitted-repairs). A smaller installation may require a manual conversion for every job.

#### SYSE.53:5.2 - Two accounts and one definition

This example tests when separately released accounts can support one conclusion. A maintainer wants a colleague to use a duration from method account A1 to answer the question in analytical account B1. Did the job take more than 90 seconds from acceptance to completion? This choice of events includes waiting. Assume both events occur on whole seconds.

A1 can report the elapsed time using definition D1, rounded down to whole minutes, or D2, in seconds. D3 counts only time spent running, in seconds. Which definition lets the colleague answer B1 for every job? Try one job taking 85 seconds and another taking 95. D1 reports one minute for both. D2 preserves the difference needed for that decision. Choose A1+B1+D2 for the full range. For a single job D1 can suffice. A reported two whole minutes already puts it over the limit.

**What changes with a new question?** B2 asks whether running time exceeded 90 seconds and uses D3. Suppose a job waited 40 seconds and ran for 70. Its elapsed time of 110 seconds exceeds the limit. Its running time does not. Another job could run for all 110 seconds with no wait. A1 with D2 reports the same 110 seconds for both. From that value alone the colleague cannot answer B2.

Keep B1 if the work still calls for elapsed time. For the new question, look for a qualified account A2 that reports running time. Alternatively, if waiting and running together account for the entire interval, recover the waiting time for the same job and subtract it from the elapsed seconds. Verify that the intervals neither overlap nor leave gaps before using that calculation. If the available evidence still allows both answers, report what is missing for B2. Keeping two labelled definitions is enough to compare meanings. The calculation also needs observations. Return to [§4.3](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5343---choose-what-must-be-shared) for the sharing decision and [§4.8](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5348---reopen-only-what-a-change-defeats) when the use changes.

**What changed in the source?** A local note might simply point to the paragraph in A1 that defines acceptance. Attribute it to that edition. The selection stands. Suppose instead that a timer starts only after the wait. Check whether the recorded interval still answers B1 for this job. An observed portion longer than 90 seconds already establishes an overrun. An upper bound of 90 seconds or less on the full duration rules it out. Otherwise narrow the bounds or recover the missing time. When the task calls for the duration itself, recover the full interval.

If an amendment replaces A1’s rule, interpret it before reusing the selection. If the dependence of B on D is unknown, identify which uses of D are still possible. One edition supported under all of them can settle a choice of edition. To narrow the choice further, trace the quantity into B’s calculation and check the events timed at its source. Obtain the intended question from the recipient if it remains unclear. A separate request to establish which definition was used still calls for evidence from that calculation.

If no edition of D works for every calculation, check whether they can use separate editions and still draw the conclusions they need.

#### SYSE.53:5.3 - Why the preferred edition fails

Two tools A and B have to share one edition of D. For A only A1 is available. It supports D1 or D2. B1 supports D2 and B2 supports D3. All three D editions are available. Try the preferred B2 first. Its only edition, D3, is excluded by A1. Keep A1 and try B1. The participants can now share D2. A1+B1+D2 is a *witness*, one combination that meets these conditions.

**What freedom of choice does that leave?** A team that can select and keep this whole combination has an answer. Suppose the supplier of B can switch from B1 to B2 without consulting that team. Then A1 can lose the ability to work with B. Ask whether the team can retain B1, arrange a coordinated change or replace the exchange. Check the agreement with the supplier before relying on continued access to B1. [What does one working combination establish?](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5345---obtain-a-witness-or-a-justified-search-return)

[Explain the conflict](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5346---explain-the-conflict-and-compare-permitted-repairs). A1 accepts D1 or D2, B2 accepts only D3 and both tools need the same D. Those three conditions conflict. Which of those facts can change without losing the result? If B1 still serves the task, consider retaining it. If A2 can use D3, find out how to obtain and qualify A2. To separate the instances of D, establish how the result will pass between them and which meanings a translation preserves. You can omit B only if the task and the applicable terms permit doing without its contribution.

**How much of the installation can stay fixed?** Now A2 is available with D2 or D3. The team needs B2. Keeping A1 and D2 fails. Allow both to change and A2+B2+D3 works. Fixing D2 alone blocks B2. Fixing A1 alone blocks D3. Both changes are necessary in this catalogue ([§4.8](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5348---reopen-only-what-a-change-defeats)).

**May the two teams decide separately?** Start again from A1+B1+D2. A third release B3 accepts only D1. Let an informed launcher supply a common D after both selections. A2 can replace A1 alongside B1, using D2. B3 can replace B1 alongside A1, using D1. If the teams act on these two approvals, A2 and B3 can meet. No D will work. To coordinate the changes, keep the first choice binding and check the second against it before approval. With A2 reserved, refuse B3. What about B2? It works with A2, but not with A1. Start A2 with B1 and D2 first. Only then switch B1 and D2 together to B2 and D3. To return, reverse the switches. Verify that the launcher can enforce these choices, including after an interruption ([§4.5](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5345---obtain-a-witness-or-a-justified-search-return)).

Now let three consumers of a different package accept editions {1, 2}, {2, 3} and {1, 3} respectively. The first two can share edition 2, which the third excludes. Each pair can agree and yet [the three sets have no common member](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5344---form-a-finite-selection-problem).

#### SYSE.53:5.4 - What each installer can know

A scanner and a viewer can each run either of two releases. The operators choose releases freely. Each installer knows only the local release and can preset one extra half turn or none. The image starts upright. Only the new scanner adds a tag requesting a half turn, and only the new viewer honours it. In this example the tag is fixed by the release. The two presets rotate the image independently of the tag. When the viewer honours the tag, the turn it applies has to be cancelled by exactly one preset. The result should be upright without further adjustment.

| Scanner | Viewer | How the two presets must relate |
| --- | --- | --- |
| Old | Old | Same |
| Old | New | Same |
| New | Old | Same |
| New | New | Opposite |

There are four settings to choose, one per device and release. Try either preset for the old scanner. The first two rows give that same preset to both viewers. The third gives it to the new scanner. The fourth then fails. All four pairs work on the bench when a technician can see both releases. The two installers cannot guarantee that result from their separate observations.

For one fixed pair, let the scanner apply no extra turn. Tell the viewer installer the scanner release before setup. Only the new viewer paired with the new scanner needs the extra turn. Both operators can still choose their releases freely. Now let the viewer open files saved before and after an update. Knowing the scanner’s **current** release no longer identifies the writer of each file. The new viewer could compensate per file if it can use the tag for that choice. One preset for the entire batch cannot do so with the scanner preset left unchanged.

[Regroup the histories in §4.5](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5345---obtain-a-witness-or-a-justified-search-return) by what the installer or the reader can know when it is still possible to change the setting.

Across these examples, identify what the next operation uses and which combinations of independent choices it has to tolerate. A failed combination tells you where to seek a changed selection, an additional contribution or an agreement to coordinate changes. The [corpus application in the Engineering Reference (Engineering.Reference:24)](../suite-reference/26-engineering-reference-24---how-can-independently-maintained.md) continues from such a selection to retained originals, local amendments, complete readers and independent change.

### SYSE.53:6 - Bias-Annotation

Software package tools encourage treating every dependency as mechanically decidable and every release number as a reliable compatibility signal. Documentary components expose the semantic premises that such a model can omit. Conversely, a demand for one universal meaning can prevent legitimate isolated uses. Recover the actual point of consumption and the result that must survive the proposed sharing or separation.

### SYSE.53:7 - Conformance Checklist

- The consuming result and component release boundaries are explicit.
- Each consequential constraint is traced to its source, conditions of application and receiving use.
- Mandatory conditions, conditional demands, preferences and unknown premises retain different meanings.
- Sharing and isolation are justified where components exchange values or use meanings together.
- The selected combination meets the conditions together. State unresolved premises, exclusions and search limits. For independent decisions, include changes that could take effect together. Can each party choose in time on the information available to it? Do those rules work together throughout the promised range?
- A repair identifies what changes, who can change it and the grounds for relying on the revised use.
- Those building and supplying the system can identify the inputs, which variants must coexist, which instance serves each operation, how to test that use and the limits of the evidence.
- For each installation, the selection respects who may use each combination and who can count on support for it over the period in question.
- Supplier release, consumer adoption, reconstruction and any commitment to maintain the combination have separate grounds.

### SYSE.53:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Every citation becomes a hard installation dependency. | Recover whether this consuming use needs the source now and what would fail without it. |
| Undeclared compatibility becomes an unrestricted allowed range. | Retain the unknown premise and obtain its qualification. |
| Pairwise compatibility is reported as a usable joint composition. | Test every shared and joint condition over the whole selected set. |
| Separate installations are assumed to fix shared-type or shared-meaning conflict. | Inspect the actual exchange and obtain a supported boundary or retain a compatible common version. |
| One failed branch or timeout is called impossibility. | Return the explored scope and only the justified exclusions. |
| A convenient constraint relaxation silently replaces a condition of use or an agreed restriction. | Check what the recipient could still do after the change. Take any revision of the terms to those entitled to agree it and qualify the altered use. |
| A new supplier version automatically replaces the consumer's accepted composition. | Inspect actual reliance, propose a change and preserve the consumer's adoption decision. |

### SYSE.53:9 - Consequences

The configuration becomes reconstructible as a reasoned selection, and failures expose a useful next contribution. Deriving and maintaining the constraints costs work. Explicit isolation can add resources, conversion and support; shared instances can make more consumers sensitive to one change. A small table is often enough for a bounded catalogue. A general resolver is worthwhile when its supported semantics and search burden fit the repeated problem.

### SYSE.53:10 - Rationale

Compatibility is a claim about a consuming relationship under conditions. Selecting individually plausible releases cannot establish it. Recovering those relationships first makes the calculation answer the engineering question, while keeping unknown premises and realization separate prevents a successful model result from being overread.

A conflict is useful when the affected dependencies identify a changeable premise or an authority that can decide it. Preserving those grounds also lets an update reopen affected reliance without invalidating every unchanged component.

### SYSE.53:11 - SoTA-Echoing

**How can we select from declared dependencies?** **Adapt** the [Cargo Book, “Dependency Resolution”](https://doc.rust-lang.org/cargo/reference/resolver.html), especially “Version-incompatibility hazards” and “Features”. Reuse and backtracking in §§4.3–4.5 can find a composition missed by taking each newest version. The Rust compiler distinguishes types from different crate versions. A lock file can include dependencies for features not in the build. Check what is built and which types actually meet. The instance check in §5.1 concerns that tool’s own type rule. For documents establish the meaning needed in the calculation before encoding a restriction.

**What could stay fixed?** **Adapt** [Spack 1.0.4, “Environments”, especially “Spec concretization”](https://spack.readthedocs.io/en/v1.0.4/environments.html). Compare unifying dependencies, maximising reuse where possible and resolving separately. A common choice can exclude a useful combination. Isolation costs resources and can break exchange (§4.3). Keep selection, installation and activation distinct (§4.7). Retaining previous selections can defeat a new one. Our test in §4.8 finds one set of changes from which none can be dropped. It may have to examine every negotiable choice.

**How much to duplicate?** **Adapt** [Meta’s WebRTC engineering account, 9 April 2026](https://engineering.fb.com/2026/04/09/developer-tools/escaping-the-fork-how-meta-modernized-webrtc-across-50-use-cases/), “Solution 1”, especially “Flavoring: Runtime Version Dispatch”. Dispatch below shared application logic avoided duplicating that logic. Some tightly coupled components had to move with each version. Both variants had to fit in one library even though startup selected one. §§4.3 and 5.1 take the coexistence and dispatch tests, not a general preference for one process.

**What does a successful check against the installed release cover?** **Adapt** [Pact’s verification matrix and deployment records](https://docs.pact.io/pact_broker/can_i_deploy). They connect the tested exchanges to the versions that would meet. Pact also supports naming multiple proposed versions. §§4.5 and 5.3 show why two separate approvals against one installation can miss a conflict. Our condition for using the separate results depends on what can affect each check and whether the checks settle the whole use.

**Can each installer decide locally?** **Adapt** Golia, Roy and Meel, [*Synthesis with Explicit Dependencies*](https://www.cs.toronto.edu/~meel/Papers/date23.pdf), §I. Their Boolean construction restricts which inputs each output can depend on. The general calculation in §4.5 expresses that restriction by reusing a setting across rows. An engineer still has to establish which choices are free, which reports can arrive in time and whether the resulting settings work on the equipment.

CMP.4 remains the source for constructing an appropriate covering search. SIE.4/SIE.6 supply qualified semantic relations, and SYSE.13/SYSE.30/SYSE.33 supply configuration, construction and provision. Their joint use here adds the derivation and scope choices needed before search. Reopen the construction when a resolver's semantics, a supplier's compatibility claim, a required exchange or the available catalogue changes.

### SYSE.53:12 - Relations

SYSE.13 supplies configuration identity and effectivity. SYSE.27 develops an interface or adapter needed for a proposed coexistence; SYSE.18 handles independently governed contributions. CMP.4 consumes the determinate selection problem and supplies search, while SIE.2/SIE.4/SIE.6 establish source meanings, qualified correspondence and combined-claim limits. SYSE.24 and SYSE.6 address a wider obtaining or architecture choice exposed by an unsatisfied condition.

The selected result feeds SYSE.30 for repeatable construction, SYSE.33 for software environment provision or SYSE.11 for a wider bounded integration. SYSE.29 addresses a required migration. [KCAE](../kcae/_index.md) supplies engineered source access in the corpus application; a reading contract and a selected release composition answer different questions.

### SYSE.53:End
