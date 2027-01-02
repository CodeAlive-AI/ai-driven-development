# Sources

Read when the authority behind a rule is needed, or to go deeper on one topic. The rules of this
skill are a synthesis: not every instruction belongs to a single author.

## Contents

- [Foundation: Khorikov](#foundation-khorikov)
- [Test design and other schools](#test-design-and-other-schools)
- [Test analysis and case design](#test-analysis-and-case-design)
- [Real boundaries and strength of checks](#real-boundaries-and-strength-of-checks)
- [Suite reduction and level moves](#suite-reduction-and-level-moves)
- [UI, reliability and exploratory QA](#ui-reliability-and-exploratory-qa)
- [AI-assisted development](#ai-assisted-development)

## Foundation: Khorikov

- Vladimir Khorikov, [Unit Testing: Principles, Practices, and Patterns](https://www.manning.com/books/unit-testing), Manning, 2020. Goal of testing, cost of test code, limits of coverage, the four criteria of a good test.
- [How to Assert Database State](https://enterprisecraftsmanship.com/posts/how-to-assert-database-state/). Which state to observe.
- [When to Mock](https://enterprisecraftsmanship.com/posts/when-to-mock/). Doubles, outgoing effects, managed dependencies.
- [Should you always mock unmanaged dependencies?](https://khorikov.org/posts/2021-12-06-unmanaged-dependencies-docker/). Real unmanaged dependencies are allowed when justified.
- [Unit Testing Dependencies: The Complete Guide](https://enterprisecraftsmanship.com/posts/unit-testing-dependencies/). Axes for classifying dependencies.
- [Pragmatic integration testing](https://enterprisecraftsmanship.com/posts/pragmatic-integration-testing/). Checking orchestration with real dependencies.
- [Structural Inspection](https://enterprisecraftsmanship.com/posts/structural-inspection/). Risks of pinning internal structure.

## Test design and other schools

- Martin Fowler, [Mocks Aren't Stubs](https://martinfowler.com/articles/mocksArentStubs.html). Kinds of doubles; classical and mockist styles.
- Martin Fowler, [Test Pyramid](https://martinfowler.com/bliki/TestPyramid.html). Economics of levels, with the stated exception for cheap and reliable broad tests.
- Ham Vocke, [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html). Boundaries, contracts, avoiding duplication across levels.
- Kent Beck, [Canon TDD](https://newsletter.kentbeck.com/p/canon-tdd). The small test and implementation loop; copying the actual result into expected destroys the check.
- Kent Beck, [Test Desiderata](https://medium.com/@kentbeck_7670/test-desiderata-94150638a4b3). Competing properties of tests and deliberate trade-offs.
- Software Engineering at Google, [Testing Overview](https://abseil.io/resources/swe-book/html/ch11.html) and [Unit Testing](https://abseil.io/resources/swe-book/html/ch12.html). Size and scope of a test; behaviour and clarity over removing repetition.
- Kent C. Dodds, [Testing Implementation Details](https://kentcdodds.com/blog/testing-implementation-details) and [Write tests. Not too many. Mostly integration](https://kentcdodds.com/blog/write-tests). Testing through the consumer's interface; coverage targets are not a norm.
- Sandi Metz, [Magic Tricks of Testing](https://speakerdeck.com/skmetz/magic-tricks-of-testing-railsconf). Messages of an object; mind the scale of the boundary.
- Michael Feathers, [Characterization Testing](https://michaelfeathers.silvrback.com/characterization-testing). Pinning existing behaviour in legacy code.
- Steve Freeman and Nat Pryce, [Growing Object-Oriented Software, Guided by Tests](https://growing-object-oriented-software.com/). The mock-object design tradition.
- Gerard Meszaros, [xUnit Test Patterns](https://www.informit.com/store/xunit-test-patterns-refactoring-test-code-9780131495050). Catalogue of test smells, fixtures, assertions and doubles, for diagnosing a found problem.

## Test analysis and case design

- ISTQB, [Certified Tester Foundation Level Syllabus v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf). Test analysis versus test design; definitions of the techniques and their coverage.
- James Bach, [Heuristic Test Strategy Model](https://www.satisfice.com/download/heuristic-test-strategy-model). Looking at a product through context, elements, quality criteria and techniques.
- Gojko Adzic, Specification by Example, Manning, 2011. From general wording to concrete examples of behaviour.
- Mark Utting and Bruno Legeard, Practical Model-Based Testing, Morgan Kaufmann, 2007. Building models and deriving test sets from them.
- William McKeeman, "Differential Testing for Software", Digital Technical Journal 10(1), 1998. Two implementations on the same inputs; a difference points at a defect.
- NIST, [SP 800-142 Practical Combinatorial Testing](https://csrc.nist.gov/pubs/sp/800/142/final). Factors, interactions, constraints; limits of pairwise.
- NIST, [Ordered t-way Combinations for Testing State-based Systems](https://www.nist.gov/publications/ordered-t-way-combinations-testing-state-based-systems). Why the order of inputs needs its own design.

## Real boundaries and strength of checks

- Microsoft, [Choosing a testing strategy (EF Core)](https://learn.microsoft.com/en-us/ef/core/testing/choosing-a-testing-strategy). Limits of fake databases and differences between engines.
- Pact, [Contract Tests vs Functional Tests](https://docs.pact.io/consumer/contract_tests_not_functional_tests). Message compatibility does not confirm side effects.
- Hypothesis, [Introduction](https://hypothesis.readthedocs.io/en/latest/tutorial/introduction.html). Properties, generators, shrunk counterexamples.
- Hypothesis, [Stateful testing](https://hypothesis.readthedocs.io/en/latest/stateful.html) and [Replaying failures](https://hypothesis.readthedocs.io/en/latest/tutorial/replaying-failures.html). Preconditions, invariants and lasting examples.
- fast-check, [Model-based testing](https://fast-check.dev/docs/guides/model-based-testing/), [Race conditions](https://fast-check.dev/docs/guides/race-conditions/) and [Runners](https://fast-check.dev/docs/reference/runners/). Command replay, scheduling and generator statistics.
- Go, [Fuzzing](https://go.dev/doc/security/fuzz/). Exploring new inputs and replaying a seed corpus.
- Koen Claessen and John Hughes, [QuickCheck](https://www.cs.tufts.edu/comp/150FP/archive/john-hughes/quick.pdf), ICFP 2000. Properties and the limits of input distribution.
- Petrović, Fraser, Ivanković and Just, [Practical Mutation Testing at Scale](https://research.google/pubs/practical-mutation-testing-at-scale-a-view-from-google/), 2021. Mutating changed code and filtering unhelpful mutants.
- OWASP, [Testing for Bypassing Authorization Schema](https://wstg.owasp.org/v4.2/4-Web_Application_Security_Testing/05-Authorization_Testing/02-Testing_for_Bypassing_Authorization_Schema/). Horizontal and vertical access checks.

## Suite reduction and level moves

Behind Thanos mode. The numbers come from the studied projects and set no universal rate.

- Koochakzadeh and Garousi, [A Tester-Assisted Methodology for Test Redundancy Detection](https://doi.org/10.1155/2010/932686), Advances in Software Engineering, 2010. Coverage called 54 of 82 tests redundant; inspection confirmed 11.
- Rothermel, Harrold, Ostrin and Hong, [An Empirical Study of the Effects of Minimization on the Fault Detection Capabilities of Test Suites](https://doi.org/10.1109/ICSM.1998.738487), ICSM 1998. Minimizing a suite by coverage can cost much of its fault detection.
- Shi, Gyori, Gligoric, Zaytsev and Marinov, [Balancing Trade-Offs in Test-Suite Reduction](https://mir.cs.illinois.edu/gyori/pubs/fse14reduction.pdf), FSE 2014. Reduction that keeps statement coverage removed 62.9% of tests on average and lost up to 20.5% of killed mutants.
- Shi, Gyori, Mahmood, Zhao and Marinov, [Evaluating Test-Suite Reduction in Real Software Evolution](https://mir.cs.illinois.edu/gyori/pubs/issta18.pdf), ISSTA 2018. On 1,478 failed builds of 32 projects, suites reduced by coverage missed 21.3% to 26.1% of the failures, and suites reduced by killed mutants 10.5% to 13.1%.
- Bhatta, Kendemah and Jha, [Understanding Test Deletion in Java Applications](https://hifromajay.github.io/papers/msr25.pdf), MSR 2025. Of 24,431 tests that developers deleted, 91.4% were obsolete, 7% redundant and 1.6% failing; deleting a fifth of the redundant ones reduced coverage or mutation score.
- Schuler and Zeller, [Checked coverage: an indicator for oracle quality](https://www.st.cs.uni-saarland.de/publications/files/schuler-stvr-2013.pdf), STVR 2013. Suites with every check removed still detected 54% of the mutants the full suites detected: a test with no assertion is not a test that cannot fail.
- Niedermayr, Juergens and Wagner, [Will My Tests Tell Me If I Break This Code?](https://arxiv.org/abs/1611.07163), 2016, and Vera-Pérez, Danglot, Monperrus and Baudry, [A Comprehensive Study of Pseudo-tested Methods](https://arxiv.org/abs/1807.05030), 2019. Covered methods whose whole body can be removed with no test failing.
- Memon and co-authors, [Taming Google-Scale Continuous Testing](https://research.google/pubs/taming-google-scale-continuous-testing/), ICSE-SEIP 2017. 91.3% of test targets never failed in the studied history: a quiet history is the normal case and proves nothing about value.
- Petrović, Ivanković, Fraser and Just, [Does mutation testing improve testing practices?](https://arxiv.org/abs/2103.07189), ICSE 2021. Seeded faults are coupled with real high-priority bugs.
- Mike Wacker, [Just Say No to More End-to-End Tests](https://testing.googleblog.com/2015/04/just-say-no-to-more-end-to-end-tests.html), Google Testing Blog, 2015, and Software Engineering at Google, [Larger Testing](https://abseil.io/resources/swe-book/html/ch14.html). What a large test costs and what only a large test can show.
- Vladimir Khorikov, [Integration Testing vs Failing Fast](https://khorikov.org/posts/2021-09-20-integration-testing-failing-fast/), 2021, and [Production code vs test code: which one to refactor?](https://khorikov.org/posts/2022-01-17-production-test-code-refactor/), 2022. Edge cases go to unit tests and one integration test takes the longest happy path through every out-of-process dependency; once logic is separated from orchestration, tests move down and an end-to-end test that adds no coverage goes.
- Gerard Meszaros, [Principles of Test Automation](http://xunitpatterns.com/Principles%20of%20Test%20Automation.html): Minimize Test Overlap. Each test condition is covered by one test; several tests of one functionality fail together and need the same upkeep.
- Spotify Engineering, [Testing of Microservices](https://engineering.atspotify.com/2018/01/testing-of-microservices), 2018, and Martin Fowler, [On the Diverse and Fantastical Shapes of Testing](https://martinfowler.com/articles/2021-test-shapes.html), 2021. Where a service is mostly wiring, tests through its own boundary are the right ones and lower tests are kept for isolated complex logic; the shapes differ largely in what each author calls a unit.
- Martin Fowler, [IntegrationTest](https://martinfowler.com/bliki/IntegrationTest.html), [SubcutaneousTest](https://martinfowler.com/bliki/SubcutaneousTest.html) and [ContractTest](https://martinfowler.com/bliki/ContractTest.html); Toby Clemson, [Testing Strategies in a Microservice Architecture](https://martinfowler.com/articles/microservice-testing/fallback.html). Narrow integration tests, tests below the UI and contract tests as the cheaper homes for what broad tests carry.
- GitLab, [Testing levels](https://docs.gitlab.com/development/testing_guide/testing_levels/). One project's written rules for which level a test belongs to.
- Nubank, [Why We Killed Our End-to-End Test Suite](https://building.nu.com/why-we-killed-our-end-to-end-test-suite/). One company's move from end-to-end tests to contract and narrow tests.
- pingdotgg/t3code, pull requests [#49319](https://github.com/pingdotgg/t3code/pull/49319) and [#22557](https://github.com/pingdotgg/t3code/pull/22557), 2026. A public purge by batches of models against one rubric: 38,122 tests cut to 17,231, two review passes that restored 87, no measurement per cut, and a suite that had more than doubled since the purge six weeks before. The case study behind the gate, the over-cut review and the fix at the cause.
- Tool behaviour the measurements depend on: coverage.py, [no-sysmon-context](https://coverage.readthedocs.io/en/7.18.0/messages.html#warning-no-sysmon-context); StrykerJS, [configuration](https://stryker-mutator.io/docs/stryker-js/configuration/) (`coverageAnalysis`, `disableBail`); PIT, [Maven quick start](https://pitest.org/quickstart/maven/) (`fullMutationMatrix`).

## UI, reliability and exploratory QA

- Playwright: [Best Practices](https://playwright.dev/docs/best-practices), [Auto-waiting](https://playwright.dev/docs/actionability), [Assertions](https://playwright.dev/docs/test-assertions), [Retries](https://playwright.dev/docs/test-retries), [Emulation](https://playwright.dev/docs/emulation).
- John Micco, [Flaky Tests at Google and How We Mitigate Them](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html). Limits of retries and quarantine.
- Martin Fowler, [Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html). Causes of instability and how to remove them.
- Elisabeth Hendrickson, [Explore It!, charters excerpt](https://media.pragprog.com/titles/ehxta/charters.pdf). Directing exploration without scripting it.
- James Bach, [Exploratory Testing](https://www.satisfice.com/exploratory-testing). Exploration as learning.
- Michael Bolton, [Oracles Are About Problems, Not Correctness](https://developsense.com/blog/2015/03/oracles-are-about-problems-not-correctness). Limits of test oracles.
- Android: [Test your app's activities](https://developer.android.com/guide/components/activities/testing), [Testing strategies](https://developer.android.com/training/testing/fundamentals/strategies), [Run apps on a hardware device](https://developer.android.com/studio/run/device).
- Apple: [Running your app on simulated or physical devices](https://developer.apple.com/documentation/xcode/running-your-app-on-simulated-or-physical-devices), [Testing a release build](https://developer.apple.com/documentation/xcode/testing-a-release-build), [Performing accessibility audits for your app](https://developer.apple.com/documentation/accessibility/performing-accessibility-audits-for-your-app).
- W3C, [WCAG-EM 2.0](https://www.w3.org/TR/2026/NOTE-wcag-em-2-20260723/). Representative samples, complete processes, revising the sample by findings; the method itself concerns accessibility.

## Speed, parallel runs and cost

- Check, [Taking Pipelines from Four Hours to Eight Minutes](https://www.checkhq.com/resources/blog/taking-pipelines-from-four-hours-to-eight-minutes). One large warm machine instead of 25 shards; a company's own account.
- Buildkite, [Beyond basic test splitting](https://buildkite.com/resources/blog/beyond-basic-test-splitting-buildkite-s-approach-to-test-suite-parallelization). Overhead per worker as the floor, splitting slow files; a vendor's view.
- Vitest, [Improving performance](https://vitest.dev/guide/improving-performance) and [a report of a 32-core machine that gained nothing past about 8 workers](https://github.com/vitest-dev/vitest/issues/4269). Shards split files by number.
- T3 Code, [CI workflow](https://github.com/pingdotgg/t3code/blob/main/.github/workflows/ci.yml). Shards weighted by recorded time, a result cache per test file with sampled re-runs, bypassed for releases.
- pytest-xdist, [Distribution modes](https://pytest-xdist.readthedocs.io/en/stable/distribution.html). `load`, `loadfile`, `worksteal`.
- GitHub, [Runner pricing](https://docs.github.com/en/billing/reference/actions-runner-pricing). In January 2027, 96 Linux cores cost 42 times as much as 2. AWS, [EC2 on demand](https://aws.amazon.com/ec2/pricing/on-demand/). Billing by the second with a 60 s minimum.

## AI-assisted development

These are case studies, small experiments and preprints, collected in a research pass in
November 2026. They motivate a rule. They do not set a universal number.

- Xiong, Guo and Chen, [The Program Testing Ability of Large Language Models for Code](https://aclanthology.org/2024.emnlp-industry.3/), EMNLP Industry 2024. Quality of generated tests depends on the code shown.
- Konstantinou, Tambon and Papadakis, [On the risk of coding before testing](https://arxiv.org/html/2607.05139v1), preprint. Tests generated after a buggy implementation detect fewer defects than tests generated from the task.
- Zhao, Zhou and Cohen, [Evaluating and Mitigating the Misguidance Effect of Buggy Code in LLM-Generated Unit Tests](https://arxiv.org/abs/2607.22883). Wrong code steers the model to wrong assertions.
- Zhao, Zhou and Cohen, [Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate With Their Effectiveness?](https://arxiv.org/pdf/2607.22880). The usefulness of both metrics depends on the task.
- Charoosaei, Richter and Papadakis, [On the Risks of using LLM-Generated Tests for Regression Testing](https://arxiv.org/html/2610.11835v1), preprint. Generated tests can pin a defect as required behaviour.
- Milanese and co-authors, [Testing with Coding Agents](https://arxiv.org/abs/2610.35297), preprint. Agent-supported changes add tests more often and maintain them less often.
- Hong, Chi, Li and co-authors, [SWE Refactor Bench](https://arxiv.org/abs/2608.23564), preprint, 2026. Fixed tests cannot show that a migration happened; of 88 runs that passed the migration audit and every fixed test, 60 were broken within an hour by an agent required to hand in a test that passes on the original and fails on the migration.
- Liu, Liu, Zhou and co-authors, [MigrationBench](https://arxiv.org/abs/2505.09569), KDD 2026. A migration counts only when the build verifies, the class files are at the target version, the test methods are preserved and no fewer tests run: 71.67% under that bar against 97.67% for compilation alone.
- Ke, Ibrahimzada, Pan and co-authors, [MockingBird](https://arxiv.org/abs/2511.21878), preprint. Comparing only inputs and outputs accepted 109 translated fragments that a comparison including state changes and exceptions rejected.
- Hassnain, [Re-Testing LLM-Based C-to-Rust Translations Against Their Original C](https://arxiv.org/abs/2611.23839), preprint. Checks accepted 86 defective translations; for 81 the check never ran an input that exposes the defect, and verifier runs recorded as successes never reached their assertion.
- Anthropic, "How the Claude Code team thinks about verification", 2026. The old system as the oracle, diff-triggered reliability checklists, checks a change cannot modify.
- Birgitta Böckeler, [TDD inside the agent loop](https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html). Test-first does not exclude self-confirming assertions.
- Matteo Vaccari, [Tests as data](https://martinfowler.com/articles/tests-as-data.html). A readable acceptance contract separated from the implementation and the runner.
- Naresh Jain, [Are Harnesses Worth the Cost?](https://martinfowler.com/articles/are-harnesses-worth-the-cost.html). The value of extra verification loops depends on the model and the task.
- OpenAI, [Separating signal from noise in coding evaluations](https://openai.com/index/separating-signal-from-noise-coding-evaluations/). Independent tests can also be incomplete, too strict or contradict the task.
- Jeff An, [Your coding agent shouldn't grade its own homework](https://stackoverflow.blog/2026/11/13/your-coding-agent-shouldn-t-grade-its-own-homework). Useless generated tests and independent checking of the running product; one vendor's experience.
- Swaminathan Sivasubramanian, [AWS Emulator and the engineer's job when agents write the code](https://www.allthingsdistributed.com/2026/11/aws-emulator-and-the-engineers-job-when-agents-write-the-code.html). Emulator behaviour verified against scenarios confirmed on the real service.
- Osmani, Lunt and Wang, [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/). Evaluating the reviewer and limiting repeated review rounds.
- Sachin Malhotra, [Agentic coding is straining CI](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic). Freshness of test selection data is part of the reliability of a check.
- Delba de Oliveira, [Building verification loops in Claude Code with skills](https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills). Checks are triggered by applicability conditions.
- Timo Reimann, [How Cloudflare enforces engineering standards using AI](https://blog.cloudflare.com/engineering-standards-enforcement/). Mechanically checkable rules move into fast linters.
- Lagar-Cavilla, Voutsina and Ranganathan, [Using agentic AI to secure infrastructure code](https://cloud.google.com/blog/topics/systems/using-ai-agents-to-secure-google-infrastructure). Finding a problem is separated from structurally confirming it.
- Prithvi Rajasekaran, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps). An evaluator working with UI, API and data state needs calibration.
- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents). Final state, repeated trials and limits of graders, for products with real LLM features.
