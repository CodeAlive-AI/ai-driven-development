## Engineering.Reference:27 - Construct and reuse an exchange for a receiving decision

**Start from the result the next operation needs → agree what an exchange means → obtain or build its interpretation → perform it and use the return → revise the affected connection when its conditions change.**

Use this application when participants can send messages but their replies still require repeated reconstruction, or when a reusable adapter risks preserving the wrong meaning. The useful result is a contribution that enters the receiving operation under the conditions of that use. If an existing interface supplies that result, use it. For an occasional exchange, a checked interpretation can cost less than developing a reusable routine.

Follow the structured messages through the small function. Work out which checks pass and what quantity enters the calculation. Run it if you need its actual output, or obtain help with either task. The replenishment calculation assumes one product, site and period, with no incoming supply or other inventory-policy constraints. The 10 units are remaining demand additional to orders already covered by reservations. Compare that demand with stock free for it at the same snapshot. Here 7 units are free, so `max(0, demand - available)` proposes 3. Before placing an order, check the receiving organisation’s purchasing rules for who can commit it, in what quantities and with which approvals, if any.

### Engineering.Reference:27.1 - Work backward from the needed contribution

The planner has established that site N needs 10 more units of SKU A beyond the demand already covered by reservations. How many units are available in snapshot S1? The planner lacks that information. A stock provider holds that observation. The needed contribution is a statement of usable units for that scope, with its basis. Request that statement. If the provider has only raw on-hand and reserved counts, obtaining the available quantity additionally requires their calculation and check.

This applies the historical [FIPA construction, §§3.19 and 5.3](https://jmvidal.cse.sc.edu/library/XC00037H.pdf): select a communicative act by the intended effect, seek its relevant feasibility conditions and use a request for another act to build the conversation. The formal assumptions delimit this construction. To establish what reply arrived and how it was used, examine records of the exchange and the receiving work or observe them where evidence is missing.

Establish who can supply the observation, what language and unit both sides understand, and which information the provider may access and disclose to this planner. It may be permitted to share an available count while the individual reservations are restricted. If the terms also limit what the planner may infer, [test the proposed reply together with what the planner already knows](../sie/29-sie-9---connect-a-receiving-use-through-a-semantic-interface.md#sie941---pattern-use-unfolding). Could the provider compute and send just the result the planner needs? Repeat the test for that result. The buyer retains the separate authority to place the order. Agreement to answer leaves the planner awaiting the answer. An offer to answer leaves the access question open. If access is missing, find out who can grant it and how the grant takes effect. If another assignment occupies the provider when the planner needs the answer, ask who can reallocate the work or supply the observation in time. If the calculation fails, correct or rerun it as the cause warrants. If the request cannot be interpreted, clarify its wording. Choose the response that supplies what is missing.

### Engineering.Reference:27.2 - Agree an interpretation, then obtain its implementation

Use [SYSE.26 and SYSE.27](../syse/_index.md) to construct the interface and examine consequential compatibility; [SIE.9](../sie/_index.md) supplies its semantic interpretation. Specify the receiving quantity before choosing serialization. In this case, available means on-hand units less units reserved for existing commitments, at the named snapshot. Match the orders making up the demand to active reservations for those orders at the snapshot time. Subtract that coverage only if it is still included in the demand figure. A field called `quantity` is insufficient by itself.

The agreed description states the request identity, product/site/snapshot, unit, successful result meaning, and the distinct unavailable, refused, failed and uninterpretable returns. Agree who may learn which reason and how to refer a disputed reply for review. Here the planner may distinguish all four returns. For any agreed test exchanges, specify what the provider must return and what the recipient must do with it. Here include a successful exchange and one in which the provider must report that the requested count is unavailable. In the example, the planner proposes a reply giving available pieces. The provider explains that its source contains on-hand and reserved counts at a common snapshot and offers to subtract them. The planner accepts that construction if an absent count produces an unavailable return. Both sides settle the scope, subtraction and failure example before identifying the agreed description. Both implementations must meet those agreed tests. Matching field names alone does not settle the interpretation.

[Agora v1](https://arxiv.org/html/2410.11905v1) offers an implementation choice: identify an agreed protocol document, retrieve and check an unfamiliar document, then interpret the exchange or reuse a suitable routine. Repeated demand can justify negotiating a document and generating an implementation; failures outside that routine return to an available interpretation or a revised agreement. Each side can retain its own implementation.

The example uses the short name `free-stock/1` for the agreed description whose `quantity` is available stock in pieces. A content-addressed implementation uses the agreed document’s digest as its identifier and checks the retrieved document against it. Associate a routine with that description and the receiving input it produces. A matching digest establishes document identity, not the truth of a reported observation.

If you need a new routine, obtain it from a programmer or code generator. Before relying on the routine, check what the evidence establishes for the agreed uses and carry out any tests due, including the exchanges agreed here. Where a consequential difference remains possible, take a condition the routine must check. Try a reply that meets it and one that fails it, keeping the other conditions fixed where possible. If the agreement leaves the required response unclear, resolve that with the parties first. Compare the routine’s output with a result established independently. Involve a domain practitioner when the meaning of a stock status needs their judgement or the commission calls for their review. [AutoGen v2, Appendix B.1](https://arxiv.org/abs/2308.08155v2) develops this incremental choice: begin with built-in components and simple interaction, try instructions and configuration, and extend only what the observed failure requires. Human correction supplies development evidence; the automated candidate must subsequently produce the required return under its own intended conditions.

### Engineering.Reference:27.3 - Consume a qualified return

The request below is the comparison basis retained by the planner. A successful reply repeats that basis and carries the value. When obtaining a reply from the provider, verify the provider’s identity and the grounds for the observation through the agreed source relation; a well-formed payload cannot establish them. Proceed to the calculation only when those grounds and the selected snapshot are acceptable for the receiving decision.

```python
request = {
    "id": "R1", "sku": "A", "site": "N", "snapshot": "S1",
    "unit": "piece", "protocol": "free-stock/1",
}
reply = dict(request, status="ok", quantity=7)

def whole_units(value):
    if type(value) is not int or value < 0:
        raise ValueError("a nonnegative whole-unit count is required")
    return value

def consume_stock(reply, request, demand):
    if request["unit"] != "piece":
        raise ValueError("obtain a conversion to the contract's pieces")
    for key in ("id", "sku", "site", "snapshot", "unit", "protocol"):
        if reply.get(key) != request[key]:
            raise ValueError("reply does not match the request: " + key)
    if reply.get("status") != "ok":
        raise ValueError("no usable stock result: " + str(reply.get("status")))
    if request["protocol"] == "free-stock/1":
        available = whole_units(reply.get("quantity"))
    elif request["protocol"] == "gross-stock/2":
        on_hand = whole_units(reply.get("quantity"))
        reserved = whole_units(reply.get("reserved"))
        if reserved > on_hand:
            raise ValueError("this contract requires reserved <= on_hand")
        available = on_hand - reserved
    else:
        raise ValueError("obtain an interpretation for this protocol")
    return {"available": available,
            "proposed_order": max(0, whole_units(demand) - available)}

decision = consume_stock(reply, request, 10)
# {"available": 7, "proposed_order": 3}
```

This function checks and interprets a supplied reply, then uses its value in the replenishment calculation. Obtaining the reply and establishing whether the provider can reliably supply that stock observation are separate operations. If the reply cannot be used, distinguish a refusal or a failed calculation from a missing count or a mismatch with the request. Before referring the reply or requesting a correction, check who may act and what each observer could learn from the contact itself, its timing, the instruction and any access to the inputs. Where the planner cannot see the reason, give an authorized reviewer a way to identify and check the reply. Tell the participant who can make the correction what the planner needs and by when. Where disclosure is permitted, identify the missing or inconsistent field, observation or interpretation. If the reason is protected, could a request number suffice to trigger a rerun without revealing it? If no permitted instruction suffices, revisit who can do the work or what the planner can use. The planner can still use a separately established value or range when it settles the recommendation. The commission may also require the complete reply. Record the accepted stock contribution with the resulting proposal, so that correcting that contribution identifies the calculation that must be reconsidered. Feed the accepted stock value into the calculation even when the recommendation stays the same. Displaying or summarizing the reply leaves the calculation untouched.

### Engineering.Reference:27.4 - Follow a changed meaning through the calculation

Suppose the planner may learn the two totals even though individual reservations are private. The provider now supplies `gross-stock/2`: `quantity=12` means on-hand stock and `reserved=5` identifies the committed part. For the 10 additional units in this order, treating the 12 gross units as free would propose 0 instead of 3. If 10 were the total demand and five units had already been reserved towards it, five would remain to cover. Seven free units would suffice. The two readings give different orders even with the same verified inventory snapshot. Both payloads contain a number called `quantity`. Checking the field name misses the change of meaning.

Now suppose the planner knows the on-hand count of 12 and must be unable to infer the reserved total. Even the former reply of 7 reveals 5 by subtraction. So does an exact proposal to order 3 if the planner knows the additional demand of 10 and the calculation. Under those terms neither reply works. Find out whether the planner needs an exact order quantity or could use a less precise answer. Check what the planner could infer from each proposed reply together with what is already known. If none serves the task within the disclosure limit, revisit who can do the calculation or act on it.

Where the former result is permitted and the provider can still supply it under its description, that route can suffice. To use the new reply, first confirm that the planner may receive both totals and agree the new description. Establish its units, snapshot, reservation rule and relation to the demand being planned. Select or construct the interpretation and establish it on the revised agreement before resuming reuse. A replay of the changed case can check what an implemented adapter actually returns. The routine rejects the new reply if called with the old request. The request ID differs too, so this check stops at the ID. To exercise the protocol check, start with a matching reply in a test and change only its protocol identifier. Verify that the routine rejects the mismatch before using the quantity. After the new agreement, the same receiving calculation can be retained:

```python
request2 = dict(request, id="R2", protocol="gross-stock/2")
reply2 = dict(request2, status="ok", quantity=12, reserved=5)
decision2 = consume_stock(reply2, request2, 10)
# {"available": 7, "proposed_order": 3}
```

With twelve on hand and `reserved` missing, admissible reservations can give different proposals. Obtain the missing amount if permitted and available. To report a range instead, use the stock rule and what you know about that snapshot to bound the reserved count. Under `gross-stock/2` alone the bounds are zero and the on-hand count. Apply the calculation at both bounds. With twelve on hand and ten more required, zero reserved gives an order of zero, while twelve reserved gives an order of ten. With demand fixed, increasing reservations can only reduce free stock or leave it unchanged, so the proposed order cannot decrease. Report the bounds on the order where permitted. Check any further restrictions before treating a particular order in that range as possible. If a qualified on-hand count is zero and the stock rule permits reservations only from on-hand stock, available stock is zero. For demand ten, the proposal is ten. A separately commissioned complete reply may still be due. If the provider silently changes meaning while keeping the old identifier, the identifier check cannot discover that fact. Compare the values the competing interpretations would give for the same snapshot. With a positive reservation the gross and free counts differ. Where permitted, compare the recorded reply with the corresponding counts and trace the inputs the provider used. Ask the provider to reconcile any consequential gap the available evidence leaves open. Agreement where both give the same value leaves the distinction open. Respect the disclosure limits when choosing who can do the comparison. A discrepancy returns to the description, producer and affected calculations. Preserve the demand estimate when its grounds are unchanged.

A different request can need a later snapshot or a different unit while the protocol remains stable. Obtain the new observation, a qualified movement record covering the intervening period, or an established unit conversion according to the question. If a request is cancelled, establish whether its calculation or dependent action has already occurred before deciding what remains to stop or revise.

### Engineering.Reference:27.5 - Choose reuse and the next supplier by the whole work

Compare ways of obtaining the same usable result at the time the decision is taken. [Count only costs still affected by the choice](../syse/61-syse-39---decide-whether-and-how-to-reduce-the-total-burden.md#syse3943---compare-whole-task-alternatives). Divide the extra fixed cost by the positive saving per use when both are constant. Strict savings begin at the first attainable count above the quotient. Before commissioning a routine, suppose preparation and qualification would cost 90 units, maintenance for the intended period would cost 10, and each exchange would cost 2 to process. Interpreting each exchange separately costs 8. At 16 exchanges the routine would cost 132 against 128. At 17 it would cost 134 against 136. Seventeen is the first whole number of exchanges that repays the investment under these assumptions.

If the qualified routine is already available and the 90 has been paid, compare the costs that continuing or discontinuing it would change. Suppose the 10 for maintenance is still avoidable, no retirement charge applies and both routes serve these same requests. For eight more exchanges, continued use costs 26 and separate interpretation costs 64. Use the routine on these terms. Keep the 90 in the history of the original investment. A changed message meaning, maintenance commitment or result quality can change which comparison applies.

When the supplier must be selected from current needs and offers, use [Foundational.Reference:3.10.5.1](../../foundational-thinking-dpf-suite/suite-reference/04-foundational-reference-3---working-combinations.md#foundationalreference31051---route-contributions-by-current-needs-and-offers). Its route identifies a candidate contribution. Apply the interpretation and receiving checks above before consuming that contribution. For fixed, known dependencies a direct request can suffice.

Develop the arrangement through [Reference:19.7](21-engineering-reference-19---make-an-available-contribution-wo.md#engineeringreference197---develop-the-arrangement-across-attempts) and the general trial-to-further-use connection in [Foundational.Reference:3.10](../../foundational-thinking-dpf-suite/suite-reference/04-foundational-reference-3---working-combinations.md#foundationalreference310---develop-a-way-to-act-from-trials). A misunderstood value, an unavailable observation, an unperformed return and a missing authorization call for different changes. Saving a routine may improve the equipped arrangement while leaving a participant's individual mastery unchanged; use [FPF A.2.2:2.1 and E.23.CDI](../../../sections/03-first-principles-framework-readme/_index.md) when the question is whether the participant acquired the capability.
