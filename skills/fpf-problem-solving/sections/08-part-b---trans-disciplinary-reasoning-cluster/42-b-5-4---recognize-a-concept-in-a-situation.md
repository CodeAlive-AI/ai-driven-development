## B.5.4 - Recognize a Concept in a Situation



> **Type:** Method-description pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### B.5.4:1 - Problem frame

**Use this when** you understand a concept's explanation but cannot connect it to an unfamiliar situation. You need to interpret what is happening before you can explain it, construct a model or choose the next observation.

Begin with the question this interpretation should help answer. Identify what you can point to or describe, recover the relations a candidate concept requires, and construct their correspondence in this case. The first useful result is an interpretation with a consequence that guides the next action.

This requires an accessible domain account and enough background to understand it. If the concept is unfamiliar, obtain that explanation first. If the interpretation is settled and only a calculation remains, use the calculation Method.

### B.5.4:2 - Problem

A familiar textbook question supplies cues that an encountered situation may lack. Knowing what polarization means can coexist with being unable to use it while looking at water. Even recognizing the material leaves the surface, directions and relations to be identified.

The missing contribution is the passage from the encountered situation to a usable interpretation. A correct interpretation should make a difference to an explanation, prediction, construction or action.

### B.5.4:3 - Forces

- A concept directs attention toward the relations it requires, while the first description of a situation can obscure them.
- A sketch can expose a correspondence; a premature equation can leave its variables uninterpreted.
- A familiar example helps learning, while changed conditions reveal which relations the learner can recover.
- A useful interpretation depends on domain knowledge, whose acquisition may cost more than the immediate recognition work.

### B.5.4:4 - Solution

1. **Name the question.** Say what the interpretation should enable: reducing glare, explaining a changed reading, arranging compatible activities or choosing an observation. This determines which distinctions matter.
2. **Describe the situation at a useful scale.** Indicate the relevant region, objects, time and conditions. Separate available observations from your proposed explanation. Try another boundary or viewpoint when the first description hides an interaction. If choosing the concept is part of your task, ask what difference in the situation could change the answer. Look in the domain account for a relation that could explain that difference. For example, to decide which tests can run together, ask what prevents simultaneous operation before choosing a representation of conflict. If a concept is given, start from the relation it proposes.
3. **Recover the candidate concept through its relations.** Consult its explanation, examples and conditions. Identify its participants, how they are related, and the consequences relevant to the question. When a live alternative would change the answer, identify a consequence that distinguishes them. Use the domain account to supply knowledge omitted by a short definition.
4. **Construct the correspondence.** Point to what supplies each participant here and explain the relations between them. Use a sketch, gesture, annotated observation or short account. If mathematics helps, connect each variable or mathematical object to its interpretation and identify consequential simplifications.
5. **Derive and examine a consequence.** Work out what should follow in this situation and compare it with relevant available observations or constraints. When an unresolved correspondence or condition can change the needed answer, examine it through a variation, counterexample or feasible trial, or retain it as unresolved. Where competing interpretations support the same sufficient action, keep that bounded answer.
6. **Return to the question.** Give the explanation, construction, action or next observation supported. When a consequence fails, revisit the object boundary, relation, condition, representation or candidate concept that produced it. Identify the missing domain contribution if the available account cannot resolve the question.

An interpreted sketch and a next action can suffice. Record the reasoning when someone will need it. If a later change is in scope, ask which different grounds could produce the same sketch. Keep those whose difference can change the next answer (§5.2). Which choice did the reader make? Given the concept, they may still have identified the participants and derived a consequence. To assess selection, examine an attempt under the permitted assistance (§6). For transfer, look for the choice under the changed conditions.

### B.5.4:5 - Archetypal Grounding

#### B.5.4:5.1 - Glare from water

You want to reduce the reflected glare in a photograph of water using a polarizing filter. What could make the filter transmit less of the light from the bright patch? The filter distinguishes polarization directions. To find the polarization of the reflected light, trace the light reaching the camera back to that patch. The reflection rule uses the incident direction and the orientation of the reflecting surface there. Identify the air–water interface, draw its local normal and use the incoming ray and that normal to locate the incidence plane. Check the direction from the patch to the camera against the reflected ray.

For unpolarized illumination of a smooth dielectric interface at Brewster incidence, reflected light is polarized perpendicular to that plane. To minimize the reflection from that patch, turn the camera filter’s pass axis perpendicular to the reflected polarization. This is the domain relation supplied by [Feynman, I.33, §33-4](https://www.feynmanlectures.caltech.edu/I_33.html#Ch33-S4).

The interpretation tells you what to adjust. Moving the viewpoint changes incidence; ripples change local normals, so a single planar sketch may need several patches. Inspect a changed view and determine whether the proposed adjustment follows.

#### B.5.4:5.2 - Recognize a conflict relation before colouring a graph

A laboratory must place three tests in two simultaneous-run slots. Its operating conditions say that A and B need the same exclusive fixture throughout a run; B and C need the same exclusive power unit; A and C can run together. There are no other constraints in this constructed case.

Represent tests by vertices and a pairwise inability to share a slot by an edge. The operating conditions imply edges AB and BC. The construction in [B.5:5.1][fpf-b5-5-1-ref] produces slots {A,C} and \{B\}; reading the result back means that neither exclusive resource is double-booked.

If A and C also need the same observer throughout and the observer can attend only one test at a time, add AC. The triangle needs three slots.

**Would a second fixture let A and B run together?** Return to the original graph. Yes, if the fixture was their only conflict and both tests can use the new arrangement. Suppose instead an observer has to supervise A and B one at a time. C needs no observer. We would have drawn exactly the same graph. Now the second fixture leaves AB in place.

What must we learn while we can still inspect the laboratory? Each cause is a failed condition for sharing a slot. If any one cause can be removed independently without other effects, mark the edge with its sole cause or “several”. For up to `k` removals in any combination with no other effects, apply [C.29.1 §4.4.2](../09-part-c---kernel-extension-specifications/59-c-29-1---mathematical-result-transfer.md#c291442---how-far-should-i-count-if-results-can-be-withdrawn). At `k + 1` distinct causes mark “survives”. With fewer, keep the complete set. The edge disappears exactly when all its causes go. To distinguish two such sets remove the smaller, or either in a tie.

**Where does the graph fail?** Now let the only constraint be one 5 A supply. Each test draws 2 A. Every pair fits. The empty graph misses the overload when all three run. Keep the currents and the capacity constraint for each slot.

### B.5.4:6 - Bias-Annotation

Answer-bearing demonstrations favour recognition from familiar wording. When independent selection matters, examine what the reader chose before the decisive cue was supplied. Representation familiarity can also encourage premature graph, table or equation use; compare the represented relations with the constraint that changes the answer.

When a teacher, colleague or AI supplies the decisive interpretation, retain that contribution in any account of what the learner performed.

### B.5.4:7 - Conformance Checklist

- The question determines which distinctions matter.
- The interpretation identifies the participants, relations and conditions in the encountered situation.
- A consequence connects the interpretation to an explanation, construction or action.
- When a relevant condition changes, recover what follows from the relation in those changed conditions.
- The domain account, prerequisites and permitted assistance are accessible to the intended reader.
- An independent-recognition claim is supported by an attempt made before the decisive conceptual cue is supplied.

### B.5.4:8 - Common Anti-Patterns and How to Avoid Them

**Definition recitation.** Return to what supplies the definition's participants and relations in this case, then derive a consequence.

**Representation chosen before the constraint.** Compare what the representation preserves with what the use needs. In the laboratory case, pairwise compatibility leaves aggregate current to be handled separately.

**A demonstrated answer credited as independent recognition.** Use the demonstration for learning. For assessment, recover the choice the reader made under the conditions of the claimed work.

### B.5.4:9 - Consequences

The practitioner obtains an interpretation they can use and revise. A calculation receives identified quantities, a model receives interpretable elements and further inquiry receives a next question. The cost is constructing and examining the correspondence.

### B.5.4:10 - Rationale

Following a consequence connects interpretation to action. Reversing that passage after a failed consequence makes the interpretation correctable. A sketch and an equation can expose different constraints.

### B.5.4:11 - SoTA-Echoing

In [B.5:4.1.1][fpf-b5-4-1-1-ref] the engineer decides which tests and resources must remain distinguishable and proposes their connection. That route can solve §5.2. A sketch of exclusive conflicts gives {A,C} and \{B\}. Checking for omitted interactions can expose the shared current limit.

Here the reader gets stuck at “propose their connection” but understands a candidate concept. Steps 3–4 work back from its relation. Which tests cannot share a slot? Fill the two places with A and B and find what prevents sharing. Repeat for B and C and check A with C. This recovers the reason for each edge before colouring. With the 5 A supply, check what the empty graph permits. Each pair fits. Can we run all three? They draw 6 A.

This takes extra work for each participant in the relation, using the same data. With the correspondence in hand, return to the calculation. When no usable relation has been selected, B.5 retains the wider search. Comparative learning speed and transfer remain empirical questions.

[Sirnoorkar, Bergeron and Laverty (2023), §III](https://journals.aps.org/prper/pdf/10.1103/PhysRevPhysEducRes.19.010118) supplies the target-to-representation, internal-reasoning and interpretation-back account used in steps 4–6. Its discussion of problem assessment, model construction and interpretation makes the broader modeling route an alternative. The adaptation here unfolds the target-to-representation work from the relations in an understood concept.

The cited account's empirical basis is two physics problem-solving cases; the scheduling comparison above is a constructed comparison of the instructions.

[Kashyap and Singh (2026), §II and case B](https://journals.aps.org/prper/abstract/10.1103/j6lc-c5q8) shows redrawing alongside spatial reinterpretation and continuing grounding errors in electrostatics problem solving. Adapt that contribution in step 2 and :5.1: change a viewpoint when it can reveal a needed relation, then check the relation's physical conditions.

If a reader still cannot fill a decisive relation, obtain the missing explanation. Prefer the broader route when it supplies the correspondence with less effort. The optics law comes from Feynman. The laboratory consequences follow from the stated operating conditions.

### B.5.4:12 - Relations

- C.3 supplies kind recovery, classification applicability and judgment when a classification question arises.
- C.29 helps select and interpret a mathematical representation, including its preserved and lost structure.
- B.5 connects the interpreted question to construction, inference, observation and a useful continuation.
- A.7.1 supplies consequence-guided ontological repair when a working claim gives a defeated engineering result.

[fpf-b5-5-1-ref]: 23-b-5---choose-the-next-reasoning-contribution.md#b551---a-counterexample-becomes-a-constructive-mathematical-question
[fpf-b5-4-1-1-ref]: 23-b-5---choose-the-next-reasoning-contribution.md#b5411---propose-a-first-model

### B.5.4:End
