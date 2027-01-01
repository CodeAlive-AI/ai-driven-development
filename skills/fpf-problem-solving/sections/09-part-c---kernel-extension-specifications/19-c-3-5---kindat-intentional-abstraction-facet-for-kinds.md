## C.3.5 - KindAT — Intentional Abstraction Facet for Kinds (K0…K3)

> **Use.** `KindAT` is an informative planning facet on one local `U.Kind`. Its anchors—K0 Instance, K1 Behavioral Pattern, K2 Formal Kind/Class, and K3 Up-to-Iso—describe how the kind is intended to be treated. They guide planning and catalog search; they supply no classification or assurance result.

**Normativity:** Informative for anchors, heuristics, examples, and guidance; normative only for the usage rules that prohibit guard/composition use and constrain placement.

> **Status:** Stable

**Audience:** engineering managers, architects, editors, and assurance leads.

**Depends on.**

- **C.3/C.3.1:** kind identity by candidate domain and membership distinction, obtaining `U.SubkindOf` relations, and kind continuity.
- **C.3.2:** the separate `KindSignature` declaration episteme, four-input classification judgment, and optional pinned-edition extension representation.
- **C.3.3:** the obtaining `KindBridge` relation and its separate bridge-assertion episteme carrying loss, evidence, admitted use, and any `CL^k` required by the consumed assurance or calibration account.
- **C.3.4:** the `KindUseAdaptationDeclaration` episteme and `KindUseAdaptationJudgment`.
- **A.2.6, C.2.2, and C.2.3:** Claim/Work scope, F–G–R, and formality assessed on the episteme that owns the expression.

### C.3.5:1 - Purpose

Teams need a quick answer to a planning question: is this local kind intended as a curated instance-like cohort, a behavioral pattern, a formal invariant-bearing kind, or a kind considered up to structural equivalence? The answer can guide where declaration rigor and assurance effort are likely to pay off. An ordinary description of those planning needs is sufficient when a shared tag adds no useful distinction. If a structural match must survive further edits, check what the recipient can still choose (§3.4).

**K0–K3 describe the intended treatment of a kind.** For L0–L4, compare what the models let you conclude about a fixed question under a shared interpretation ([B.5.MR §4.3](../08-part-b---trans-disciplinary-reasoning-cluster/33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr43---read-the-levels-of-model-abstraction-and-refinement)). A consistent revision that retains all earlier constraints and excludes a previously admissible answer narrows the possible answers. The same kind with the same K tag may occur in both models. When the test changes, check which answers it admits and excludes in both directions. To establish strict refinement, show that the revised model has a completion, that every completion under the shared interpretation satisfies the earlier constraints and that at least one earlier answer is now excluded (§9, K0). Use C.2.3 to assess what the notation lets the user express or compute.

### C.3.5:2 - Orthogonality and rationale

- **G** says where a claim or Work use applies.
- a **local kind** supplies a membership distinction. An admissible candidate can receive `true`, `false` or `unknown`. An extension lists confirmed members under the selected declaration and slice.
- a **KindSignature declaration episteme** states the reusable criterion; assess its formality under C.2.3 when the receiving use needs that assessment.
- **R** says how well a receiving claim or use is supported.
- **KindAT** is only a catalog and planning tag on the local kind.

### C.3.5:3 - Anchors K0…K3 (informative)

#### C.3.5:3.1 - K0 — Instance-level

**Intent.** The local kind is used for named exemplars or a curated cohort.

**Cues.** The reusable criterion, when one is needed, relies mainly on direct identity features or an enumerated bounded candidate domain.

**Non-example.** A stable invariant-bearing distinction belongs nearer K2 even if few candidates are currently known.

**Planning.** Prefer slice-bound judgments and assurance over the current candidate domain. When reuse depends on matching named candidates, make that correspondence explicit. Any KindBridge assessment follows the actual distinct-kind correspondence and its preservation evidence.

#### C.3.5:3.2 - K1 — Behavioral pattern

**Intent.** The local kind is recognized through repeatable behavior or role-like performance rather than a mature formal invariant set.

**Cues.** A `KindSignature` may use controlled prose, behavioral obligations, or executable acceptance predicates.

**Non-example.** If the planned work depends on explicit conditions that every member must meet and on the relation to narrower or broader kinds, consult K2 as well. An executable test of behaviour alone can still serve K1.

**Planning.** Make the signature criterion evaluable. Identify what must still hold under the admitted variations in behaviour and check it across those variations. When action depends on incomplete information, vary what could already have happened by the time the performer has to act while keeping the available information the same (§9, K1). For a bridge that compares behavioral distinctions, its assertion states the demonstrated preservation and loss.

#### C.3.5:3.3 - K2 — Formal kind/class

**Intent.** The local kind has explicit invariants, relations, and a reviewed position in a local kind order.

**Cues.** A reusable `KindSignature` declaration episteme pins predicate-like criteria, dependencies, and reference scheme; judgments are replayable under editions.

**Non-example.** An informal cohort or role cue does not become K2 merely because it is stored in a schema.

**Planning.** Develop the expression properties the receiving use needs under C.2.3; plan assurance across relevant subkinds and boundary cases. For each added invariant, ask whether it could fail even when the broader criterion holds. If it concerns intermediate states, check the allowed sequences, including those with the same final result (§9, K2). KindBridge assertions may support medium or high `CL^k` only from demonstrated signature/order preservation.

#### C.3.5:3.4 - K3 — Up-to-Iso

**Intent.** The kind's governed criterion is invariant under a declared isomorphism or equivalence notion.

**Cues.** Structural equivalence, rather than individual identity, is load-bearing in the signature and receiving use.

**Non-example.** A class whose candidate identity matters beyond the declared structure is not K3.

**Planning.** Start with the membership rule and the job for which one representative will stand in for another. What must the recipient inspect or be able to change? Identify the parts, connections and designated positions this work depends on (§9). State which of these the correspondence must match. Show the correspondence and establish that the recipient accepts it for this use. Does the membership verdict survive the substitution? If the use also depends on particular conditions of the criterion, check each of those separately. A changed condition can leave the verdict intact. High `CL^k` requires grounds that the obtaining bridge preserves the relevant equivalence structure.

**Will the recipient keep working on the result?** Recover the permitted operations on each representative. Include which parts the agent can select and change. Match each permitted choice to one that leaves corresponding results **with the rights and means for the next choice**. Can the agent identify and carry out a matching choice with the information available then? Before cases can be distinguished, one choice must work across them. If every step preserves the correspondence on these terms, repeat the match to carry across any finite sequence. For interchangeability check both directions on the same corresponding pairs. If a match fails, identify the property or permission on which it turned. Require that too in choosing a representative, restore the option separately or limit what the substitution promises. A fixed goal may still be reachable. For the case where the agent chooses the operation but cannot select its result, see [C.40 §4.12.1](122-c-40---develop-branching-search-from-reusable-material.md#c404121---which-parents-can-replace-one-another).

### C.3.5:4 - Manager heuristics (informative)

| Decision area | K0 | K1 | K2 | K3 |
| --- | --- | --- | --- | --- |
| declaration work | identity/cohort criterion when reuse needs it | behavioral acceptance criterion | explicit invariant-bearing signature | equivalence-invariant signature |
| assurance work | candidates and slices | behavioral diversity | subkind and boundary coverage | equivalence for the intended use, including any freedom to make further changes (§3.4) |
| bridge expectation | instance correspondence | pattern correspondence | kind/order correspondence | equivalence-preserving correspondence |
| refactoring cue | identify a stable kind only when a reusable criterion appears | crystallize a stable criterion when warranted | maintain order and signature continuity explicitly | keep the equivalence notion explicit |

These are planning cues, not default F values, R values, classification results, or `CL^k` assessments.

### C.3.5:5 - Misuse and antidotes (informative)

- **“Higher KindAT means wider G.”** Only the scope governor changes G.
- **“Gate on KindAT.”** Use the classification, scope, evidence, and policy predicates required by the receiving guard.
- **“Depth in `U.SubkindOf` determines KindAT.”** The facet concerns intentional stance, not graph depth.
- **“KindAT belongs on the claim or signature.”** The tag is on the local kind; a catalog may represent that assignment.
- **“A reused kind-use adaptation declaration has been promoted automatically.”** If the distinction is conceptual and stable, separately identify a local kind and establish any obtaining `U.SubkindOf` relation under C.3.1.
- **“KindAT rates quality.”** Formality belongs to the relevant episteme; assurance concerns a target claim and a named receiving use under B.3.

### C.3.5:6 - Usage rules (normative)

**AT-01 (Facet, not Characteristic).** KindAT SHALL be treated as the informative catalog and planning facet defined here. It has no algebra or threshold and MUST NOT appear in guard predicates or composition math.

**AT-02 (Placement).** If recorded, KindAT SHALL characterize one local `U.Kind` under an effective reference scheme. A catalog row may represent that assignment. KindAT MUST NOT be attached to a claim, capability, `KindSignature` episteme, candidate, judgment, or extension as a substitute for its own governor.

**AT-03 (No F–G–R effect).** Editors SHALL NOT imply that a higher KindAT widens G, raises the signature episteme's F, increases R, or changes a classification value. Any such sentence MUST name the declaration, scope, evidence, or receiving-use change.

**AT-04 (Bridge neutrality).** Editors assign KindAT from the kind's intentional stance. The bridge-assertion episteme may record an informative anchor comparison, but `CL^k` remains a separate assessment of the admitted bridge use from demonstrated signature/order preservation and loss.

**AT-05 (Catalog representation).** When KindAT is represented in a catalog, the catalog SHOULD identify the local kind and effective reference scheme. If the catalog also uses a signature, subkind relation, kind-use adaptation, bridge or extension, it SHOULD reference the corresponding declaration edition, relation or representation separately. Absence of a tag means “not set”, not K0.

### C.3.5:7 - Authoring and review guidance (informative)

#### C.3.5:7.1 - Fast rubric

- K0 fits when the planned work depends on the identities of named instances or on a curated roster (§3.1). A few examples can also illustrate a kind defined by an invariant.
- Behavioral obligations with few stable global invariants suggest K1.
- Explicit invariant-bearing criteria and a reviewed local order suggest K2.
- An explicit, load-bearing equivalence notion suggests K3.

#### C.3.5:7.2 - Review questions

1. Is the tagged object the local kind rather than its signature, card, candidate, claim, or extension?
2. Does the anchor describe the kind's intentional stance rather than the current number of candidates?
3. Are proposed F and R changes stated as planning decisions over their owners rather than effects of KindAT?
4. Does a stable distinction expressed in an adaptation declaration require a separately identified kind and independently obtaining subkind relation?
5. When cross-context use relies on a KindBridge, does it recover the occurrence and separate bridge assertion instead of inferring congruence from the tag?

### C.3.5:8 - Integration notes (informative)

- **C.3.1/C.3.2.** KindAT may guide work on the signature declaration and assurance plan; it changes neither kind continuity nor the four-input judgment.
- **C.3.3.** KindAT may suggest what preservation evidence to seek. The bridge assertion carries loss, evidence, admitted use, and any `CL^k` required by the consumed assurance or calibration account.
- **C.3.4.** Repeated adaptation-declaration use is a review cue only. A new local kind and any `U.SubkindOf` relation are established independently.
- **A.2.6.** Scope remains G on the claim or Work use. KindAT never supplies coverage.
- **C.2.3.** The relevant declaration or claim episteme owns F. KindAT can motivate investment but cannot assign the value.

### C.3.5:9 - Worked mini-examples (informative)

- **K0.** `Account_US_GAAP_2025_Q1_Cohort`: suppose the approved quarter roster defines this cohort. Check the account identifier against that edition of the roster. Counting the confirmed entries answers a separate question. An executable test can speed up this lookup. Check both inclusions against the roster, including accounts the test must exclude. Now ask which cohort accounts may be used. Suppose all were eligible and a new rule restricts use to some but not all of them. The permitted choices have narrowed while the cohort remains the same (§1).
- **K1.** `RetrySafeRequest`: the declared criterion permits repeating a request after a lost reply without duplicating its intended effect. Check that property for the admitted failures, including a reply lost after the first execution completed.
- **K2.** `Account`: suppose a local rule requires the closing balance to equal the opening balance plus the signed entries for the period. For an account that must also stay nonnegative after every entry, test both rules. Start with 20. Withdraw 30 and deposit 40. The account closes at 30 but dips to −10. Reversing those entries gives the same closing balance and the account stays nonnegative. Use the signature edition and period that apply to each account. Check other relevant subkinds under their own rules.
- **K3.** Treat two simple undirected graphs alike for this use if a one-to-one pairing of all vertices preserves adjacency both ways. A four-vertex path and a triangle with an isolated vertex both have three edges, yet no such pairing exists. The isolated vertex would need a partner with no neighbours, and every vertex of the path has one or more. A distinct-kind correspondence still needs its own grounds under C.3.3.

**Now change the use.** A builder can attach one new leaf only at a designated vertex. Two four-vertex paths still match as plain graphs. If the designated vertex is an end on one and internal on the other, only the first can grow into a five-vertex path in one step. Ask the supplier to identify the attachment point and match that too. If any vertex is available on both paths, the original pairing carries every choice across. [C.40 §4.12.1](122-c-40---develop-branching-search-from-reusable-material.md#c404121---which-parents-can-replace-one-another) shows when one representative can support further changes.

### C.3.5:10 - Conformance checklist (normative)

| ID | Requirement |
| --- | --- |
| **AT-01** | KindAT is a facet with no algebra or threshold and appears in no guard or composition rule. |
| **AT-02** | The tag designates one local kind; catalogs only represent that assignment and its references. |
| **AT-03** | No text makes KindAT change F, G, R, classification truth, or extension contents. |
| **AT-04** | KindBridge relation, bridge assertion, `CL^k`, and KindAT remain separate. |
| **AT-05** | When a catalogue gives a tag it should identify the kind and reference scheme and separately reference any related objects it uses. |

### C.3.5:End
