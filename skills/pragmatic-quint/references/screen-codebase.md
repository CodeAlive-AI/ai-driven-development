# Screen a codebase for model candidates

For the question "where would formal models pay in this project". The answer is often
"nowhere", and at most one or two places. Work limits: eight candidate behaviours, three
finalists, one pilot.

## 1. List behaviours, not files

Group the code into behaviours that have a state owner, more than one actor, durable writes and
an external effect. Look at stable critical code as well as at what changes often. File size,
churn and a business-sounding name do not make a candidate.

| Usually worth a look | Property to ask about | Cheaper check to try first |
|---|---|---|
| Webhook intake and fulfilment | A repeated event does not repeat the business effect; refund and cancel order | Unique constraint, provider idempotency, real-database integration test |
| Job, lease or agent-run lifecycle | Only the current lease or generation may commit; cancel forbids late effects | Fencing token, conditional update, controlled-order worker test |
| Outbox, queue consumer, scheduler | At most one effect per message; nothing is lost on crash | Idempotency key, transactional outbox, redelivery test |
| Credits, quotas, reservations | Reserved plus consumed never exceeds the budget; a retry does not consume twice | Atomic conditional update, generated-input test |
| Sync, offline edits, optimistic updates | An older response does not replace a newer accepted version | Version check, stateful generated test |
| Revocation with long-running work | Work started before revocation ends as the rule says | Server-side authorization test; settle the rule first |
| Multi-step migration or rollout with live traffic | Old and new readers and writers agree at every step | Expand-and-contract plan, test of each step |

| Usually not | Why |
|---|---|
| Rendering, forms, plain CRUD | No interacting state machines; types, validation and component tests cover it |
| Pure calculations and parsers | The unknown is inputs; generated-input tests fit |
| A single-process, single-writer flow | Nothing can run in between |
| Code whose intended behaviour nobody can state | Settle the rule first; a model cannot supply it |
| "Does the rewrite behave like the old version?" | Comparing the two implementations on the same inputs answers it. A model answers only whether the switch-over (dual write, backfill, old and new workers together) can break a rule |

## 2. Map risk to the protection that exists

For each shortlisted behaviour:

| Property and what breaks if it fails | The transition or ordering that threatens it | Existing check, and what it really asserts | Variations really exercised | What stays open |
|---|---|---|---|---|

Read the assertions. A test name, an expectation on a mock or a coverage figure does not show
that the durable effect, the forbidden operation or the failure order was checked. Separate
tests that exist from tests that ran.

## 3. Use history as a pointer only

Plain `git log` on the paths in question is enough; use the project's own history tooling when
it has some.

| Signal | Read next | It does not show |
|---|---|---|
| Repeated edits to retry or locking code | Those diffs, for the assumption that kept changing | That each edit fixed a defect |
| "fix", "hotfix", "revert" in messages | The patches and any linked incident | Severity, or a confirmed incident |
| A route, a worker and a schema changing together | The coupling between them | A runtime dependency |
| Flaky concurrency tests | The timing assumption in the test | A race in the product |
| High churn | Where to read | A need for a model |

Missing telemetry is unknown, not evidence that nothing fails. A consequential new protocol
can justify a model with no incident behind it; say that this is the reason.

## 4. Choose and return

For each finalist run the screen from SKILL.md: the reading table, the threshold sentence and
the stop conditions. Pilot at most one, the one whose open question is sharpest, following
recover-model.md.

Return one table, and keep the rejected candidates in it with the cheaper check that answers
them. A screen without a pilot returns hypotheses and a next experiment, not a measured
benefit.

| Behaviour | Open question, as a threshold sentence | Cheaper check and what it leaves open | Verdict: model, cheaper check, or nothing | Evidence so far |
|---|---|---|---|---|
