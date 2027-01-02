# UI automation: permanent component, browser and e2e tests

Read when writing a permanent test that drives a user interface. For a one-off pass through a
running build, read `exploratory-qa.md` instead.

## Contents

- [Choose the smallest UI environment](#choose-the-smallest-ui-environment)
- [Act like the user](#act-like-the-user)
- [Wait for outcomes](#wait-for-outcomes)
- [End in a meaningful observation](#end-in-a-meaningful-observation)
- [Name what is substituted](#name-what-is-substituted)
- [Isolation and diagnosis](#isolation-and-diagnosis)
- [Speed: many journeys on one server](#speed-many-journeys-on-one-server)
- [Visual comparison](#visual-comparison)

## Choose the smallest UI environment

| Risk | Environment |
|---|---|
| Form logic, validation messages, handler wiring | Component test with the real UI tree and controlled network responses |
| Layout, focus, browser APIs, cookies, downloads, navigation | A real browser |
| Assembly of the whole chain | A few selected e2e routes |

UI and e2e are not synonyms. A browser test of a component with a stubbed API is a component
test. Keep the e2e set to the routes where wiring is the risk, and never push the combinations of
a domain rule through it.

When the uncertainty is how actions interact, consider
[generating short histories](property-based-testing.md#when-the-input-is-a-history) from a
known state. Choose a boundary that exposes the disputed effect and can reset between trials.

## Act like the user

- Drive the interface through input, selection, clicks and navigation, and observe the result.
  Calling a handler directly does not show that it is connected to the button.
- **Locators:** role and accessible name first, a stable test id second. A long CSS path or a node
  index needs a specific justification. Do not put runtime identifiers into test ids: keep the id
  static and expose the entity in a separate attribute.
- **Typing:** when input handling is the risk, type key by key through real user events, and
  assert both the value and that focus is retained. Setting the value directly skips the handlers.
  Direct setting is fine for paste, autofill and native pickers.
- **Ambiguity:** two visible controls with the same accessible name are a defect in the UI or in
  the test. Resolve it. Do not pick the first match.

## Wait for outcomes

- Automatic waiting before an action confirms that the action is possible. It does not confirm
  that the business operation finished. Assert the result separately after the action.
- Wait for an observable state or event, with a timeout chosen for that operation. A fixed pause
  confirms only that time passed. "Network idle" is not a business outcome.
- A negative assertion ("no request was sent", "nothing changed") is meaningful only after the
  moment at which the effect would have appeared. Wait for the next observable state first.

## End in a meaningful observation

| Scenario | Not enough | Observe instead, by risk |
|---|---|---|
| Saving a form | The modal closed | The value after a fresh read or reopening |
| Download | The button exists | The content of the file |
| Placing an order | A success toast | The identifier and status of the order, and no duplicate |
| Deleting | The row disappeared | The object is gone after a reload, and related data is intact |

## Name what is substituted

- A stubbed backend makes the result "frontend with a stubbed API". Say so in the test name or
  its description.
- A replaced payment service means the scenario covers the application chain up to that boundary
  and not the real charge.
- Network stubs fail on unhandled requests, so a missing stub is visible. Assert UI outcomes, not
  "a request was made", unless the request is the contract.
- A stub that answers with the final state at once hides polling and loading defects. Give it the
  lifecycle the UI must wait through.

## Isolation and diagnosis

- Each test creates its own data under unique names and does not depend on test order or on a
  database reset.
- Use isolated browser state per test, and prepared authentication state instead of logging in
  through the UI every time, unless login is the subject.
- Diagnose from traces, network logs and server logs. Do not guess from the picture.
- A pass after a retry is reported as flaky, not as passed. See `flaky-and-brittle.md`.
- **Reproduce a browser flake by starving it:** throttle the processor or add busy loops. One test
  that failed 9 times of 20 under load passed 20 of 20 once it waited for the product's own event.
- **Route handlers can outlive the test body.** One still at work while the page closes fails the
  test or disturbs the worker. Release them in the teardown of one shared fixture, never mid-test:
  the context's first and then each page's (`unrouteAll({ behavior: 'ignoreErrors' })`), and do not
  hide errors raised during the test.
- **Streaming server rendering** can leave a hidden second copy of the content. Assert that exactly
  one *visible* element exists. Do not take the first match.
- **Name a broken environment.** Assert first that the page is served and the user is signed in, so
  that a dead stand does not look like a product defect.

## Speed: many journeys on one server

General method: `faster-checks.md`. Numbers are single runs from one repository.

- **Make each test own what the server counts:** its account, phone and client address as well as its
  data. Then run journeys side by side on one server. On 8 cores 219 journeys took 558 s with one
  worker and 176 s with four. With a shared address, parallel journeys failed on the sign-in limit.
- **Start near half the cores, with a small cap,** and measure one step either side. Six workers
  gained little over four and slowed a neighbour. Budget memory for the server, the browser and the
  database together.
- **Build before the run, not inside the server start.** Otherwise the build spends the start
  timeout. Suites can share one finished build, each with its own port, database and output folder.
- **Ask one read-only page several questions.** This is an exception to a fresh browser state per
  test: only for checks that change nothing and do not depend on a fresh state. One load per
  question took 295 s, one load for all 177 s, with the same tests.
- **Parallel within a file** needs `fullyParallel` in Playwright. By default the file is the unit, for
  workers and for shards. When merging shard reports, take the verdict from the shard jobs too:
  `merge-reports` does not fail because a test failed.
- Keep an occasional serial run as a control, and reap browsers and containers after a killed run.

## Visual comparison

Screenshots and visual regression serve layout and visual changes. They do not replace functional
assertions. Apply them to selected stable states, and control fonts, viewport size, data,
animations and time. Updating a baseline requires looking at the diff and a reason why the new
look matches the task.

Freeze live content and transient states in the specimen. Excluding them in the scanner hides real
defects as well. Pin the browser image: another processor architecture renders slightly differently and
needs its own baseline.
