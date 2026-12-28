## CUST.9 - Let Customers Adapt What You Supply

> **Type:** Method pattern
> **Status:** Draft

### CUST.9:1 - Problem frame

Use this when customers want to make changes themselves and still rely on your service. Which changes could they make, how could you tell which ones to support and could they get a suitable change into use in time?

Start with the next job the customer wants to do without waiting for another adaptation from you. What would they have to change? What would you still owe them afterwards? Work out what changes to enable, what evidence will let the parties put them into use and which combinations you can undertake to support.

If the job is only to select an existing configuration, use [CUST.4](17-cust-4---configure-a-customer-solution-and-place-differentia.md). If all that remains is to decide how to admit a technical extension, use [SYSE.27 §4.3](../../engineering-dpf-suite/syse/48-syse-27---evolve-platform-interfaces-and-contribution-paths.md#syse2743---make-contribution-possible-at-the-supported-boundary).

### CUST.9:2 - Problem

The customer knows the local need. You know what your production or service can accommodate. You may be able to make and check an adaptation together today, yet neither of you can commit to the next one. Waiting for your approval may cost the customer the very opportunity to use it. Approving on less evidence may commit you to supporting changes you cannot deliver.

### CUST.9:3 - Forces

- A narrower range of changes can make every permitted result easier to support while ruling out the only change a customer could make in time.
- Seeing local material can help you check the result. The customer may be unable to share it.
- Help with a difficult step can make adaptation possible. Having the supplier do that step can defeat a requirement to do it locally.
- An approval can commit support capacity other customers still have the right to use.

### CUST.9:4 - Solution

*What must customers be able to change themselves? → What must still work? → What could they build and check in time? → What could we tell from what reaches us? → Which changes could we approve? → Can each customer get the approval they need? → Could we honour the approvals together? → What would we have to change before the next job?*

#### CUST.9:4.1 - Find the decision the customer needs to keep

Compare supplying a finished adaptation, offering a choice of variants and giving the customer a way to construct a variant. Where would the next job first require different work? Follow it from the first sign that something must change to use of the changed result. Who can notice the need, decide what fits, make a change, find a mistake and correct it? Which of these decisions must remain with the customer?

Find out what the parties are prepared to promise.

- The customer may submit a change for consideration. What reply is due, and when?
- Every change you approve must be suitable for its stated use. Which conditions make it so?
- For each job in an agreed range the customer must be able to obtain **at least one** suitable, approved change in time.
- The customer may choose **any** change meeting agreed conditions and count on approval.

Keep the promises that apply together. Refusing everything could keep the second promise alone. The third calls for a way to succeed on every covered job. Under the fourth, finding a convenient substitute does not settle the customer's right to their own design. Check separately whether they can make it.

#### CUST.9:4.2 - Start from the service after the change

What will the provider have to produce, maintain or restore? Work back from that service to the conditions the customer's change must preserve. Include the local result, earlier commitments and any work needed to continue after an update. Establish which conditions the customer can judge, which the provider must establish and what each can take on the other's authority.

For each condition, try to make it hold **by construction**. Which property could you keep fixed even where the parts differ? Trace how a change in one part affects the others. Which choices would you have to offer together? What operations could you give customers that preserve the condition? Start with a suitable basis. If every permitted step preserves the condition whenever it holds, so does every finite sequence of those steps. Include combinations, imports and later edits that users can actually put into service. If an unfinished design may break the condition, keep it out of service and establish the condition before release.

**When can we let a change take effect immediately?** For each proposed operation, find the starting conditions under which any possible outcome could violate a required property. At the time of the change, what can the customer or the tool tell? Allow the operation on that evidence only if it rules out every such failure still possible. Otherwise an impermissible outcome could enter service before the next check. Narrow when the operation can run, change what it does or let it produce a draft for checking. If the available operations change, work forward again from the permitted starting designs. Which states can now arise, and which jobs can customers still complete (§4.4)? See [§5](22-cust-9---let-customers-adapt-what-you-supply.md#cust95---archetypal-grounding).

A customer may want to choose one feature before settling the rest. For a finite family, take each complete design you can supply on the stated terms for the job. Include whatever the customer must contribute. After each choice keep the designs that still match. Offer the next values that occur in at least one of them. Each such choice has a completion. Removing one of these values loses every remaining design that needs it. If a later choice must remain free, keep a first choice only if it leaves a completion for **each** promised later choice or combination. Repeat this test back to the first decision. Check whether the parties can still find and deliver the design in time. If the customer also had a right to the first choice you had to discard, the offer itself needs to change.

This still leaves the customer's job. Work back from a usable variant to a starting point and operations the customer can choose and carry out. What local observations and means of trial, correction and checking must you supply? What could the customer tell before committing to each step? Allow for the time and resources spent even on rejected attempts. If the customer must develop a new operation, [find what they need to learn](../../../sections/09-part-c---kernel-extension-specifications/136-c-40-lg---establish-what-learning-would-add.md#c40lg43---find-where-learning-could-make-a-difference). Where a supplied rule can construct the answer from local information, consider supplying that rule.

**Can we produce what the customer tried?** Follow each property they relied on in the trial into [actual production](19-cust-6---establish-repeatable-deployment-and-service-deliver.md#cust643---choose-how-each-necessary-contribution-will-be-obtained). Where could a different material, process or interpretation change that property? Work back to a choice the customer can try with the means of production, or supply a conversion and establish which results it preserves. If the producer must design again, allow for that work and give the customer a way to judge the new result before relying on it. When construction and the agreed conditions already warrant use, approval can precede the work. Which decisions still depend on seeing what was made?

#### CUST.9:4.3 - What can we approve on the evidence we will have?

Suppose approval takes one decision before use. For now, fix the changes customers may submit and the evidence that can reach whoever approves them. Include the intended use, version, terms and time where these matter. For each change include all the reports the approver could receive. Count as a report everything the approver can use together, including what they know already. Allow for missing or late evidence. A claim about the design counts for what it establishes about the version that will go into service.

**Work back from a possible approval.** Which submissions could look just like this to the person who has to decide by then? Include the same design used on different jobs. If any of those submissions is unsuitable, approving on this evidence would let it through. Otherwise all of them pass the suitability test. This gives the largest set of approvals justified on that ground. Check the capacity to honour them in §4.5.

- To approve **every** suitable submission and no unsuitable one, you must be able to tell them apart. That condition also suffices for this decision: approve whenever all submissions consistent with what you know are suitable.
- To approve specified submissions, you need to approve everything the decision maker cannot distinguish from them in time. Mark every report on which an approval is owed. If an unsuitable change could produce a marked report, you cannot meet both requirements. If a different change could give either a marked or an unmarked report, you have to approve it on the marked one. That alone does not oblige you to approve it on the other.
- If customers need **one way through for each job**, find out which of their routes can earn approval. Work from the evidence that would suffice back to what each customer can make, check and present (§4.4).

**Must the same change always get the same answer?** A supplier may also promise the same decision about a particular design for a given use however the evidence arrives. For that promise, link reports that could come from the same design in that use. A decision on one must then apply to the other. Follow these links as far as they go. Treat all reports connected this way as one for the decision. Mark the whole group if it contains a required approval. If a marked group includes an unsuitable submission, the terms conflict. Otherwise approving the marked groups and refusing the others meets both requirements. For service capacity (§4.5), count the actual work due to each customer. A common verdict can commit you to several deliveries. See [§5](22-cust-9---let-customers-adapt-what-you-supply.md#cust95---archetypal-grounding) for the difference between deciding on a report and committing to a verdict on the design.

**Which check would help?** Put a submission that must pass beside each unsuitable one that could give the same evidence. What property differs? Who could establish it in time? With a fixed set of submissions, an added check resolves a pair if no possible joint report from the checks still fits both. Insist on this for every such pair. That is enough for those approvals when decisions may depend on the report: no unsuitable submission can then accompany a required one on the same evidence. If a consistent verdict is also due, rebuild the links and check for conflicts across the whole group. A private detail may matter only through a property a local test can establish. What would let the approver rely on that test without seeing the detail? If several people must agree, [what evidence must reach each of them](../suite-reference/04-management-reference-3---what-makes-these-fields-a-whole.md)?

Cost the checks together. If a check uses up a needed input, delays use, changes what can be submitted or tells a customer how to pass without meeting the condition, work out the submissions and evidence afresh. Compare changing the tool to exclude a failure, moving the decision to someone who can tell, or agreeing to support less.

#### CUST.9:4.4 - Can the customer secure a usable change?

An acceptable design for every job leaves open how to get one. Start with a way of choosing what to build. At the first decision, group the jobs and circumstances that look the same to the customer. Which first step could they take throughout each group? Try it. Carry forward the remaining time, materials, information and rights, including the opportunity to try again. Do the same at the next choice. Where customers still have a free choice, follow every alternative you promise to support.

For a finite number of possibilities and decisions, try the combinations of steps, including when to ask for help, submit, correct and stop. Any instructions must give one response wherever the person following them cannot tell the situations apart, even after different starts. Include every possible outcome of the proposed way of working. A route fails if the customer could lose the choice they were to keep or fail to get the required result and approval in time. If the provider can ask for a revision, include that decision and the customer's reply. Check each final approval against all the submissions still possible then. Changing the request can change both what customers do and what the provider learns. Use what each could know at the time, as in [CUST.4 §4.2.1](17-cust-4---configure-a-customer-solution-and-place-differentia.md#cust4421---what-can-the-customer-choose-before-they-know-the-final-variant).

For approval in one decision, take each way that could otherwise work and mark the submissions it needs approved, with all the reports that could result if the customer followed that way. Add those that customers independently have the right to get approved. Apply §4.3 to them together. If accepting them lets an unsuitable change through, try a different way to meet the jobs or change the conditions for approval. If the route and the approvals work together, even a customer who cannot tell which of several conditions holds has a way to proceed. The provider can recognise enough to decide. Ruling out one proposal leaves the others open. Only a search or argument covering all permitted ways of working can establish that none would do.

You can cover jobs you have never seen. Show how, from the local information available on **any** job within stated bounds, the customer can produce a suitable change, establish the required properties and finish in time. One way is to supply a construction in which each step settles a required part, preserves the parts already settled and reduces the number still open. Bound the starting number and the work per step, including checking and delivery. If the bounds or the way to obtain a step are missing, successful trials establish less. For a new kind of job outside the argument, agree what exploration you will support and who can extend the offer. Do not promise the result of that exploration.

#### CUST.9:4.5 - Could we honour these approvals together?

How much service does each approval commit? Include attempts that come back for help, checks even on changes you refuse, corrections, operation and support for the version in use. Bring together changes that could be in service at the same time, including changes made by different customers. A change can fit on its own yet interfere with another or depend on the same specialist.

**Which approvals could we drop?** Take a proposed way to serve all the jobs. For one decision on fixed evidence (§4.3), begin with the approvals the terms and that way require. Approve on every marked report and on all reports linked to it if a consistent verdict is due. Include cases where the report comes from a different submission. Refuse on the others for this first comparison. One decision can commit you to separate work for several customers. Where extra approvals can only add demands on fixed provision, these approvals suffice to test capacity for that proposal. If the service already falls short, adding approvals cannot rescue it. Which other way of serving those jobs would need fewer of the conflicting approvals? Try the change at the customer too. You may have withdrawn the only option someone can use ([§5](22-cust-9---let-customers-adapt-what-you-supply.md#cust95---archetypal-grounding)).

**Can we rule out a route before trying all the combinations?** Keep the single decision and the same rule about extra load. Hold fixed which submissions can occur together, what evidence can arrive and what service is available. When the search is costly, take each job and consider all the ways a customer could secure a result, including their responses to new information. Keep the choices they are entitled to make. For each route, list the reports that would have to earn approval, including any linked by a promise of the same verdict (§4.3). Mark the reports common to all the routes for that job. Combine the marks from every job with the approvals already owed.

Try adding all the approvals one route requires. Count the work due to each customer, including anyone else who could obtain approval on the same evidence. If there is no way to honour even these approvals in the combinations that can occur, drop the route. Every combination using it would have to cover at least that much. One failed schedule does not establish this. When a route drops out, look again for approvals now required on every route left for a job. If a job loses its last route, check for omitted alternatives. Even one route left for each job can still conflict with the others. Check them together, including what each participant can tell (§4.4).

What if refusal sends work back to your staff, or one more approval allows a common production run? Do not assume fewer approvals will help. Compare the actual alternatives. For finite choices, try both decisions wherever you are free to choose, using one decision for all submissions you cannot tell apart. Combine the choices with the customers' routes (§4.4) and the arrangements for assistance. Keep only plans in which every possible response meets what each party owes. Where an earlier approval can change a later one, try rules that use the earlier commitments the approver can know about in time. If the rule itself affects what customers submit, follow each proposed rule through the submissions it could induce. Exclude other submissions only where you have grounds to do so. A right to submit can allow a refusal for lack of capacity. A promise to approve every suitable change cannot.

If customers can act independently, [cover the combinations of their choices](../str/34-str-16---construct-a-feasible-portfolio-with-shared-or-branc.md#str16441---what-can-each-branch-change-on-its-own) the terms allow. When help must be called locally, [work out which calls could coincide](../../../sections/09-part-c---kernel-extension-specifications/89-c-32-mwa-pp---construct-and-compare-method-performance-and-p.md#c32mwapp473---can-several-teams-rely-on-the-same-help). If the service can be scheduled jointly, find one [feasible way to respond](../ma/17-ma-10---develop-an-activity-design-from-an-economic-requirem.md#ma10421---which-work-would-we-have-to-cut-to-take-another-order) as the orders arrive. If you lack capacity, compare reserving it, giving customers another operation they can perform, or changing the scope or timing of the promise. Check what customers can still achieve before offering the new terms.

#### CUST.9:4.6 - What should we supply for the next change?

Where the terms are open, compare the best way to serve the next job for the customer with enabling the customer to do more of it. Try a changed local requirement. Give each alternative access to the same information, tools and help where possible. Then put back the actual restrictions and costs. Where does one alternative first fail?

- If a customer can already make a suitable change but cannot show it, work on approval (§4.3). If the supplier could do the same work given a local fact, consider obtaining that fact. Who has permission and time to do so?
- If the missing contribution is a right, a tool or access to a prepared operation, [compare the cost of keeping that option open](../fin/21-fin-8---value-financial-and-real-options.md#fin845---test-whether-the-first-investment-earns-its-claimed-later-opportunity) with obtaining it when needed. If the job is to devise the operation, what must the customer [learn to do](../../../sections/09-part-c---kernel-extension-specifications/136-c-40-lg---establish-what-learning-would-add.md#c40lg46---decide-whether-to-invest-in-learning)? Include maintaining that ability between jobs.
- If a customer has devised a use you did not anticipate, recover the new job and how the customer got the result. Which part of the construction and evidence still applies? Can you qualify the rest locally, or does it change the [family](16-cust-3---develop-a-repeatable-offering-family.md#cust344---build-a-member-and-a-boundary-not-only-a-schema)? An ability to devise new uses gives you a reason to look for them. It gives you neither their number nor future sales.

Compare [the full work and resources](20-cust-7---evaluate-growth-and-customization-with-full-resourc.md#cust744---join-economic-attractiveness-with-operating-feasibility) under the orders each offer could attract. Establish which terms each party would accept. You can now offer a supported way for customers to make changes, keep some adaptations with the supplier, limit the undertaking or decline it. State who can change what, how to obtain a decision, what happens after a refusal and who will support work already in use. When a tool, a team, a requirement or a support arrangement changes, return to the first affected choice. Before replacing a shared tool, [establish how current users can continue](21-cust-8---change-the-offering-family-with-compatible-customer.md#cust843---construct-alternatives-that-preserve-a-complete-receiving-result) with their existing changes and make the next ones they were promised.

### CUST.9:5 - Archetypal Grounding

A printer lets two shops compose their own inserts for same-day dispatch. Each shop has its own copy and illustrations. Each needs its collection address on the front. Either a flat or a folded insert will do for every job in the agreement. The shops want freedom to lay out the rest of the insert themselves.

The printer must decide before the print files arrive. For a folded insert, a page count cannot distinguish a design with the address on the front from another with it inside. Asking for a preview would miss dispatch. Use [§4.2](22-cust-9---let-customers-adapt-what-you-supply.md#cust942---start-from-the-service-after-the-change). Moving the address block freely could put it inside. For each permitted fold the printer knows which space will face out. The printer therefore supplies a layout tool that puts the agreed address in a fixed space on the front and keeps all customer changes outside it. Only files produced that way can enter this print run. Before offering this service the printer verifies how each permitted fold places that space and checks the two stored addresses with the shops. The shop commits to the format and, if needed, the fold before the printer decides. The printer learns that choice, the shop and the tool version in time. The file must match that commitment. Under those conditions it can settle the address question in advance. A correct address in an unrestricted design file alone would not settle its position after folding.

The shops can preview and correct their work. For the agreed limits on text and pictures each has a layout into which all the material fits on a flat insert. Each can finish it by the cutoff. The printer can run both orders but fold only one. Both shops could submit a suitable folded design on the same day.

Under [§4.5](22-cust-9---let-customers-adapt-what-you-supply.md#cust945---could-we-honour-these-approvals-together) the printer can offer both shops a flat insert and let one reserve folding. If each shop may choose folding independently up to the printer’s decision, reserving it for just one takes away a right. To keep that right, secure the extra capacity or find another way to supply both folded orders. What if each shop can still change the fold when it sends the file? More capacity alone leaves the address question open. Can the tool place the address on the front for every fold the shop can select and bind the file to that final choice so the printer uses the right fold? If the shops accept narrower terms instead, check their jobs against the revised choice. Longer copy that fits only on a folded insert would reopen even the first offer.

**Why would a promise of consistent approval matter?** Consider the decision in [§4.3](22-cust-9---let-customers-adapt-what-you-supply.md#cust943---what-can-we-approve-on-the-evidence-we-will-have) before the printer restricts the tool. One shop has three possible layouts. The agreed standard layout must pass. An optional layout also places the address correctly. A third puts it inside and must fail. The printer receives only a short report on the layout. The standard always gives “front verified”. The optional layout gives “front verified” when the preview is available and “position unknown” otherwise. The third always gives “position unknown”.

Approving on “front verified” alone honours the required approval and excludes the fault. The optional layout can receive either verdict. If the same layout must always get the same verdict, approval of the standard forces approval of the optional layout on both reports. That would admit the fault. Now the printer must obtain better evidence in time, prevent the faulty layout or change the promise.

### CUST.9:6 - Bias-Annotation

A supplier sees the changes customers submitted. It can miss customers who could not start, abandoned a change or found a way outside the service. Include their work when judging which needs the tool meets. A designer's ease with the tool can conceal what the intended user had to obtain from someone else.

### CUST.9:7 - Conformance Checklist

- Which decisions and operations must the customer still perform? What does the provider undertake to do at submission, approval and use?
- Which conditions hold by construction, and what can each party establish about the actual change before relying on it?
- Can a customer obtain the promised result, including any necessary approval, for each covered job? Which alternative choices must the provider also honour?
- Can the parties meet the commitments together, including the consequences of a refusal, an update and the continued use of earlier changes?
- What would reopen the choice of tool, terms, authority or support? Who could act on that information in time?

### CUST.9:8 - Common Anti-Patterns and How to Avoid Them

| Temptation | What to do instead |
|---|---|
| Count editable settings as customer freedom. | Find the jobs the customer can complete and the decisions the provider still makes. |
| Test the proposed change alone. | Look for an unsuitable submission that could give the same evidence. |
| Qualify the tool once and accept later imports. | Establish which conditions the import and every later operation preserve. |
| Promise assistance from the average number of calls. | Find out which bookings could be due together and what work returns after a refusal. |

### CUST.9:9 - Consequences

Customers can use local knowledge without sending every change back for design. The provider may have to support more combinations, maintain a means of trial and keep earlier tools usable. A smaller set of operations can offer more practical freedom if customers can obtain approval and finish the work themselves.

### CUST.9:10 - Architectural Rationale

The way customers can change a product determines what the supplier must be able to judge and deliver. Conversely, what the supplier can judge and deliver determines which changes it can leave to customers. The same family and tool can therefore support different promises. Check the construction, decision and continuing service together while there is still time to change any of them.

### CUST.9:11 - SoTA-Echoing

**When does giving customers a design tool justify promising that they can adapt the product themselves?** For selection within a fixed model, a strong alternative is a configurator that leaves every valid configuration reachable and prevents choices with no valid completion. We adopt that distinction from [Subbarayan and colleagues, §1](https://www.cs.cmu.edu/~runej/data/papers/AJHAM04.pdf#page=1). Use it where the model captures the customer's job and the delivery arrangements already cover the choices. A valid completion in the model can still be beyond the customer's means or require the supplier to approve a change on evidence it cannot get.

For customer design, we adopt the connection between the user's opportunity to try and revise a design and the manufacturer's ability to produce it from [von Hippel, *Democratizing Innovation*, chapter 11, PDF p. 8](https://web.mit.edu/evhippel/www/books/DI/Chapter11.pdf#page=8). His [account of the transfer into production](https://web.mit.edu/evhippel/www/books/DI/Chapter11.pdf#page=13) also gives us a reason to change the means of trial when the producer would have to design the result over again. In §4.2 we adapt [Ozdemir, Verlinden and Cascini's seed design and linked choices, §§3.2–3.3](https://doi.org/10.1017/dsj.2022.3) to work back from the required service to the properties customer operations must preserve. The common property need not reside in a common part. In [Bouchard, Gamache and Abdul-Nour, §§4.2.2–4.3, 5.2](https://www.mdpi.com/2071-1050/18/12/5940), the sales options grouped parts differently from the functions and interfaces in a section of a bus. We adopt the question about interactions before fixing the options. The case concerns that part of one manufacturer's product.

[Schäper, Foege and Nüesch, abstract](https://www.econstor.eu/bitstream/10419/288168/1/RADM_RADM12642.pdf#page=2) report that a jury rated inexperienced users’ designs more innovative when the users worked with a digital toolkit than when they made physical models. We adopt the comparison by experience. Test the route in §4.4 with the skills and help available to the intended users. A jury's rating of a design leaves open the time needed to approve and supply it.

The additional step in §§4.3–4.5 is to derive together the changes a customer can get into use and the approvals the provider can honour on the evidence it will have. This can rule out a promise even when every design is producible. It costs work to examine the alternatives together. Use an adequate existing solution. Where the service test is expensive, try the early exclusions in §4.5 if one conflict could remove many combinations. If each route needs different approvals, looking for common requirements may save little. Reconsider the choice when a new means of construction removes the need for review, when a check misses a difference that matters, or when customers can claim service together on different terms.

### CUST.9:12 - Relations

[CUST.1](14-cust-1---manage-client-variation-and-develop-repeatable-offe.md) uses the result to decide what the supplier should do again and what customers can do locally. A request to change those terms can start here even with an established family and a working tool. Return a change in the family boundary to [CUST.3](16-cust-3---develop-a-repeatable-offering-family.md), a new delivery burden to [CUST.6](19-cust-6---establish-repeatable-deployment-and-service-deliver.md). For an engineering extension, [SYSE.27](../../engineering-dpf-suite/syse/48-syse-27---evolve-platform-interfaces-and-contribution-paths.md#syse2743---make-contribution-possible-at-the-supported-boundary) supplies the conditions for participation. Establish [what to check before dependent work begins](../../engineering-dpf-suite/syse/49-syse-28---place-qualified-controls-in-a-supported-platform-u.md#syse2843---compare-placements-by-the-question-they-answer).

### CUST.9:End
