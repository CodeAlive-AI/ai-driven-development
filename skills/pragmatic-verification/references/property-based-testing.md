# Property-based testing

Use this when a rule is easier to state than the cases that might break it, or when reviewing
what a generated test really proves. A property describes expected behaviour over a domain.
A generator supplies cases to try to falsify it. A passing run can hide either a weak claim
or a search that never reached the defect.

## Find a claim worth trying to break

Start with a plausible wrong result. What could you vary while still knowing enough to call
that result wrong? The product often suggests a more useful relation than any stock example.

- **What survives a transformation?** Repartitioning a batch should preserve the final ledger
  if entries are independent and rounding happens per entry. A fee per batch changes the answer.
  Comparing related runs this way is a metamorphic test. It can start with just two examples.
- **What should change together?** Translating a drawing moves its bounding box by the same
  offset and preserves its dimensions, within the agreed precision. Checking dimensions alone
  would let an implementation ignore the move.
- **What can you compute independently?** For small inputs, compare an optimised planner with
  exhaustive enumeration. Where several plans tie, compare feasibility and cost.
- **What must cross a boundary intact?** A round trip can catch lost fields. A reader and
  writer that agree on the wrong units still pass. A known external record tests compatibility.

Imagine a wrong implementation that still passes. Would returning an empty result, rejecting every
request, or acknowledging a write without doing it also pass? Look for an observation that
separates that behaviour from the promise. If the uncertainty is which side owns a threshold,
the adjacent values in a table may settle it completely.

## Make the risky cases reachable

Build inputs around the mechanism. Suppose a room allows adjacent bookings but forbids
overlaps. Generate two otherwise valid requests for that room on an empty calendar. Start
the second one a minute before the first ends, exactly at the end or a minute later. Only
the first choice should conflict. Two independently generated bookings might never touch.
A schema can supply structure while leaving relationships like shared identity to you.

Keep success and rejection distinguishable. For inputs promised to work, require success
and the correct effect. For a deliberate violation, check the promised refusal and any
forbidden effects. Catching every exception as an acceptable rejection can hide total failure.

When in doubt, inspect a run **after** filtering, guards and setup. Which classes
reached the assertion? Which transitions actually happened? Thousands of actions on single
items give no evidence about a group operation. Trace a few histories or count the relevant
events. A missing event in a sample is a lead. A guard that excludes it explains a gap.
Construct a rare case directly when it matters on every run.

Try the property on a known revealing case against a plausible defect. For example, make
adjacent slots conflict and supply two that touch. If the check passes, inspect the observation,
oracle and runner. If it fails but ordinary generation misses the defect, look at which
cases the generator favours or excludes before increasing the run budget.

## When the input is a history

Generate actions when earlier choices change what can happen next. A small model can remember
only the facts needed to predict observable outcomes. For a reservation service, a set of
confirmed intervals may suffice even if production uses an interval tree. Pick existing IDs
for cancellations. Keep a way to try a cancelled ID again if repeated cancellation matters.
Guards can accidentally exclude the refusal you wanted to test.

Consider a booking whose confirmation was lost. Force a successful commit, drop the reply,
then retry with the same request ID. Check for one durable booking in the intended slot.
If the API promises the original booking ID on retry, check that too. A failure *before*
commit exercises a different path. You can start each trial with this sequence and vary
later actions to explore recovery.

- **Safety** can be checked after each relevant transition. For a forbidden transient effect,
  observe it where it occurs. A clean final state can hide an earlier double charge.
- **Progress** needs a witnessed trigger and the conditions for completion. Once delivery
  resumes, does the pending request settle as promised? A harness timeout bounds the experiment.
  It establishes a missed product deadline only when the contract supplies that deadline.
- **Races** depend on which events you control. Delaying a reply leaves a write free to commit.
  Put a barrier at the disputed operation or use a scheduler over the relevant events. A known
  bad order often deserves a direct test. For questions about all orders within bounds, see
  [case design](case-design.md#when-examples-are-not-enough).

For UI exploration, use disposable data and contain external effects. If random navigation
keeps leaving a form, start there, weight actions towards completion or narrow the available
actions for some runs. Check an outcome the user relies on, such as reopening the booking
after a retry. If a browser adds no relevant behaviour, run the same idea below the UI.

## Turn a discovery into evidence

Give each trial, including shrink attempts, a fresh starting state. Capture the failing input
or action trace, event order and replay details such as runner version, seed and shrink path.
A seed alone cannot recreate external state or timing. Keep sensitive data out of saved examples.

Shrink towards the smallest case that still has the required preconditions and fails for
the **same reason**. Replay it in isolation. If it disappears, look for leaked state or
uncontrolled events. Decide whether the product, the property, the generator or the environment
is wrong. An unclear contract needs clarification before a result becomes an expectation.

After a fix, rerun the revealing case and explore its neighbourhood. Keep a concrete regression,
an explicit example inside the property or a corpus entry when the failure merits reliable
protection. Keep broader generation where it still finds distinct risks. A fast check on every
change can coexist with longer searches using fresh seeds. Choose the budget for the feedback
time available. Report what the run exercised and what remains uncertain.
