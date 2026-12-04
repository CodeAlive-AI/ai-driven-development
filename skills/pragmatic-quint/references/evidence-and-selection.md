# Evidence and boundary selection

Use this procedure for project discovery or an unresolved selection question. For a delegated boundary, reuse the caller's claims, sources, evidence, budget, and current revision; inspect only what can change the scoped decision. For ordinary changes to an existing model, follow registered checks before considering a new adoption study; honor an explicit audit/reassessment request.

For an audit of actual additional value, apply [Value audit](value-audit.md): connect selection to one useful recovery/experiment, attribute findings to their source, and compare discovery separately from regression retention. Reuse this inventory rather than starting a second audit.

## Contents

1. Bound the investigation
2. Build behavioral candidates
3. Use history selectively
4. Add incidents or telemetry only when useful
5. Select the smallest useful setup
6. Return a decision with evidence

## 1. Bound the investigation

Identify the repository/revision, working-tree changes, requested behavior, available evidence, and remaining question. Keep committed-snapshot evidence separate from uncommitted code. If no source is available, return a proposal with explicit unknowns rather than an assessment of an imagined project.

Default to at most eight candidate behaviors, three finalists, and one proposed pilot. Reduce these limits when the answer is already clear; expand only for a reason within the task budget. A local or cosmetic change can reach `skip` after a short inspection. Missing Git or production access does not prevent a useful assessment.

Read manifests, relevant entry points, state owners, schemas/migrations, asynchronous calls, external effects, and existing tests. Do not execute application configuration merely to inspect it. Map actual process and transaction boundaries: a browser, worker, database transaction, and provider do not share one atomic state.

## 2. Build behavioral candidates

Group paths by an observable behavior, such as reservation expiry or job cancellation. Inspect the state owner and effect boundary before claiming a cross-file protocol. Do not treat import count, file length, the word “billing,” or churn as sufficient selection criteria.

For each plausible candidate, record only what is needed to decide:

```text
boundary: <behavior and relevant code/test paths>
claim_ids: <reuse existing IDs>
property_and_authority: <statement; accepted authority, observed behavior, or hypothesis>
mechanism: <actors, durable state, actions, harmful orderings or failure windows>
current_protection: <tests/constraints; transitions, observable assertions, failure variations and execution evidence>
cheaper_baseline: <smallest credible way to address the same property>
remaining_gap: <what separate model exploration could add>
feasibility_and_cost: <abstraction, adapter/observability if needed, one-time and recurring work>
evidence_and_unknowns: <source references and decision-changing uncertainty>
```

Start with one decisive property or behavioral uncertainty; add others only when they cover distinct obligations. Code describes current behavior but does not independently establish the intended contract. Distinguish observed behavior from falsifiable candidate invariants and accepted requirements. Missing documentation permits descriptive model recovery; ambiguous business rules defer the corresponding correctness verdict, not all extraction. Preserve uncertainty instead of silently choosing convenient semantics.

Choose a genuine baseline: an assertion, table-driven or property-based test, database constraint/transaction plus integration test, deterministic schedule test, or corrected framework configuration. Compare the same property and failure mechanism; a weak happy-path suite is not a fair alternative to a carefully designed formal pilot.

Map each shortlisted property/risk to the transition exercised, real state/effect asserted, failure variations and executed evidence; authored tests alone are not observed coverage. Recover at most one initial as-is model when unclear ordering or semantics prevents a decision. Keep current defects in that model and compare proposed fixes separately. Record where each finding first arose; source-reading discoveries are not model-checker discoveries.

## 3. Use history selectively

Use history when it can reveal an unclear boundary, repeated mechanism, relevant regression, or maintenance cost. Do not require a repository-wide history pass when the caller already supplies a boundary and sufficient evidence. A consequential new protocol can justify a pilot without any prior incident.

For discovery, start with 180 days and a 90-day comparison if both help the decision; otherwise choose a smaller relevant release/change window. Record revision, as-of time, history policy, and truncation. Inspect selected diffs and linked issue/PR records before calling a commit a verified fix. Git timestamps and reachable commits are not deployment dates or production exposure.

| Signal | Use it to investigate | Do not conclude |
| --- | --- | --- |
| Repeated retry/locking edits | Unstable ordering assumptions | Every edit repaired a defect |
| Fix/hotfix/revert words | Candidate patches and linked records | Confirmed incidents or severity |
| Route/worker/schema cochange | Possible behavioral coupling | Runtime dependency or causation |
| Repeated confirmed invariant failures | A recurring failure class | Identical root cause without inspection |
| Flaky concurrency tests | Timing or isolation hypotheses | A proven implementation race |
| High churn | Where to read next | A requirement for Quint |

Use the optional collector when a bounded metadata inventory saves work. Set these shell variables to the actual skill directory, repository, revision, ISO-8601 as-of timestamp with timezone, and output directory first:

```bash
python3 "$PRAGMATIC_QUINT_DIR/scripts/collect_evidence.py" \
  --repo "$PROJECT_DIR" --revision "$REVISION" \
  --as-of "$AS_OF_UTC" --days 180 \
  --max-commits 2000 --max-files 200 --max-pairs 100 \
  --out "$ASSESSMENT_DIR/evidence.json"
```

Read `--help` and the report's warnings. Keep assessment output outside the project tree unless project artifacts are requested. The helper runs bounded read-only Git commands and reads allowlisted manifests; it does not run project code or fetch network data. It is optional, uses Python's standard library plus Git, and has been exercised on Linux; its POSIX pipe handling may need replacement by equivalent bounded Git reads on another host.

Preserve these limitations when using its output:

- A valid Git revision supplies committed files only; tracked dirtiness is reported, untracked files are not inspected. Exported trees, missing revisions, and partial clones fall back to filesystem manifests; partial clones are not hydrated.
- History covers reachable non-merge diffs. Merge-only resolutions can be missed; shallow boundary roots are skipped. Dates use committer timestamps. An unavailable query, cap, or unreadable diff leaves missing evidence, not zero changes.
- Generated/vendor/lock paths are excluded lexically. Root and bulk commits remain in raw counts but not cochange; formatting-only changes are not detected semantically. Do not rank by raw counts without checking these effects.
- Rename edges retain old/new paths without consolidating lineage. Cochange uses a bounded file universe and the longer requested window. Neither establishes a behavioral dependency.
- Check `manifest_coverage` to see what the inventory recognizes. It summarizes selected `package.json` dependency metadata and script names, and lists regular `go.mod` and `pyproject.toml` paths without reading their contents. An empty list says nothing about other build files or inline script requirements. Dependency specifications are declarations, not resolved versions.
- Keyword matches are unconfirmed candidates; the report omits subjects, authors, and emails.

For a finalist, inspect relevant renames, merge resolutions, configuration/lock changes, and real faulty/fixed revisions manually. Exclusion from ranking is not permission to ignore causal evidence. Sample unchanged consequential behavior too; a churn filter misses it.

## 4. Add incidents or telemetry only when useful

Start with existing authorized incident reports and aggregates. Read additional data only to resolve selection, assumptions, failure modes, or acceptance criteria. Request a narrow redacted export only when the missing information changes the decision; do not make production access a prerequisite or perform production experiments during assessment.

Keep observation, inference, and uncertainty separate. Record source/revision/time range and exposure denominator where available. Missing or sampled events cannot establish absence of failure. Request error rate is not invariant-violation rate: a successful response can accompany wrong durable state. Avoid exporting credentials, raw customer inputs, or unnecessary identifying data.

When observed-history checking is a candidate, first establish whether operation IDs, versions, attempt/effect checkpoints, deployment cohorts, and causal ordering can support it. Wall-clock order across hosts alone is insufficient. Leave the adoption decision deferred when logging cannot distinguish an invalid history from a permissible completion; do not infer conformance from sparse logs.

## 5. Select the smallest useful setup

Apply these gates in order and stop once the decision is supported:

1. **Intent:** Identify the consequential behavior/question and property status. A correctness verdict needs an accepted authority. Missing intent defers that verdict while descriptive recovery and hypothesis discovery may continue; do not invent the contract.
2. **Fit:** Identify how state, ordering, or failure composition creates the risk. Otherwise prefer the adequate conventional check.
3. **Alternative:** Identify the cheapest credible protection and its remaining gap. Assessment can describe this comparison; it need not run a pilot or install dependencies.
4. **Abstraction:** Show that a small model can retain the harmful schedule and relevant atomicity. A model that removes the mechanism cannot justify adoption.
5. **Connection:** For conformance, identify a real callable implementation, observable state/effects, isolation, and needed schedule control. For observed histories, identify adequate logging. Missing connections do not invalidate a useful design-only model.
6. **Value:** For a proposed pilot, state what finding would justify its cost and what would stop it. For a completed pilot, compare observed additional signal or lower ongoing cost against the baseline, including failed/inconclusive experiments. Distinguish a baseline frozen before discovery from a later counterexample-informed regression test; discovery value and maintenance value can support different decisions.

Use ordinal judgments with evidence for impact, verification gap, state/ordering fit, model feasibility, connection feasibility, and one-time/recurring cost. Keep confidence separate. Do not calculate a synthetic risk score, invented ROI, or probability from churn and adjectives. A low-frequency catastrophic failure can justify design exploration on risk grounds; label that rationale honestly.

Prefer a candidate with consequential uncovered behavior and a small faithful model. For close alternatives, use one cheap discriminating experiment rather than arbitrary weights. Report the nearest alternative and why it was less useful. Count model review, adapter/test seams, CI time, false alarms, and upkeep; avoid a broad program to justify a sunk pilot cost.

Keep rejected candidates and their nearest cheaper protection. Infer permitted operations from the task: when probes are excluded, return inspection and proposals; otherwise preserve application files while carrying out authorized local checks or scratch experiments within budget. Do not insert another generic approval gate. A static assessment can support a plausible candidate, not a measured reliability gain.

## 6. Return a decision with evidence

Use one row per proposed use: `decision: adopt | skip | defer`, `use: design | conformance | observed-history`, and `lifecycle: one-off | maintained` for adopted uses, otherwise `null`. Use `none` when no use is worth considering. Split different decisions: adopting a design model must not imply adopting an untested conformance setup. Keep recommendations separate from actual check results.

Attach existing evidence/property IDs; create compact IDs only when none exist. Each material conclusion needs a source, direct observation, inference, confidence, and limitation. Reuse the caller's report format instead of creating another ledger. Give a concrete next action or stop condition and preserve unresolved critical risks when Quint is skipped. A defensible bounded choice is the goal; do not claim a globally optimal setup.

For a value audit, also state `benefit_status: demonstrated | plausible | not-shown | inconclusive` with the specific contribution and evidence described in the value-audit reference. This does not replace decision/use/lifecycle or turn a model result into implementation evidence.
