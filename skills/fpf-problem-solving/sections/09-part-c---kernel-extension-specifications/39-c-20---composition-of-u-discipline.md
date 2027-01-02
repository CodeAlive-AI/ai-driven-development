## C.20 - Composition of `U.Discipline` (Discipline-CAL)
> **Status:** Stable
> **Type:** Pattern




### C.20:0 - Use This When

Use this pattern to establish what makes an existing field a discipline, to design the connection between knowledge and practice in a proposed field, or to maintain that connection as the field changes. Begin with the work the discipline is meant to sustain. Practitioners may be producing something, investigating a phenomenon, or keeping an activity effective over time. What must they understand to do that work, and how can the results of their work test or improve that understanding?

Typical moments include:

- comparing rival traditions without letting a shared label, Bridge or comparison table merge them;
- reusing a practice across semantic localities while preserving local meanings, direction, tolerated loss and field boundaries;
- testing whether a Method, theory, standard or subdiscipline is a constituent rather than merely used, cited, registered or taught in the field;
- determining continuity while a canon, standard or accepted practice changes, and identifying another whole when the reidentification rule fails;
- using an applied, multidisciplinary or transdisciplinary classification under its stated criterion.

**Primary EntityOfConcern.** One exact `U.Entity` candidate being tested for recognition as `U.Discipline`. The candidate is recoverable before the classification result.

**First useful move.** What does the proposed field enable practitioners to do or explain? Start with a problem the field is meant to address. Trace the knowledge that guides how practitioners address it and the reusable practice through which results can challenge that knowledge. This gives you candidates for both kinds of contribution. A field may also use a result supplied from outside. To distinguish the two, establish which contribution the field's own practice requires or currently realizes as an admitted alternative and how it connects to the others. For recognition of the discipline, test the exact candidate and its independently identified parts under section 4.1. A narrower question about one use can be settled by the grounds for that use.

**What goes wrong if missed.** A field name starts doing the work of a canon, method repertoire, institution, bridge, comparison policy, and maturity score at once. The reader may then treat a card or graph as establishing parts, or treat changes to a journal, standard, method list, or dashboard as establishing a new discipline. Cross-locality reuse can also look valid after local meanings, evidence lanes, or comparison rules have drifted.

**What this buys.** A practitioner can say what the discipline is made of, how the parts form one practice-and-knowledge whole, what remains the same through change, and which surrounding objects are merely used by discipline work. That makes comparison, transport, stewardship, and edition work inspectable without reducing the field to a document list or domain label.

**Not this pattern when.**

- Use domain or catalogue work for a subject-area label.
- Use the effective `ReferenceScheme`, `ClaimScope`, and F.17 local-sense row for one local meaning.
- Use F.9 to test a proposed semantic relation between two exact F.17 `SchemeSenseCell` values from different semantic contexts.
- Use C.2.1 and its publication or source-use patterns for one theory, standard, canon item, or their exact episteme edition.
- Use C.3, C.2.1, and direct historical or provenance relations for a school, variant, lineage, or classification.
- Use A.3.1 and B.1.5 for a Method or composite Method.
- Use A.15.1 for dated Work.
- Use A.22 for a selected relation organization.
- Use A.19.CPM for an actual comparison.
- Use C.21 for field-health characteristics.
- Use E.24.PUB for publication.

Use C.20 when determining, explaining, or relying on whether one exact field-level candidate has the required construction and continuity. The result may be `true`, `false` or `unknown`. Return `unknown` if the available grounds still allow both answers. A missing record alone does not show that the candidate is only a collection. Continue with the separately supported objects or collection when those suffice.

### C.20:1 - Problem Frame

Disciplines can persist while theories, standards, methods, organizations, publications, and vocabulary change. In practice that persistence is carried and refreshed through knowledge canons, codified practices and standards, and institutional carriers such as journals, professional bodies, curricula, committees, and laboratories, while none of those carrier families is identical to the discipline. FPF therefore needs a typed, provenance-preserving field-level composition account. That persistence cannot be explained by a stable name or by one fixed five-position card. It needs exact constituents, direct constructive part relations, whole-forming facts, a field assembly, a reidentification rule, and a whole characteristic that the composition produces or sustains.

The construction requires both reusable practice and knowledge. A bibliography without reusable ways of investigating or intervening is a knowledge collection. A method catalogue without field-level claim organization is a repertoire. An institution may sustain both through work, but the institution is a separately identified system. C.20 asks when exact parts and their couplings warrant one further whole.

### C.20:2 - Problem

Without a direct construction test:

- labels, organizations, document sets, curricula, or registries are mistaken for disciplines;
- a canon item or method is called a part merely because a community cites or uses it;
- rival traditions are either flattened into false consensus or treated as separate disciplines without an identity test;
- a changed standard, publication, or health score is mistaken for a new discipline edition;
- bridge loss, comparison admissibility, evidence strength, and selector policy leak into discipline identity;
- an optional selected structure is treated as a context holon, subdiscipline, or breadth count.

### C.20:3 - Forces

| Force | Tension |
| --- | --- |
| **Pluralism vs cohesion** | Rival claims and practices can remain visible while the assembly must sustain one field-level whole. |
| **Continuity vs reidentification** | Parts and relations can change while the same discipline continues, but a name must not hide a changed assembly or boundary. |
| **Readable minimum vs constructive assurance** | Ordinary work needs a short part-and-assembly account; reliance-bearing work may need a C.13 trace, evidence, currentness, and assurance. |
| **Local meaning vs cross-field reuse** | A practice or term can be reused through an exact bridge without the bridge becoming a discipline part or merging its endpoints. |
| **Rigor vs agility** | Exact parts and identity are required, while comparison, publication, health, and registry apparatus are added only for a named receiving use. |
| **Didactic presentation vs ontology** | A discipline card can aid reading but none of its rows, columns, or empty positions makes a world-side relation obtain. |

### C.20:4 - Solution - recover the whole from direct construction

#### C.20:4.1 - Run the complete recognition test

`U.Discipline` is the admitted durable holon kind for a field-level practice-and-knowledge whole. It is neither a `U.System` nor a `U.Episteme` by default. C.20 supplies its construction criterion; A.1 recognizes a candidate under that kind when all six components below and the practice-and-knowledge condition hold.

Recover six constructive components for the same candidate:

1. **Exact candidate.** Identify one exact `U.Entity` and its proposed field boundary. A public name or description is only a designator or episteme about that candidate.
2. **Exact constituents.** Identify every claimed part under its direct kind and identity pattern. The construction must contain at least one exact knowledge-bearing contribution and at least one exact reusable-practice contribution; these are assembly contributions, not fixed part kinds or heterogeneous card positions.
3. **Constructive part relations and assembly.** Recover each obtaining `disciplinePartOf(part, candidate)` occurrence and every other exact whole-forming claim needed by the assembly. A list, co-use, adjacency, or common publisher supplies none of them.
4. **Identity and reidentification rule.** State which constituent, relation, boundary, or coupling changes preserve this candidate and which identify another whole or end the current one.
5. **Composition-grounded whole characteristic.** State at least one exact A.17-governed Characteristic whose value or state is produced or sustained by the practice-and-knowledge composition and is not attributable to one constituent alone. Use A.18 for Scale legality. Apply C.16 when the work calls for designing a measurement or interpreting a measured value.
6. **Larger-assembly compatibility.** State the candidate boundary, exposed practice-and-knowledge interfaces, relevant whole characteristics, and identity-preservation conditions that make it admissible as a possible constituent under at least one governed larger field assembly. Follow one such assembly through the connections that would have to work together (§4.2). Can the other constituents supply their contributions under the same conditions while the candidate retains its identity? Exhibit a possible fit or show that the conditions you have established suffice under the assembly rule (§5.1). Actual inclusion needs its own grounds.

The candidate is recognized as `U.Discipline` only when all six components and the C.20-specific practice-and-knowledge condition hold. Check the conditions together on each account consistent with the evidence (A.1 §§4.2–4.2.1). Resolve conflicting premises first. If no remaining account meets them all, the answer is negative. For condition 6, each account may admit a different larger assembly. A materialized classification assertion is a separate C.2.1 episteme about the candidate. Evidence can support that assertion and receiving work can rely on it, but neither creates the discipline.

#### C.20:4.2 - Direct `DisciplinePartOfRelation`

C.20 directly governs `DisciplinePartOfRelation`, expressed in Plain register as `disciplinePartOf(partEntity, candidateDiscipline)`. The first participant is one exact `U.Entity` already identified under its subject pattern. The second is the exact candidate `U.Entity` under the C.20 test; this participant meaning does not presuppose that the candidate has already passed the test.

The predicate obtains throughout an interval exactly when all of the following are true:

- the candidate's actual field assembly includes the exact part as a required contributor or a currently realized admitted alternative for one required knowledge-bearing or reusable-practice contribution;
- at least one exact whole-forming claim is true: that contribution connects to the candidate's field boundary, to another required contribution, and to the declared composition-grounded whole characteristic;
- the candidate's direct reidentification rule treats the current part, its contribution, and any allowed replacement as belonging to this continuing assembly.

Eligibility, citation or participation alone does not establish the required contribution and whole-forming parthood.

When the possible encompassing field is still unknown, follow a practice that uses the local field's work or a proposed practice that would need it. In an existing practice, ask what practitioners produce, investigate or sustain with the local field's contribution. How would changing that knowledge or Method affect their work or what they can establish? Who examines their results? For a proposed field, use the intended work to design these connections and state what would put them into practice. Follow that connection in each direction. A team may simply buy an analysis and act on it. To establish that the local discipline itself forms part of a larger one, identify the wider field's assembly and show that it incorporates the local coupling of knowledge and practice under the conditions above. Sometimes the available grounds establish only that such an assembly is possible. A practical need discovered in an external user can still warrant development of the local field.

One occurrence is identified by `<exact part entity, exact candidate, maximal continuous obtaining interval>`. Establish the start of each part’s contribution separately. When all are first needed together, some may already belong to the field. If the same part leaves the assembly and later returns, the two episodes are distinct occurrences. A changed observation or evidence window does not split an ongoing occurrence; actual cessation and resumption under the direct predicate do. Reidentifying either participant also identifies another occurrence.

Multiple contribution claims for the same part do not create several part occurrences during the same continuous interval. If typed declaration reuse is needed, the direct relation has only the two participant meanings above; other contribution claims and qualifications do not add participant slots. Qualifiers and whole-forming claims keep their subject patterns.

#### C.20:4.3 - State whole-forming claims before choosing notation

Work from the field question to the contributions that can answer it. Which distinctions in the knowledge change a practitioner's investigation or intervention? What result of doing that work can count against a claim or lead to its revision, and how would practitioners recognize it? A trace through one investigation can identify a coupling. For an account of the whole field, explain how the coupling holds over the intended work or recover the further contributions and connections that work needs. Where practitioners use an outside result, establish separately whether the knowledge or method that supplied it belongs to their field. For a proposed field, these connections can guide the design. To describe an existing field, establish which connections operate. Explain the assembly in the language of the field.

- which exact claim-bearing contributions supply the field's knowledge commitments, distinctions, explanatory resources, or admissible questions;
- which exact methods or other independently governed parts supply reusable ways of investigating, designing, intervening, evaluating, or learning;
- which claims state how knowledge contributions constrain, explain, or qualify practice contributions;
- which claims state why separately governed results of actual practice are relevant to evaluation, revision, or replacement of knowledge contributions;
- how incompatible or rival contributions coexist without being silently equated;
- which boundary, stop conditions, exposed interfaces, and substitution conditions keep the assembly one field-level whole.

Each whole-forming statement stays at the lightest truthful disposition supplied by its direct relation pattern or A.6.RCD: an existing direct predicate, a local compound claim, or a reusable predicate-definition episteme. A readable arrow such as `uses`, `supports`, `tests`, `belongs to`, `standardizes`, or `aligns` does not admit a relation kind and does not make a part relation obtain.

The assembly rule names the exact current part relations, contribution meanings, whole-forming claims, permitted alternatives, incompatibilities, boundary conditions, failure conditions, and substitution conditions. A C.13 `Gamma_m.sum` construction trace may report those facts when a named use needs an inspectable account. The trace is a C.2.1 episteme and creates none of the parts, relations, assembly, identity, or characteristic.

A construction account lets the reader review the field as a whole, trace the provenance of its claims, and use it in separately governed publication and admissible comparison. A Discipline Card or another readable form can present this account. Its completeness depends on the parts, obtaining relations, assembly and identity grounds above.

Identify canon contributions as exact epistemes and claims, and distinguish standard epistemes, Methods and practice claims. Identify the organizations supporting the discipline as systems, and recover their relevant system-role kinds, assignments and Work separately. Identify semantic crossings through exact F.9 occurrences and separate bounded-use propositions, and comparison, evidence, assurance and acceptance policies through their declarations. Section 4.6 supplies intake prompts and subject patterns for these objects. Their place in a card or argument list establishes neither discipline parthood nor identity.

#### C.20:4.4 - Identity, continuity, and change

The discipline's identity is not the extensional part list. It is the exact candidate with its field boundary, practice-and-knowledge assembly principle, obtaining constructive relations, whole-forming architecture, and declared whole characteristic under one direct reidentification rule.

The same discipline may continue through a permitted canon revision, method replacement, institutional change, publication change, or temporary part-relation change when the rule admits that variation and the field boundary, required contribution meanings, essential couplings, and whole characteristic remain within their declared continuity conditions. The rule must say which substitutions are permitted and how the replacement contribution reconnects to the assembly.

To maintain a discipline, start with the work its practitioners must continue to do. Follow how the knowledge guides the work and how results reach whoever can test it. Identify who may revise the shared account when a test changes its grounds. To find what might warrant a revision, take one recommendation and the reason practitioners rely on it. What should happen when they follow it under the stated conditions? Vary a condition the recommendation treats as immaterial, or trace what happens when a stated condition lapses. Where could practitioners see that the expected result failed or the advice no longer applies? Work back from that observation. Would the practice reveal the finding and preserve what makes it significant? Would it reach someone who could revise the guidance before the next decision that needs the change? A revision can also change which findings anyone will see. Find which connections still work under present conditions and where the connection is at risk or has broken. Continuing a sound practice can be sufficient. If results have stopped reaching practitioners, restore that exchange. If the knowledge or method itself needs revision, establish how the revised contribution will work with the others. For a commission to sustain the field in operation, carry out the needed work and establish that the connections still serve it. For an inquiry about continuity, evidence of existing practice can already answer the question.

Use what the receiving practice needs to choose the next work. If the existing explanation cannot distinguish outcomes that matter in that practice, formulate the unanswered question and determine how it could be investigated. If the explanation holds but the practice loses a needed distinction, compare what observation, recording, expression and interpretation each receive and supply. Restore the distinction where the loss occurs or choose an available Method that preserves it. Including an omitted field in an export can suffice when practitioners already interpret that field correctly. If the explanation and the Method already preserve what the practitioners need, the missing contribution may be access to observations, equipment, a capable practitioner or a way for another practitioner to learn. C.40.OD connects these contributions when their results depend on one another. C.32.MWA.PP and C.36.RP help arrange their joint performance and continued availability. Return the result to the work that needed it. What can its practitioners now establish, produce or keep operating, and under what conditions? A trial may support continued use, require a narrower claim or reopen the original question. An error confined to the account of the discipline calls for correcting that account.

A change the rule excludes defeats continuity. Failing one sufficient test can still leave continuity open (A.1.RI §4). When a receiving use asks whether the old whole can still explain the case, run B.2's existing-whole explanation check after the direct C.20 facts are recovered. Loss of evidence, another description edition, a renamed field, or a stale registry entry does not itself end or create a discipline.

"Discipline edition" can concern different objects. Recover the changed subject:

- revised canon, standard, method description, classification assertion, or discipline description is another C.2.1 episteme when its identity discriminator changes, with historical continuation tested separately;
- a newly available edition has its own E.24.PUB publication occurrence, particular expression, carrier, audience, use, and availability interval;
- an unchanged discipline during a proper interval may be described through the direct temporal and A.14 phase route;
- a changed field assembly outside the reidentification rule requires another discipline candidate, not a renamed description.

Identify a reusable publication form and its conformance separately when the current use relies on its rules. Keep the change rationale as claim content of one exact C.2.1-identified revision or decision episteme.

When historical continuation is asserted, the assertion about the exact `EpistemeEditionRelation` cites the exact source use, applicable continuity policy or rule, and the preserved and deliberately changed claim, EntityOfConcern, and scheme features that the rule consumes. Revision Work, Method, provenance, change facts, and evidence are case facts; no label establishes continuity.

When availability changes, trace the publication transition through the E.24.PUB occurrences that start, continue or end with their selected edition, audience, bounded use, particular expression, carrier, and availability intervals.

The rationale, edition-relation assertion, publication occurrences, and discipline reidentification result remain distinct; none decides another merely by being recorded.

#### C.20:4.5 - Require a composition-grounded whole characteristic

Name at least one exact Characteristic under A.17, its Scale under A.18, and its direct measurement or evaluation route when the work calls for designing that route or obtaining a value. A useful local choice is the degree to which the assembly sustains a replayable practice-knowledge coupling: independently identified knowledge contributions constrain field practice, and separately governed practice results can be used to test, revise, or replace those knowledge contributions under declared rules. The choice of this characteristic serves the local question. Use C.16 to construct a measurement model when one is needed. To report the measured value, establish the grounds for the measurement performed.

The value must depend on the composition. Citation count from one episteme, frequency of one method, size of one organization, bridge count, publication count, or a single maturity label is not a composition-grounded whole characteristic. Rival traditions can coexist when their boundaries, incompatibilities, permitted uses, and contribution relations are explicit; cohesion does not require false consensus.

**Does the connection work both ways?** For each required kind of work, take the particular claim and practice that must inform one another. Can the claim affect the work? Could a result of that same work reach whoever can revise the claim with enough of its grounds intact? Match by claim, practice and use before combining answers. A field may teach one claim and regularly revise another. Even when both paths exist for the same claim, the guidance may prevent anyone from observing a failure. Follow what would reveal it from before the guidance takes effect (§4.4).

C.21 is the pattern for discipline-health characteristics such as reproducibility, standardization, diversity, and disruption balance. A health reading can reveal pressure to inspect construction or reidentification, but it is not a part, assembly fact, identity rule, or classification result.

#### C.20:4.6 - Keep neighboring objects with their subject patterns

Keep the three boundaries explicit. A **domain** is a subject-area or catalogue designation. A **semantic locality** is the bounded use of exact local meanings under its effective ReferenceScheme, ClaimScope, and direct F.17 pattern; it is not another holon or a discipline constituent by locality alone. A **discipline** is the exact field-level practice-and-knowledge whole recognized by the C.20 construction test.

The same or similar word across domains or semantic localities establishes none of shared meaning, one discipline, parthood, or identity. When a use relies on a semantic crossing, state the two exact local senses and cite an F.9 Bridge only if its predicate obtains; field or locality difference alone creates no Bridge. Then test each discipline candidate independently; even an obtaining high-congruence Bridge does not merge its endpoints.

Use these intake prompts to recover candidate contributions and surrounding dependencies, keeping each item under its subject pattern:

- **canon candidates:** theories, models, reference works, definitions, proof traditions, benchmark descriptions, and other epistemes treated as canonical;
- **practice and standard candidates:** accepted Methods, norms, standard procedures, measurement conventions, and admissible comparison rules;
- **institutional and organizational candidates:** journals, committees, curricula, professional bodies, laboratories, and other institutional arrangements that may carry or refresh field work;
- **cross-locality candidates:** exact F.9 Bridges, F.17 term or local-sense rows, Bridge descriptions, and loss observations used across semantic localities or source traditions;
- **comparison candidates:** exact Characteristics, Scales, Units, comparators, evidence policies, and CG-Spec declarations used to make a named comparison admissible.

The palette prevents those reader questions from disappearing; it is neither a required five-part decomposition nor a constructor. Filling every category is not required. Every item remains under the subject pattern below and becomes a C.20 part only when `disciplinePartOf` independently obtains.

| Apparent discipline content | Subject pattern and C.20 boundary |
| --- | --- |
| field or domain name | catalogue, designation, or wording pattern; the name is not the candidate or its construction |
| theory, model, canon item, definition, standard, or practice description | C.2.1 identifies the exact episteme; it becomes a discipline part only if a separate `disciplinePartOf` occurrence obtains |
| reusable method or method family | A.3.1 identifies each Method and B.1.5 any composite Method; use, registry membership, or family similarity is not discipline parthood |
| organization, laboratory, committee, journal operator, or professional body | A.1 identifies any system; its system-role assignments and Work stay direct; carrying or stewarding a discipline is not parthood |
| dated research, engineering, teaching, revision, evaluation, or governance work | A.15.1 identifies each Work occurrence; performing work about or within a discipline does not make the work or performer a part |
| selected organization of relations for one model use | A.22 identifies the dependent `U.Structure`; selection gives it no holonhood or discipline parthood |
| semantic Bridge | F.9 identifies an occurrence only after two exact F.17 `SchemeSenseCell` values resolve and its predicate obtains; a field or locality difference alone creates none, and the Bridge never joins its endpoint disciplines into one whole |
| structural correspondence | Use its direct governor; C.34 applies only to a declared architecture-preservation claim. A structural mapping establishes neither an F.9 Bridge nor one discipline. |
| comparison predicate, characteristic space, comparator, or aggregation | use C.16 for the measured values and A.19.CPM for the exact comparison; comparability is not a discipline constituent or identity condition unless a separate C.20 whole-forming claim makes an exact contribution current |
| publication, form, carrier, card, dashboard, registry, or bibliography | C.2.1, E.17, and E.24.PUB keep content, form, carrier, and availability separate; publication does not construct the field |
| evidence, provenance, currentness, assurance, gate, or authorization | use A.10 for evidence and provenance, G.11 for currentness, B.3 only for an actual named assurance claim, A.21 for gates, and the applicable decision pattern for authorization or choice claims; epistemic support changes no world-side part or identity fact |

Any entity in this table can become an actual part only when it is independently identified and the C.20 predicate separately obtains. Its ordinary association with the field is never enough.

#### C.20:4.7 - Optional bounded-model-use structure

Discipline work can use an independently selected `BoundedModelUseStructure` when the selected organization of exact relations changes how a named model is interpreted or used in that work. Trace how the practitioner uses the model to answer a question. Trace the relations used in the answer back to what establishes them. If they concern reports, check what the reporting procedure lets you infer about their subjects, allowing for any uncertainty that could change the answer (§5.1). State the exact model, direct relation occurrences, selection basis, receiving work or claim, and the organization that matters. A.22 is the pattern for the structure and A.15.1 is the pattern for the dated work.

Selection establishes neither discipline parthood nor discipline identity; use the C.20 construction test for those claims.

#### C.20:4.8 - Breadth, tradition, lineage, and school claims

Applied, multidisciplinary, transdisciplinary, tradition, lineage, and school labels do not carry a universal C.20 classification rule.

- For a project-local kind, use C.3 to state exact intent, membership predicate, scope, and the candidate disciplines that satisfy it.
- A multidisciplinary claim normally needs several independently identified disciplines and exact contribution or use claims; co-listing fields or counting viewpoints is insufficient.
- In an interdisciplinary project, identify the result that depends on combining contributions from distinct disciplines. For a transdisciplinary principle or Method, identify the relation or operation that practitioners can interpret in different eligible disciplines and the conditions each interpretation must preserve (C.39.WA:4.3). A project can use such a principle within one discipline or while combining several. If the claim concerns the formation of a new discipline, test that candidate under section 4.1.
- A tradition, lineage, school, variant, edition, or provenance claim identifies its exact subject and the exact historical-continuation, source-use, method, similarity, edition, derivation, or provenance relation under that relation's subject pattern. Tradition or lineage can organize variants or editions within or across disciplines as an ordinary auxiliary value or a C.3 project-local kind; none is a discipline part, subkind, or public U-kind by label. A public kind requires its own direct governor, identity and use rule, and E.24.UK admission.
- An applied classification states what application-facing criterion is satisfied. Method use, one project, one organization, or one selected structure does not establish it by itself.

**Has a synthesis changed the field?** Take an inquiry the combined practice makes possible. What part of the question could practitioners pose, pursue or answer before the combination? Trace a judgement or a newly possible step back to what another school supplied. Even if the answer stands, compare how practitioners could reach or challenge it. Could they do the same work with any service supplying the same result on the agreed terms? If so, the field can use that result while leaving its production outside. Hold the reported result fixed and vary how it was obtained. If the judgement could reverse, trace it to the step that relied on the original procedure. Try specifying in the terms of supply what the provider would have to do or show for that step to hold. This can settle the use without incorporating the other practice.

Now follow a finding back. What can practitioners now question or investigate differently? Try using the other practice’s contribution to derive a premise, challenge it or test it by a different method. Who can investigate it, change the shared explanation and revise what counts as a warranted answer in each practice? Use [C.39.SMS §§4.3–4.6](109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms43---derive-a-principle-that-changes-a-decision) to derive the connected revisions. If the field must now sustain that investigation and its return to practice, compare the required contributions with the replacements the present field admits (§§4.2–4.4). The change can add a method within the field, reorganize its practice around a different question, or warrant examining another candidate under §4.1. A proposed connection still needs evidence of operation for a claim about an existing field.

A practitioner can already face a recurring choice to use the combined Method as a whole. For its own pattern and the reasoning to recall at that choice, use [E.4.CM §4.5](../11-part-e---the-fpf-constitution-and-authoring-guides/06-e-4-cm---develop-connected-methods-as-framework-contribution.md#e4cm45---choose-the-public-owner-by-problem-and-scale). This use can arise within one discipline even when every constituent is familiar.

The classification can remain a C.2.1 claim without admitting another public U-kind. A changed label or classification result does not reidentify the discipline unless the direct C.20 rule independently says the field assembly changed.

#### C.20:4.9 - Crossing, comparison, evidence, health, and publication are conditional branches

Open these branches only when the named discipline use needs them.

**Cross-field or cross-sense use.** A cross-field use may use independently governed claims without a semantic crossing. When an exact cross-context semantic relation is claimed, first resolve two exact F.17 `SchemeSenseCell` values; F.9 identifies an obtaining Bridge only when their semantic-context projections differ and the direct predicate and dependencies are satisfied. A field, scheme, cell, or plane difference alone creates no Bridge. For an obtaining Bridge, keep a separate current C.2.1 bounded-use proposition whose EntityOfConcern is that Bridge and whose ClaimGraph names the proposed action `u`, exact direction `d`, use-specific correspondence rule `r`, tolerated semantic loss `t`, and affirmative or negative polarity. Observed loss and counterexamples remain evidence; the permitted-loss tolerance remains claim content. Neither one reidentifies the Bridge.

For ordinary evidence reliance, recover the descriptive A.10 evidence-provenance path and the independently established direct relations it cites for the same bounded use. Only `RelianceDisposition=pass` supports that affirmative use; `degrade` supports only the named narrower use, while `abstain`, `reopen`, `evidence-needed`, `assurance-needed`, or `blocked-current-use` does not pass the attempt. Use B.3 only when a named assurance claim is current, and require its result for that same bounded assurance use. Authorization and any actual comparison, substitution, translation, publication, or Work occurrence remain with their subject patterns.

**Crossing visibility and presentation checks.** Keep an exact Bridge and separate bounded-use proposition discoverable in an account that relies on that obtaining semantic relation. For a ReferencePlane-only crossing, keep the applicable plane relation and policy discoverable instead; if both facts are current, keep both under their own predicates. Materialize an E.18 `CrossingBundle` only when an independently current E.18 structural `GateCrossing` exists and a named downstream use relies on durable evidence for that structural crossing; if it also relies on cross-semantic correspondence, add E.18's separate F.9 block. E.17 governs publication packaging and A.21 governs any actual GateCheck or GateDecision.

For lane purity, inspect the current B.3 result by value: every characteristic keeps its bearer and scale, and any aggregation cites its domain model and assumptions; there is no universal F-G-R-CL fold. Apply E.10 lexical checks to the published labels, keep normative prose notation-neutral, and treat every discipline column as didactic only.

**Comparison or aggregation.** Identify the exact Characteristics under A.17 and their Scales, applicable Units and legal operations under A.18; C.16 supplies measurement results when the inputs are measured. A mean over an ordinal Scale and an aggregation that mixes unconverted or incommensurable Units are inadmissible: stop that operation, establish a lawful transformation or comparison scheme, or retain the separate values. When using A.19.CPM, bind its required profile pair, comparator, claim scope and selected slices, predicate when used, reference scheme and plane, evaluation point or interval, and evidence policy; check eligibility for that use, narrow the comparison or withhold it when required and retain the set-valued result of an admitted comparison. CPM does not aggregate. A numeric or profile aggregation uses its own justified combining rule and recoverable inputs and contributors; a selected A.19.ULSAM or B.1 `Γ-fold` retains that interface's arguments and result binding.

Ordinary comparison or folding mathematics needs no asserted dated `U.Work`. When the account asserts dated comparison or aggregation Work, or the receiving use consumes it, recover its A.13 core and independent A.15.1 admission; use F.6 only for precise assignment-bound attribution. A calculation application and its qualification window do not by themselves establish a dated Work occurrence.

When a comparison or aggregation is governed by a G.0 CG-Spec, its pre-operation check names the Characteristic ids, `ScaleComplianceProfile` with applicable Unit, polarity and legal-operation conditions, `MinimalEvidence`, and the admitted comparator or declared `Γ-fold` and contributors. Missing or unknown required declarations or evidence block that governed operation. Ordinary comparisons and aggregates still need compatible inputs and a lawful operation; they need no CG-Spec unless the receiving use selects that interface.

If the operation relies on an obtaining F.9 Bridge between exact F.17 `SchemeSenseCell` values, use the separate Bridge, bounded-use-claim and reliance branch above. A ReferencePlane crossing instead uses its applicable relation and policy; when both relations matter, retain both. These relations do not supply the operation's scope, comparator, inputs or result.

**Evidence, currentness, and assurance.** Use A.10 for source use and the evidence-provenance path, and G.11 for selected-edition currentness. When an imported source claim supports a construction, classification, comparison, publication, or assurance use, keep the exact source and edition plus only the lane tags, freshness window, or validity conditions that the receiving use consumes. Use this apparatus only for claims that need such reliance.

Open B.3 only for a named assurance claim. Its `AssuranceResult` identifies the target claim, assurance use, basis, disposition, limits, and reopen condition. If the argument consumes a characteristic or calculation, name its bearer, property, scale, unit, interpretation, basis, dependency model, assumptions, rule, and rival as applicable. C.20 supplies no default F/G/R/CL lanes, weakest-link fold, `SpanUnion`, congruence penalty, plane penalty, or assurance arithmetic. A Bridge-related penalty is current only when a named B.3 assurance claim uses an applicable declared domain model whose current facts and rule yield it; that value belongs only to the calculated `AssuranceResult` for that named use.

State `ReferencePlane` only when it changes an exact input or interpretation; when an exact plane crossing is current, cite the applicable plane relation and policy. The selected plane and its relation identify neither a discipline part nor a part relation.

Insufficient or unknown support narrows, abstains, requests evidence, reopens, or blocks the attempted assurance use under B.3; it does not make a part relation or whole obtain or cease.

**Health or state view.** C.21 can evaluate typed discipline-health characteristics. Local values such as emerging, consolidating, codified, or fragmenting need their defining criteria and support, with Scale, observation period and currentness conditions as required by the claim. A decision threshold belongs to the applicable decision rule; represent it as a G.4 AcceptanceClause when that formal acceptance interface is used. A state label, health vector, score, or dashboard transition does not itself reidentify the discipline.

**Description and publication.** The claim-bearing whole expressed by a discipline description, construction trace, comparison report, health series, card, or registry row is identified as an episteme under C.2.1 when that pattern's constitution test holds. E.24.PUB governs any actual publication occurrence and keeps selected episteme edition, audience, bounded-use declaration, particular expression, carrier, and availability interval distinct. Updating or publishing the account changes neither the field assembly nor its past.

### C.20:5 - Archetypal Grounding

#### C.20:5.0 - System/Episteme contrast

The examples distinguish the field candidate from a system, episteme and the relations used to describe its construction. Each cell retains its own subject pattern; the table is not an assembly rule.

| Reader function | System-side safety scene | Episteme-side discipline scene | C.20 boundary |
| --- | --- | --- | --- |
| **Exact object** | One production line with hazardous operations is an exact `U.System` under A.1; its work and state remain separate. | One exact canon or discipline-description `U.Episteme` states accident-model and tolerable-risk claims about its declared EntityOfConcern under its effective ReferenceScheme. The `SafetyEngineering-SE` field candidate remains another entity. | Neither the system nor one episteme is the discipline; identify the field candidate and test its construction independently. |
| **Concept contribution** | The plant uses acceptance claims about specified rigs and periods. Identify their content under C.2.1. An empty evaluation form need not state any of those claims. | Canon content can include causality models, design rules, proofs, benchmarks, formal knowledge bases, proof carriers, and concept schemas under their direct episteme, form, or representation patterns. | Ask which exact claim-bearing contribution is constitutive and which whole-forming claim states how it connects to the assembly; conceptual relevance alone creates no part. |
| **Symbolic representation** | Local SOP and checklist notation can express plant procedures for one bounded use. | CLIF, RDF/TriG, proof scripts, diagrams, and other notation packages can express or represent canon content. | Use A.6.3.RT for a change of representation, E.17 and E.24.PUB for form, carrier and publication, and C.29 for a mathematical interpretation; symbolic appearance identifies none of System, Episteme, or Discipline. |
| **Assembly contrast** | Follow a plant procedure back to the safety claim that guides it. Which findings can the plant pass on for reconsideration of that claim? | Find where the canon states the claim and how an incident investigation could challenge it. Which findings would reach those who can revise it? | Test the connection for the same claim and practice (§4.5). For `SafetyEngineering-SE`, establish the parts, `disciplinePartOf` occurrences, couplings, assembly, reidentification, whole characteristic and larger-assembly compatibility (§5.1). |
| **Evidence-lane contrast** | Plant tests can supply validation evidence (LA). A design proof can supply verification evidence (VA). Check that the quantities used by the tests and proof correspond when the argument connects them, and check any tool qualification on which the argument relies. | A proof over kinds can establish a formal consequence. Replications or a meta-analysis can support an empirical claim. If a checker produced a relied-on result, establish its qualification for that check. | A.10 keeps the exact source, currentness, and reliance needed by the use. When an actual named assurance claim is current, B.3 adds only the characteristics and result fields that its argument consumes. Evidence changes no System, Episteme, or Discipline identity and creates no part relation. |

#### C.20:5.1 - Safety engineering as a positive construction

A reader finds a body of safety guidance, a hazard-analysis practice and a practice for learning from incidents. Do they participate in one discipline? To investigate a field, trace a working judgement back to the knowledge it draws on and then trace a finding forward to the practice that can revise that knowledge. Look for a coupling that helps constitute and sustain the field. A list of relevant documents and teams gives places to look.

Suppose `SafetyEngineering-SE` is one exact field candidate. C.2.1 independently identifies `HazardCausalityCanon-v5` as a claim-bearing episteme. A.3.1 independently identifies `HazardAnalysisMethod-v4` and `IncidentLearningMethod-v2` as reusable Methods. Their identities alone leave parthood open.

The field assembly makes these exact contributions current:

- `HazardCausalityCanon-v5` supplies the hazard, causal, and acceptable-argument meanings used by the two Methods;
- `HazardAnalysisMethod-v4` supplies the reusable analysis practice by which those meanings constrain identification and treatment of hazards;
- `IncidentLearningMethod-v2` supplies the reusable practice by which separately governed incident and evaluation results can challenge or refine the canon claims.

The three exact relation occurrences are `disciplinePartOf(HazardCausalityCanon-v5, SafetyEngineering-SE)@I-SE-core-1`, `disciplinePartOf(HazardAnalysisMethod-v4, SafetyEngineering-SE)@I-SE-core-1`, and `disciplinePartOf(IncidentLearningMethod-v2, SafetyEngineering-SE)@I-SE-core-1`. They share the maximal current continuous obtaining interval `I-SE-core-1 = [2024-04-01T09:00Z, open)`: assume that this assembly first came into existence at that instant with these three contributions (§4). None could have been a part of this field earlier.

At the continuation check `2026-07-31T23:59Z`, each contribution remains required, the canon meanings remain connected to method preconditions and result meanings as stated by the exact whole-forming claims, the same candidate and reidentification rule continue, and no cessation boundary has occurred; therefore the right boundary remains open. If the part ceases to qualify under §4.2 and later qualifies again, its interval ends at cessation and a new `disciplinePartOf` occurrence begins on return. The field assembly requires those contributions, and the reidentification rule admits them as current parts.

The A.17 Characteristic `PracticeKnowledgeCouplingReplayability` concerns `SafetyEngineering-SE`. Follow the same claim in both directions within each class of safety work (§4.5). On this local ordinal Scale, `broken` means both directions work together in no class, `partial` in some but not all, `replayable` in all. Require a nonempty set of classes. If the evidence allows more than one rating, keep that uncertainty. No constituent has this whole property alone.

If a current use needs a measured value, C.16 requires the exact measurement subject, method, model, Scale, dated measurement Work, uncertainty, and result episteme; the label alone supplies no reading.

The reidentification rule permits a compatible canon revision or replacement Method only when the field boundary, causal and argument meanings, practice-knowledge feedback, and whole characteristic remain within declared continuity conditions. Removing the feedback route, changing the governing safety concern and field boundary, or replacing the assembly by unrelated document and method lists falls outside the rule.

`Safety Journal`, a standards committee, a university curriculum, a laboratory, a bridge to resilience-engineering terminology, a comparison CG-Spec, and a published discipline card remain separately governed. This example establishes no C.20 part predicate for them, so their parthood remains unresolved. A positive or negative part claim needs the corresponding C.20 grounds.

For A.1's larger-assembly test, suppose `EngineeringFieldAssemblyRule-v3` describes a possible engineering assembly with a place for a safety discipline. Its design and verification practices can use stable hazard constraints and analysis results and return their findings for incident review. Suppose the rule admits any safety discipline that sustains those exchanges with the agreed meanings while retaining its identity. `SafetyEngineering-SE` supplies the constraints and results, accepts the findings through its incident-learning practice and can maintain those connections under its reidentification rule. This establishes a possible fit. The rule episteme alone supplies no such facts and we have not established an actual `disciplinePartOf(SafetyEngineering-SE, Engineering-E)` occurrence.

Consider a verification team that uses incident reports. Its safety argument depends on whether an intervention preceded an incident. Sites that transmit reports in batches have been recording when each report arrived. Trace when the source creates each time stamp through its recording procedure and records. Ask an investigator if that fact remains in doubt and matters. From a receipt time subtract the possible delays to find when the event could have occurred. Allow for clock differences and resolution. Keep pairs of times possible together. If no pair fits, recheck the records, clock offsets and delay bounds before inferring an order. Otherwise the answer is yes if every pair puts the intervention first and no if none does, even if simultaneity remains possible. When the available evidence settles the question, use it directly. If both answers fit the evidence, the earlier case remains unresolved. For future reports, agree which comparisons the two practices need. Could the proposed procedure give investigators the same records for events requiring opposite answers? If so, arrange observations that resolve the difference where possible, or limit the inference. The hazard guidance must tell verification teams which comparisons the records support and how to make them. Use evidence of their work if actual performance is at issue. A verification team can make use of this improvement as an external customer.

A stronger conclusion is possible if a verification discipline actually incorporates the safety field. Suppose its operative assembly requires the safety field to maintain the hazard assumptions used across design comparisons, and its verification findings feed the safety field's incident-learning practice. Establish that the assembly admits the identified safety discipline in that role, that both connections operate in the interval being examined and that the field's continuity rule retains this contribution. Those facts can warrant the particular inclusion under §4.2. A contract for individual reports establishes only the contribution the contract specifies.

A C.13 `Gamma_m.sum` trace may report the candidate, three parts, three part-relation occurrences, whole-forming claims, assembly, reidentification rule, and whole characteristic. Writing or publishing that trace does not construct `SafetyEngineering-SE`.

#### C.20:5.2 - A department, corpus, and method registry are not yet a discipline

`Safety Department A` performs research and teaching Work. Its repository contains standards and papers, and its registry lists analysis Methods. Those facts identify the organization, its research and teaching Work, the standards and papers, and registry membership under their subject patterns. Any publication occurrence additionally needs its own audience-availability basis under E.24.PUB.

They leave the field constituents, `disciplinePartOf` occurrences, practice-knowledge assembly, whole characteristic and reidentification rule unresolved. The discipline classification is therefore unknown on these facts. The recovered collection and work organization may suffice for the current question; do not treat filled card positions as grounds for a positive classification.

#### C.20:5.3 - Cross-field reuse does not create a transdiscipline

A safety-engineering team proposes to reuse one resilience-engineering term. F.17 resolves the two exact `SchemeSenseCell` values, and their semantic-context projections differ. The stated directed `BridgePredicateProfile` applies to those endpoint readings at its stated as-of basis; the current endpoint meanings satisfy its relation-kind-specific semantic condition and Boolean truth condition; and all required dependencies are present. F.9 therefore identifies an obtaining directed Bridge. A separate bounded-use proposition states the direction, mapping rule, tolerated loss, and polarity for this hazard-review use. Review Work may rely on that proposition through A.10, and a comparison may apply A.19.CPM.

The directed correspondence relates the two meanings of the term. To rely on that correspondence in the hazard review, the bounded-use proposition must support this use in the stated direction, and the A.10 reliance check must permit it. If the teams combine their methods to produce this review, the joint result can establish interdisciplinary work. A resilience principle has transdisciplinary reach when the same relation admits warranted interpretations in different disciplines under stated conditions. To show that the safety team used it here, identify which distinction, inference or choice in its hazard review depended on the principle. Evidence from the second discipline may already establish the wider reach. To establish a new discipline, identify the candidate whole and examine all six construction components in section 4.1.

#### C.20:5.4 - Canon revision, same field, and another field

`HazardCausalityCanon-v6` changes claim content and is another C.2.1 episteme. Historical continuation from v5 is tested separately. The same `SafetyEngineering-SE` can continue if its C.20 rule permits that replacement and the required contribution meanings, whole-forming couplings, boundary, and whole characteristic persist. Establish when v6 begins to contribute and when v5 ceases. Their periods as parts can overlap if both are in use as admitted alternatives; a description or evidence window does not decide those intervals.

If the replacement rejects the field's former causal object, changes the practice-knowledge feedback rule, and changes the field boundary beyond permitted continuity, the same-discipline claim fails. The project then tests another candidate and uses B.2 only if a receiving use needs a whole-reidentification conclusion. A new canon edition, renamed department, or republished card alone decides neither branch.

### C.20:6 - Bias-Annotation

These questions expose different ways a field account can acquire unsupported meaning.

| Lens | Question and counter-bias |
| --- | --- |
| **Governance** | Are field names, classification claims, revision rationales, source “steward” or “owner” wording, any separately obtaining kind or assignment, responsibility, authority, ownership, governance, publication Work, and publication availability kept with their subject patterns, or has a name, card, registry, title, or publisher acquired force it does not have? |
| **Architecture** | Are construction, Characteristic/Scale, comparison or aggregation, evidence/assurance, health, publication, and selection still separate branches, or is a CAL/CHR-style record being treated as a discipline constructor? |
| **Onto/Epist** | Are the discipline, domain designation, semantic locality, system, episteme, description, representation, and evidence claim distinct, with each claim returning to an exact EntityOfConcern and ReferenceScheme? |
| **Pragmatic** | Can the current writing or revision use the established findings directly? For recognition, do they cover all six conditions together (§4.1)? What additional work does the intended comparison, assurance, publication or decision call for? |
| **Didactic** | For each distinction made visible by twin labels, the System/Episteme contrast, cards, columns, diagrams or examples, which feature helps identify it? Derive the corresponding claim about parts, relations, kinds, identity or truth from the field facts and the applicable rule without inferring it from the presentation alone. For a claim about actual recognition, check how practitioners used the distinction. |

**Scope.** Every use is bounded by exact field candidates, semantic localities, scopes, editions, and receiving work. There is no context-free or global discipline established by name, popularity, institutional reach, or a shared vocabulary.

| Bias risk | Failure | Counter-move |
| --- | --- | --- |
| **Label realism** | A familiar field name is treated as the whole. | Trace how knowledge guides the work and how findings can lead to revising that knowledge (§4.3). Test all six conditions together, including fit in a possible larger field (§4.1). |
| **Institutionalism** | The largest organization carrying the work is treated as the discipline. | Keep the system, system-role kind and assignment, and Work direct; test parthood separately. |
| **Canon or method monocentrism** | One document set or method family stands for both knowledge and practice. | Require independently identified contributions on both sides and exact coupling claims. |
| **Schema completion** | Five filled positions or heterogeneous fields are treated as grounds for construction. | Use the two-participant direct relation and ordinary whole-forming claims; treat cards as descriptions. |
| **Bridge universalism** | Translation or high congruence merges fields. | Keep Bridge, bounded-use proposition, reliance, comparison, and discipline construction separate. |
| **Metric reification** | Health or maturity value is treated as discipline identity. | Keep C.21 readings and any decision thresholds as evaluations over the exact discipline. |
| **Snapshot extensionalism** | Any changed part creates another discipline, or the same part list guarantees sameness. | Apply the assembly-sensitive reidentification rule. |

### C.20:7 - Conformance Checklist

| ID | Passing condition |
| --- | --- |
| `CC-C20-1` | One exact candidate `U.Entity` and proposed field boundary are named before `U.Discipline` recognition. |
| `CC-C20-2` | Every claimed part is independently identified under its subject pattern; at least one exact knowledge-bearing contribution and one exact reusable-practice contribution are current. |
| `CC-C20-3` | Every `disciplinePartOf` occurrence passes the required-or-currently-realized-alternative predicate and is identified by exact participants plus maximal continuous obtaining interval. |
| `CC-C20-4` | Contribution claims and other whole-forming facts are stated in ordinary domain language and retain their direct predicate, local-claim, or reusable-definition disposition. |
| `CC-C20-5` | The assembly names exact parts, relations, required contributions, alternatives, incompatibilities, boundary, stop conditions, and substitution conditions. A card or trace is not its cause. |
| `CC-C20-6` | The direct reidentification rule says which part, relation, coupling, boundary, and characteristic changes preserve or end the whole. |
| `CC-C20-7` | At least one exact A.17 Characteristic is composition-grounded and not reducible to one constituent, count, label, or external health score; A.18 governs its Scale. C.16 governs the design of a measurement and the interpretation of a measured value when either is required. |
| `CC-C20-8` | Candidate-side interfaces and identity-preservation conditions fit at least one governed possible larger field assembly; an actual larger-discipline part claim still needs its own obtaining occurrence. |
| `CC-C20-9` | Domain names, epistemes, Methods, systems, Work, structures, Bridges, comparisons, publications, evidence, and decisions retain their subject patterns even when the separate C.20 part predicate obtains. |
| `CC-C20-10` | Any selected bounded-model-use structure is optional, independently identified, tied to one named receiving use, and creates no part, holon, subkind, viewpoint count, breadth, or identity. |
| `CC-C20-11` | A breadth claim identifies what it classifies and the criterion used. For joint interdisciplinary work, identify the result that combines the disciplines’ contributions. For a transdisciplinary principle, state the relation and the conditions for interpreting it in each eligible discipline. For use in one field, identify which distinction, inference or choice relied on the principle. A claim about a new discipline must also satisfy section 4.1. Applied, tradition, lineage and school classifications retain their declared criteria. A public U-kind and a discipline part each require their own grounds. |
| `CC-C20-12` | A field, scheme, cell, or plane difference alone creates no F.9 Bridge. A use that relies on an obtaining Bridge separates it from its bounded-use proposition, direction, rule, tolerance, polarity, A.10 reliance or actual named B.3 assurance branch, observed loss when relevant, and actual comparison; a ReferencePlane-only crossing instead cites the applicable plane relation and policy. |
| `CC-C20-13` | Comparison or aggregation retains its exact inputs, Characteristics, Scales, applicable Units, scope and justified operation; measurement and selected G.0/A.19 interfaces retain their own conditions. C.20 defines no comparison result or reliability fold. |
| `CC-C20-14` | A health value, state label, evidence profile, registry row, description edition, publication occurrence, form, or carrier changes no discipline construction fact by itself. |
| `CC-C20-15` | Any C.13 trace names the already grounded candidate, exact parts, direct occurrences, assembly, identity rule, and whole characteristic; `Gamma_m.sum` syntax creates none of them. |
| `CC-C20-16` | Core prose and labels follow E.10 and remain notation- and tool-neutral; a didactic discipline column carries no hidden semantics. |

### C.20:7.1 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| "TDD discipline" or another Method/tradition label already names a discipline. | Treat "Test-Driven" as a tradition, method-family, or other local classification only under its exact criterion and subject. Identify each Method under A.3.1; identify a discipline only by the complete C.20 construction test. |
| “Safety Discipline Owner” or another owner or steward title proves ownership, parthood, responsibility, or decision authority. | Establish what the title is claimed to confer. Use `E.10.ROLE` if the word *role* obscures the claim. Admit the System that actually performs any Work; recover any local system-role kind, classification, or assignment independently; and cite the exact ownership, responsibility, authority, governance, or other direct relation that obtains. If no pattern establishes the stronger relation, return `missing-governor`. |
| "ClinicalSafetyDomain Governance" or another compound domain-governance label supplies a discipline and its comparison policy. | Separate the subject-area or catalogue label, exact governance system-role kind and assignment, direct governance rule, Work, any independently constructed C.20 discipline, and the A.19.CPM/G.0 comparison declaration. The compound label creates none of those objects or facts. |
| "The five card positions are filled, so the discipline exists." | Recover the exact candidate, direct part occurrences, whole-forming claims, assembly, reidentification, characteristic, and larger-assembly compatibility. |
| "The department is the discipline." | Keep the organization as an exact system; apply A.15.1 to any claimed Work and establish any discipline part relation independently. |
| "Every canonical paper and standard is a discipline part." | Identify each episteme and apply the C.20 predicate; citation, canonical status, or publication is insufficient. |
| "Every method used in the field is a part." | Identify the Method under A.3.1 and test whether the current assembly makes its contribution constitutive; registry membership and use alone are insufficient. |
| "The Bridge set assembles a transdiscipline." | Keep each Bridge and its bounded use distinct. For a transdisciplinary claim, show how the same relation or operation applies in each field under the stated criterion (§4.8). To recognise a new discipline, also test its construction (§4.1). |
| "The selected model-use structure is the discipline context." | Keep the optional A.22 Structure attached only to the named use; it is neither whole nor part by selection. |
| "Three viewpoints make the field multidisciplinary." | State a project-local breadth predicate over exact disciplines and contributions; viewpoint or structure count does not establish that classification. |
| "The journal, card, or dashboard carries the discipline." | Separate discipline, description episteme, publication occurrence, form, carrier, and health reading. |
| "A maturity drop created a new discipline edition." | Keep the C.21 result separate and apply the C.20 reidentification rule to actual construction changes. |
| "A later canon edition is the later discipline." | Apply C.2.1 to the canon and C.20 to the field; historical continuation and discipline continuity are separate claims. |

### C.20:8 - Consequences

**Benefits.** The construction account distinguishes constituent replacement from reidentification without freezing a universal canon or Method repertoire. It preserves rival traditions through their explicit contributions and admissible directed uses. When a finding fails to change practice, you can trace where it stopped, who can revise the guidance and what practitioners would need to act on the revision (§4.4). Comparison, selection and publication can use that account and their own characteristic, evidence or authority grounds; they do not supply missing construction facts.

**Costs and trade-offs.** A positive discipline claim needs exact parts, direct relation intervals, whole-forming claims, an assembly, a reidentification rule, one whole characteristic, and a larger-assembly compatibility account. Ordinary use can state these in readable sentences. A comparison adds its comparison basis and lawful operation; a selected CG-Spec adds that interface's declarations. Cross-local use that relies on an obtaining semantic Bridge adds its bounded-use claim and reliance grounds. Trace, publication, health, selector or assurance apparatus is added for the receiving use that needs it.

**Risks avoided.** The pattern prevents a field from being inferred from a label, identity from an institution, parts from publication, breadth from context counts, merger from a Bridge, ontology from a health score, and method or discipline membership from a registry.

### C.20:9 - Rationale

A discipline is durable because a governed practice-and-knowledge assembly can continue through permitted replacement, not because all surrounding artifacts remain fixed. Direct part relations establish which exact entities are constitutive during which intervals. Whole-forming claims explain their contributions and coupling. The assembly and reidentification rule then distinguish continuity from a different field, while the composition-grounded characteristic shows why the candidate is a whole rather than a collection.

Keeping organizations, Work, methods, epistemes, structures, Bridges, comparisons, publications, evidence, and health readings separate lets each object affect the discipline claim through its actual relation, without making it an automatic part or identity discriminator.

This separation keeps every discipline-related claim local to an exact EntityOfConcern and effective ReferenceScheme, comparison admissible only under its current Scale and comparator declarations, and ordinary evidence-bearing reliance explicit under A.10 and any actual named assurance claim explicit under B.3. It also lets plural traditions, obtaining directed Bridges with use-specific tolerated loss and any material observed loss kept visible, typed health readings, and the grounds for verification, validation and correspondence of meanings remain inspectable together.

Scale compliance, B.3's requirement for an applicable domain model and stated assumptions, and Bridge hygiene stay with their subject patterns: C.20 adopts their constraints for a named use but defines no universal field score or reliability fold. Charisma, prestige, institutional reach, or a field name cannot substitute for the required construction, Characteristics, and source evidence.

### C.20:9.1 - SoTA-Echoing

| Source or practice line | Contribution to C.20 | Use boundary |
| --- | --- | --- |
| A.1 and C.13 constructional account | Require exact part occurrences, whole-forming claims, an assembly-sensitive reidentification rule, and one composition-grounded whole characteristic. | A graph, card, constructor expression, shared label, or input set supplies none of these facts by itself. |
| C.21 discipline-health account | Evaluate exact disciplines through separately defined health characteristics, without making those values construction criteria. | A reproducibility, standardization, disruption or diversity value does not identify the discipline or establish one claim's truth. |
| F.17 local senses and F.9 semantic correspondence | Resolve exact local meanings and test the proposed relation. When a use relies on an obtaining Bridge, retain its direction, correspondence rule, use-specific loss tolerance and material observed loss; a plane-only crossing uses its own relation and policy. | Bridge count or congruence alone neither merges disciplines nor establishes a transdisciplinary kind. |

**Currentness and reopen.** Reopen only the affected construction, identity, crossing, or health decision when its direct source interface changes. A newer discipline study can change the local breadth criterion or worked case without weakening the exact-part, direct-relation, assembly, and reidentification boundary.

### C.20:10 - Relations

**Builds on.** A.1 for constructive holon recognition; A.6.REL for relation-occurrence discipline; A.14 and direct part patterns for mereological meaning; C.13 for an optional construction trace; A.17 and A.18 for the composition-grounded Characteristic and Scale, with C.16 for designing a measurement or interpreting its result; E.24.UK for public-kind admission.

**Coordinates with.**

- C.2.1 for canon, standard, classification, description, trace, and result epistemes.
- A.3.1 and B.1.5 for Methods and method composition.
- A.15.1 for dated discipline work.
- A.22 for optional selected structures.
- B.2 for a separately current whole-reidentification question.
- C.3 for project-local breadth and tradition classifications.
- C.22 for selector-facing problem typing and TaskSignature assignment.
- C.23 for evidence used in a MethodFamily admission.
- E.10 for lexical precision.
- F.17/F.18 for local-sense term publication and durable naming.

**Conditional branches.** F.9 for exact Bridges; A.10 for a recoverable evidence account and B.3 for a named assurance claim; C.21 for discipline health; A.19.CPM and G.0 when their comparison and CG-Spec interfaces are used; G.4 for formal acceptance clauses; E.24.PUB for publication; G.5 for selector use of independently grounded discipline or Method claims.

**G.2 source-pack boundary.** When one current G.2 harvest or synthesis informs a discipline account, preserve the anti-monoculture intent by keeping plausible rival lineages and the semantic localities relevant to that named synthesis visible, with an explicit coverage or omission rationale and explicit crossings where needed. C.20 sets no minimum number of Traditions, local frames, cards, contexts, or matrix rows; G.2 alone governs conformance of its pack. A plural or conforming pack, `TraditionPalette`, or `BridgeMatrix` supplies neither a discipline construction nor a part relation.

**Constrains.** A C.13 discipline trace consumes C.20 facts and creates none. C.21 evaluates an already identified discipline.

G.5 may consume an independently identified Method together with exact discipline-relevant construction or classification, Characteristic, and evidence or assurance claims only through its own declared predicate. An ungrounded discipline name supplies none of field belonging, comparison value, evidence strength, selection, or truth.

A registry or family row, selector request, policy, result or shortlist, CG-Spec reference, and EvidenceGraph row can make an actual G.5 use auditable; none lets G.5 infer Method membership, discipline parthood, actual selector application or selection, or claim truth.

A selected structure, Bridge, comparison, publication, evidence graph, health reading, or label never supplies a missing C.20 part occurrence.

### C.20:End
