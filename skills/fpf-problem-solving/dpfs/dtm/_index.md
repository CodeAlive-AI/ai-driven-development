# Defense and Transmission Modeling DPF

**DocID:** `DTM` within **FPF Library**.

A pattern language for explaining how practices continue and spread, how they help or impair work, and how protective action changes those outcomes.

- **Version:** 23 September 2026
- **Edition:** 1
- **Status:** Stable
- **Publication:** [FPF Library — Defense and Transmission Modeling](_index.md)

Original framework text: © 2026 Anatoly Levenchuk, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party material retains its own terms.

# Table of Contents

## Public units

| Unit | What it helps you do |
| --- | --- |
| [Defense and Transmission Modeling DPF Readme](_index.md#defense-and-transmission-modeling-dpf-readme) | Choose a direct entry or retain a longer cross-pattern inquiry. |
| [Defense and Transmission Modeling DPF Architectural Reference](_index.md#defense-and-transmission-modeling-dpf-architectural-reference) | Understand the language, its connected use, assumptions and external contributions. |
| [DTM.Reference:1](01-dtm-reference-1---the-working-problem-and-field.md) | The working problem and field |
| [DTM.Reference:2](02-dtm-reference-2---how-the-language-holds-the-problem-togethe.md) | How the language holds the problem together |
| [DTM.Reference:3](03-dtm-reference-3---a-connected-worked-inquiry.md) | A connected worked inquiry |
| [DTM.Reference:4](04-dtm-reference-4---which-operations-belong-to-the-work-being.md) | Which operations belong to the work being protected? |
| [DTM.Reference:5](05-dtm-reference-5---what-counts-as-a-useful-result.md) | What counts as a useful result |
| [DTM.Reference:6](06-dtm-reference-6---rationale-synthesis-and-alternatives.md) | Rationale, synthesis and alternatives |
| [DTM.Reference:7](07-dtm-reference-7---external-methods-and-publication-use.md) | External methods and publication use |

## Part I — Dependence, transmission and continuation

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [DTM.1 - Distinguish Dependence, Cooperation and Parasitic Use](09-dtm-1---distinguish-dependence-cooperation-and-parasitic-use.md) | Stable | useful dependence; who benefits; whose harm; copied description versus method | FPF A.6.P.RI, C.36, D.3/D.4 |
| 2 | [DTM.2 - Build a Transmission Law from Exposure and Uptake](10-dtm-2---build-a-transmission-law-from-exposure-and-uptake.md) | Stable | contact is not adoption; reinforcement; reconstruction; source and recipient | DTM.1; MMP.7/.11 |
| 3 | [DTM.3 - Couple Change Within Carriers to Spread Between Them](11-dtm-3---couple-change-within-carriers-to-spread-between-them.md) | Stable | learning changes spread; partner composition; mean hides differences | DTM.2; MMP.18 |
| 4 | [DTM.4 - Find Conditions for Variant Invasion, Persistence and Return](12-dtm-4---find-conditions-for-variant-invasion-persistence-and.md) | Stable | threshold; persistence; return after intervention; initial conditions | DTM.2/.3; mathematical analysis |

## Part II — Competition, coexistence and diversion

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 5 | [DTM.5 - Separate Selection Within and Among Collectives](13-dtm-5---separate-selection-within-and-among-collectives.md) | Stable | within-group gain; aggregate change; counted unit; differential continuation | DTM.1/.2; MMP.16 |
| 6 | [DTM.6 - Model Competition and Facilitation between Variants](14-dtm-6---model-competition-and-facilitation-between-variants.md) | Stable | shared capacity; compatibility; joint adoption and continued use after help ends (§4.3); facilitation; indirect release; long-run effects from different initial allocations (§4.4) | DTM.1/.2; MMP.11/.16 |
| 7 | [DTM.7 - Locate Diversion of a Shared Control or Cooperation Mechanism](15-dtm-7---locate-diversion-of-a-shared-control-or-cooperation.md) | Stable | proxy versus result; access and support; unintentional diversion | DTM.1/.2; FPF C.30.LCA; MMP.16 |

## Part III — Protective action and its consequences

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 8 | [DTM.8 - Compare Protective Actions against Continuing or Spreading Activity by Target and Remaining Effects](16-dtm-8---compare-protective-actions-against-continuing-or-spr.md) | Stable | contact; established activity; consequence; restoration; feasible protection | DTM.1–3; FPF C.32.MWA |
| 9 | [DTM.9 - Model Damage and Feedback from Protective Responses to Continuing or Spreading Activity](17-dtm-9---model-damage-and-feedback-from-protective-responses.md) | Stable | costly response; memory; differential sensitivity; protection backfires | DTM.3/.4/.6/.8; MMP.9 for reduction, MMP.18 for coupling; FPF C.30.LCA |

## Links from earlier editions

### “DTM.7:4.5 - Design the smallest consequential correction”

[DTM.7:4.5 - Find where a correction would change the result](15-dtm-7---locate-diversion-of-a-shared-control-or-cooperation.md#dtm745---find-where-a-correction-would-change-the-result).

# Defense and Transmission Modeling DPF Readme

## Practical entries

These are selected examples. Bring the work, question and observed difficulty you actually have. If none fits, use the Table of Contents and the direct patterns.

Start with what you need to do with the answer. You might need to explain why an existing practice continues, recommend a change that protects a useful contribution, or establish what the participants actually did. Identify which choices remain yours and what result another participant is to supply. If you use an assistant, describe the work in your own terms. Trace the proposed explanation to the effects on the work and the grounds for them. For a count, check which event each entry represents. Mark any relation the assistant has proposed for you to check. A short causal argument can settle a question. Use a quantitative model when its assumptions and distinctions support the required conclusion.

### DEPENDENCE — A useful service is being called a parasite

- **Situation:** Your work depends on an external contribution, and that dependence is being treated as proof of harm.
- **Question:** What changes for the participants while support is available, if it disappears, and under an available substitute?
- **First useful result or blocker:** A comparison that separates current usefulness, interruption exposure and replaceability, or an identified unknown that changes the decision.
- **Start with:** [DTM.1](09-dtm-1---distinguish-dependence-cooperation-and-parasitic-use.md).
- **Stop or return:** Stop if that account settles the question about dependence or the choice at hand. Study spread only when continued uptake or changing dependence remains material.

### Practical-Use Cards

These examples retain longer inquiries across several methods. The repeated wording helps keep their intermediate results and returns together; each pattern supplies the operation itself.

#### INNOVATION — A useful change meets protection

- **Situation:** A proposed practice appears useful, but existing checks or exchange conditions restrict its use.
- **Question:** Which restriction protects needed work, and which change could preserve that work while allowing the useful contribution?
- **First useful result or blocker:** An account of the restriction and the work it protects. For a commission to design a change, a way to retain that work while enabling the proposed contribution, or the unresolved condition that prevents such a design.
- **Mantra:** Trace what the check protects. Try supplying that result another way. Compare who could adopt the change, what they could still do and what it would cost. Distinguish the predicted effects from what actually continued.
- **Start with:** DTM.1 for the work and consequences. Use DTM.2 or DTM.3 when use or a capability to use the practice matters, DTM.6 for interaction, DTM.8 or DTM.9 for protection and DTM.4 for persistence. Follow the dependency that still affects the commission.
- **Stop or return:** An absent capability is not resistance. Return to the subject learning or engineering method; stop the harmful-variant branch if the alleged harm is ruled out. For uncertain consequences compare conditional accounts (DTM.1 §4.4).

#### DIVERSION — A spreading procedure undermines the work

- **Situation:** A frequently reused procedure receives continuing support while its recipients report worse results.
- **Question:** Does support favor a misleading signal, do selection conditions favor the variant, or is another mechanism responsible?
- **First useful result or blocker:** A causal account that distinguishes the explanations relevant to this report, or the distinction that available evidence cannot settle. If a response is also commissioned, compare changes that address the supported cause.
- **Mantra:** Establish the consequence; trace support and continuation; distinguish diversion from selection; compare response targets; check what persists or changes afterward.
- **Start with:** DTM.1 → DTM.7 or DTM.5; use DTM.6/.3 for consequential interactions and spread, DTM.8/.9 for response, and DTM.4 for return.
- **Stop or return:** Retain competing explanations if the observation does not distinguish them. A protection proposal needs the actual means and authority to perform it.

#### RECOVERY — Restore a capability without restoring everything

- **Situation:** Removing a harmful arrangement also removes a contribution on which useful work depended.
- **Question:** How can the needed function be recovered and sustained through another tool, method or division of work?
- **First useful result or blocker:** A feasible replacement contribution, its acquisition need and the conditions for its continued use.
- **Mantra:** Follow the work until it needs the lost contribution. Try supplying it from another source or changing how the next step is done. Check access and time through the changeover. To establish recovery, trace what the work actually obtained under the new conditions.
- **Start with:** DTM.8 with FPF C.36.RP; DTM.2/.3 connect acquisition and transmission, and DTM.4/.6 test continuation under the changed arrangement.
- **Stop or return:** A feasible design can complete an order for a replacement arrangement. To establish actual recovery, trace the contribution through the work that depended on it. Records of ordinary work can settle that question. Arrange a further trial when the existing evidence leaves a consequential uncertainty or the trial itself was commissioned.

---

## Files of this publication

Generated by the skill's splitter: one file per section, in reading order.


### Defense and Transmission Modeling DPF Architectural Reference

- [DTM.Reference:1 - The working problem and field](01-dtm-reference-1---the-working-problem-and-field.md) (12 lines)
- [DTM.Reference:2 - How the language holds the problem together](02-dtm-reference-2---how-the-language-holds-the-problem-togethe.md) (14 lines)
- [DTM.Reference:3 - A connected worked inquiry](03-dtm-reference-3---a-connected-worked-inquiry.md) (16 lines)
- [DTM.Reference:4 - Which operations belong to the work being protected?](04-dtm-reference-4---which-operations-belong-to-the-work-being.md) (19 lines)
- [DTM.Reference:5 - What counts as a useful result](05-dtm-reference-5---what-counts-as-a-useful-result.md) (19 lines)
- [DTM.Reference:6 - Rationale, synthesis and alternatives](06-dtm-reference-6---rationale-synthesis-and-alternatives.md) (23 lines)
- [DTM.Reference:7 - External methods and publication use](07-dtm-reference-7---external-methods-and-publication-use.md) (20 lines)
- [DTM.Reference:End](08-dtm-reference-end.md) (2 lines)

### Part I — Dependence, transmission and continuation

- [DTM.1 - Distinguish Dependence, Cooperation and Parasitic Use](09-dtm-1---distinguish-dependence-cooperation-and-parasitic-use.md) (165 lines)
- [DTM.2 - Build a Transmission Law from Exposure and Uptake](10-dtm-2---build-a-transmission-law-from-exposure-and-uptake.md) (188 lines)
- [DTM.3 - Couple Change Within Carriers to Spread Between Them](11-dtm-3---couple-change-within-carriers-to-spread-between-them.md) (180 lines)
- [DTM.4 - Find Conditions for Variant Invasion, Persistence and Return](12-dtm-4---find-conditions-for-variant-invasion-persistence-and.md) (185 lines)

### Part II — Competition, coexistence and diversion

- [DTM.5 - Separate Selection Within and Among Collectives](13-dtm-5---separate-selection-within-and-among-collectives.md) (198 lines)
- [DTM.6 - Model Competition and Facilitation between Variants](14-dtm-6---model-competition-and-facilitation-between-variants.md) (218 lines)
- [DTM.7 - Locate Diversion of a Shared Control or Cooperation Mechanism](15-dtm-7---locate-diversion-of-a-shared-control-or-cooperation.md) (181 lines)

### Part III — Protective action and its consequences

- [DTM.8 - Compare Protective Actions against Continuing or Spreading Activity by Target and Remaining Effects](16-dtm-8---compare-protective-actions-against-continuing-or-spr.md) (179 lines)
- [DTM.9 - Model Damage and Feedback from Protective Responses to Continuing or Spreading Activity](17-dtm-9---model-damage-and-feedback-from-protective-responses.md) (224 lines)
