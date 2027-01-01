## B.5.4 - Recognize a Concept in a Situation



> **Type:** Method-description pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### B.5.4:1 - Problem frame

**Use this when** you understand a concept but cannot yet find its participants and relations in a situation, or need to choose among familiar concepts.

Begin with the question this interpretation should help answer. Identify what you can point to or describe, recover the relations a candidate concept requires, and construct their correspondence in this case. What does that interpretation let you explain, predict or do?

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
2. **Describe the situation at a useful scale.** Indicate the relevant region, objects, time and conditions. Separate available observations from your proposed explanation. If your description leaves an interaction unexplained, try another boundary or viewpoint. When choosing a concept, trace what reaches the place where you observed the effect or what must come together to do the work. Try varying a condition you encounter, keeping the others fixed where possible. Which difference could change the answer? Look in the domain account for a relation that could explain that difference. For the choice between pairwise and joint restrictions see §5.2. If a concept is given, start from the relation it proposes.
3. **Recover the candidate concept through its relations.** Consult its explanation, examples and conditions. Identify its participants, how they are related, and the consequences relevant to the question. When a live alternative would change the answer, identify a consequence that distinguishes them. Use the domain account to supply knowledge omitted by a short definition.
4. **Construct the correspondence.** For each place in the relation ask what could fill it. Trace the interaction that would make the relation hold here. What could you observe at either end? What does the proposed representation permit? Try to construct a permitted arrangement that violates an actual condition and a feasible arrangement it would exclude. Use the distinction to revise the correspondence. A sketch, gesture or annotated observation can help. Connect each mathematical object to its interpretation.

   **When are pairwise conflicts enough?** Take a finite list of activities. Suppose each can run alone and removing activities from a feasible group leaves it feasible. Then a group containing an incompatible pair cannot run. For the converse, can every infeasible group be shown to contain such a pair? To isolate one obstruction, remove members one at a time while the conflict remains. If a minimal conflict needs three or more members, each pair fits and a graph of forbidden pairs alone loses that restriction. Retain the condition on the group. Pairwise checking suffices if every minimal conflict is a pair.
5. **Derive and examine a consequence.** Work out what should follow in this situation and compare it with relevant available observations or constraints. When an unresolved correspondence or condition can change the needed answer, examine it through a variation, counterexample or feasible trial, or retain it as unresolved. Where competing interpretations support the same sufficient action, keep that bounded answer.
6. **Return to the question.** Give the explanation, construction, action or next observation supported. When a consequence fails, revisit the object boundary, relation, condition, representation or candidate concept that produced it. Identify the missing domain contribution if the available account cannot resolve the question.

If the interpretation settles the question, you can stop there. For later revision, find different grounds for the same relation. Which permitted change would remove it under one account and leave it under another? Retain what distinguishes those grounds. If the relation holds exactly while at least one of its causes remains and up to `k` named causes can be removed together with no other effects, keep the set of causes up to size `k`. Above that size the relation survives every allowed removal. For two distinct sets of size at most `k`, removing the smaller set, or either in a tie, distinguishes them ([C.29.1 §4.4.2](../09-part-c---kernel-extension-specifications/61-c-29-1---mathematical-result-transfer.md#c291442---how-far-should-i-count-if-results-can-be-withdrawn)). This assumes all those removals are available.

Which choices are left to the reader? Trace what the task and the help already supply. Naming the concept can leave the reader to find the participants and derive a consequence. To establish what the reader actually selected, look for their work under the permitted assistance before the decisive cue (§6). For a claim of transfer, look for the choice under the changed conditions. If the evidence is missing and present ability matters, another attempt can show what they do now.

### B.5.4:5 - Archetypal Grounding

#### B.5.4:5.1 - Glare from water

You want to reduce the reflected glare in a photograph of water using a polarizing filter. What could make the filter transmit less of the light from the bright patch? The filter distinguishes polarization directions. To find the polarization of the reflected light, trace the light reaching the camera back to that patch. The reflection rule uses the incident direction and the orientation of the reflecting surface there. Identify the air–water interface and draw its local normal. At normal incidence the ray lies along the normal and gives no unique plane for orienting the filter. At oblique incidence, the incident ray and the normal determine the plane of incidence. For specular reflection in this case, if the incident ray is unknown, use the normal and the line from the patch to the camera to find that plane. For that reflection, look for the light source on the opposite side of the normal at the same angle to it. If you can locate the source independently, check whether light from it would reflect toward the camera at that patch. Otherwise keep the source direction as a prediction.

For unpolarized illumination of a smooth dielectric interface at Brewster incidence, reflected light is polarized perpendicular to that plane. To minimize the reflection from that patch, turn the camera filter’s pass axis perpendicular to the reflected polarization. If the axis is unmarked, hold the view and exposure fixed and rotate the filter to seek the least glare from that patch under steady illumination. For the polarization of the reflected light see [Feynman, I.33, §33-4](https://www.feynmanlectures.caltech.edu/I_33.html#Ch33-S4).

The interpretation tells you what to adjust. A changed viewing direction can change the angle of incidence. Ripples change local normals, so a single planar sketch may need several patches. Inspect a changed view and determine whether the proposed adjustment follows.

#### B.5.4:5.2 - Recognize a conflict relation before colouring a graph

A laboratory must place three tests in two simultaneous-run slots. Its operating conditions say that A and B need the same exclusive fixture throughout a run; B and C need the same exclusive power unit; A and C can run together. There are no other constraints in this constructed case.

Represent tests by vertices and a pairwise inability to share a slot by an edge. The operating conditions imply edges AB and BC. The construction in [B.5:5.1][fpf-b5-5-1-ref] produces slots {A,C} and \{B\}; reading the result back means that neither exclusive resource is double-booked.

If A and C also need the same observer throughout and the observer can attend only one test at a time, add AC. The triangle needs three slots.

**Would a second fixture let A and B run together?** Return to the original graph. Yes, if the fixture was their only conflict and both tests can use the new arrangement. Suppose instead that, in addition to the fixture, A and B both need the same observer throughout their runs, and that observer can supervise only one test at a time. C needs no observer. We would have drawn exactly the same graph. Now the second fixture leaves AB in place.

For one independent removal, keep the sole cause of each edge or mark it “several”. The second fixture can remove the edge only when the conflict it resolves was the only one (§4).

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

**Representation chosen before the constraint.** Try to build an arrangement the representation admits that the work forbids, then one it excludes that would work (§4, step 4). A group can fail even when every pair is compatible (§5.2).

**A demonstrated answer credited as independent recognition.** Use the demonstration for learning. For assessment, recover the choice the reader made under the conditions of the claimed work.

### B.5.4:9 - Consequences

The practitioner obtains an interpretation they can use and revise. A calculation receives identified quantities, a model receives interpretable elements and further inquiry receives a next question. The cost is constructing and examining the correspondence.

### B.5.4:10 - Rationale

Following a consequence connects interpretation to action. Reversing that passage after a failed consequence makes the interpretation correctable. A sketch and an equation can expose different constraints.

### B.5.4:11 - SoTA-Echoing

[B.5:4.1.1][fpf-b5-4-1-1-ref] starts from the work a model must support. Follow an operation to what it uses, propose a relation that would explain or limit the result and check what an omitted interaction could change. Applied to §5.2 here, that route can expose both competition for an exclusive resource and a limit on shared capacity.

Here the reader understands a concept but cannot yet use it. Steps 3–4 start from the places in its relation. Fill them with participants from the situation, recover what makes the relation hold and check what is lost by keeping only that relation. In §5.2 this exposes both the causes of the edges and the joint restriction an empty graph would miss.

Checking each participant takes work even when the data are available. Once the correspondence is clear, return to the original task. If none of the available relations fits, B.5 supports a wider search. Comparative learning speed and transfer remain empirical questions.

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
