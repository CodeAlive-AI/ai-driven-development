## SYSE.Application:3 - APP-SYSE-03 — Worked application: choose and bound an authentication-service migration

This example shows how to combine engineering results when each answers a different part of the same question. Which findings can eliminate a candidate? Which must hold together to select one? What else will the parties need before acting on that selection?

In this constructed case the operating organization, software provider and integration provider have agreed on their migration work and acceptance responsibilities. These agreements organize the extended enterprise for which the authentication System is the system of interest (SoI). The architecture Agent chooses a candidate for trial preparation. The release Agent decides whether to deploy. The project draws on a specialist result for software security. Specialist Methods and authorities govern cryptographic design, threat modelling, privacy and legal questions.


### SYSE.Application:3.1 - 1. Fix the System, use, and decision

Use `SYSE.1` to identify the System and use at stake. Here the deployed System is `AccountAccessService` in configuration `AS-7.4`. Account holders need to log in to tenant applications even during a five-minute loss of communication between two regional session stores. The choice affects them, the tenant applications, the incident-response team and the service operator. The project asks whether to prepare a candidate for a limited production trial (a canary). Its focus, `AccountAccessProjectFocus-R1`, excludes unrelated identity governance and user-interface changes.


### SYSE.Application:3.2 - 2. Compare architecture alternatives using displayed evidence

Start with the conditions the operator has adopted for this choice. The project's software-security Agent applied `ProjectSoftwareSecurityThreatModelingMethod` in `AuthenticationThreatModelingWork-TM4`. The resulting assessment, `AuthenticationThreatModelResult-TM4`, identified two protections the operator adopted. Regional cache replication, where used, has to be mutually authenticated and encrypted. Acceptance of a revoked credential has to end within 120 seconds.

The architecture Agent develops three alternatives with different components and interfaces under `SYSE.5`. The operator sets three further limits for comparison. Fewer than 1% of logins may fail, 95th-percentile login latency may be at most 3 seconds and rollback may take at most 30 minutes.

With `SYSE.6`, identify what would settle each question. A controlled replay supplies observations for the three service limits and the duration of acceptance after revocation. Use that duration in the tested configuration. The nominal lifetime of a credential leaves open when the service stops accepting it. For the protection of regional replication the operator relies on a separate specialist assessment.

For this comparison replay the same set and timing of eligible login attempts under the five-minute interruption in each configuration. Use the operator’s rule for when an attempt has failed. Count failures even when no reply arrives. For the latency limit, establish with the operator which attempts count, what starts and ends the clock and how failures and missing replies enter the percentile. Apply the same rules to all three alternatives. The table stipulates results under the operator’s rules. Recalculate from the attempts if a different rule is intended. For A the team used `AS-7.5-rc2`.

| Alternative | Failed logins | Revoked-credential exposure | p95 login latency | Rollback | Result of the four replay checks |
| --- | ---: | ---: | ---: | ---: | --- |
| `A` — replicated regional session cache | 0.6% | 80 s | 2.4 s | 18 min | Meets all four limits. Check the separate assessment of replication. |
| `B` — signed ten-minute tokens with a revocation feed | 0.4% | 600 s | 1.8 s | 12 min | Rejected for this use because the 120-second security limit fails. |
| `C` — retain the single-region session store | 8.2% | 35 s | 2.1 s | 8 min | Rejected because the failed-login limit fails during the partition. |

B fails the time limit for revocation and C fails the limit on login failures. Each failure excludes that candidate in this comparison. For A, all four measurements meet their limits. The specialist has also assessed replication in `AS-7.5-rc2` under the proposed trial conditions and confirmed that it meets the protection the operator adopted. Both results apply to the same candidate and use.

The architecture Agent accepts the additional work of operating the replicated cache as a trade-off and selects A for trial preparation in `AuthenticationArchitectureDecision-AD7`. If the specialist had assessed only another configuration, the table would still exclude B and C. To select A the team would need grounds for applying that assessment to this configuration or a fresh assessment. This is why the comparison can eliminate two alternatives before it can justify choosing the third.


### SYSE.Application:3.3 - 3. Bind the recommendation to configuration, effectivity, and evidence

With `SYSE.13`, the configuration Agent specifies where and when the candidate would be used. The proposal covers `AS-7.5-rc2` for `TenantCohort-Canary`, 5% of eligible traffic in `EU-West` and `EU-Central` for seven days. With `SYSE.4`, the assurance Agent checks which configuration and interruption the replay covered and matches them with the scope of the specialist assessment. The results support the four measured claims in the replay. A wider release, a different region, token lifetime or threat model would reopen the affected claims.

The release-preparation Agent uses `SYSE.14` with the architecture decision, configuration account, replay result, `AuthenticationThreatModelResult-TM4`, the replication assessment and rollback evidence. The project’s agreed release procedure calls for security permission before deployment and a separate decision on widening after the canary observations. The Agent recommends preparing `A` as `AS-7.5-rc2` for the stated 5% canary and retaining `AS-7.4` for rollback. Before deciding whether to authorize deployment, the release Agent checks the permission and whether the team can actually restore `AS-7.4` in the proposed setting. The replay gives a measured rollback duration of 18 minutes. The team still has to establish that the means of restoration will be available. Deployment itself is separate work.


### SYSE.Application:3.4 - 4. What transfers and what remains specialist

For a similar choice, identify the intended use and affected Systems before comparing alternatives. For each condition, ask whose result could establish it and to which configuration and use that result applies. Work out which single findings can exclude an option. For a positive recommendation, bring the applicable findings together for one option and expose any trade-off to the agent authorized to accept it. If several options qualify, compare them by the recipient's priorities. If none can yet be selected, distinguish a failed condition from a missing assessment.

Keep the System being changed distinct from the build, deployment and observation platform used to change it. Part VII supplies Methods for runtime work, exposure and technical recovery where applicable. Specialist practice supplies cryptographic construction, authentication threat modelling, privacy and data-protection analysis, security-specific deployment conditions and security-incident response. Each decision remains with its authorized holder.


### SYSE.Application:3.5 - Result, stop, and reopen

For this migration the replay leaves A as the only candidate within all four limits. With the matching specialist assessment and the accepted operating burden, the architecture Agent chooses A for preparation. The release Agent still needs the applicable security permission and a usable rollback arrangement before deployment. Observations of the limited trial will inform the separate decision about wider use. If an input changes, follow its effect through the choices below.

| Changed input | Reopen |
| --- | --- |
| choice of product referent or a changed use, affected System or horizon that can change that choice | `SYSE.1` project-focus result; if the product focus still holds, reopen only the affected use, architecture or release decision |
| an architecture option, bearer/interface relation, any of the four limits, the protection of regional replication, the supporting specialist conclusion or the accepted operating burden | `SYSE.6` architecture choice |
| candidate configuration, cohort, region, traffic share, or seven-day effectivity | `SYSE.13` configuration result |
| replay conditions, observation values, evidence window or whether the replay and specialist assessment concern the same candidate and use | `SYSE.4` evidence-use result |
| security permission, rollback availability, or canary observations | `SYSE.14` release recommendation |
| threat model, cryptographic construction, privacy constraint, or security authority | the owning software-security or legal Method and source |
