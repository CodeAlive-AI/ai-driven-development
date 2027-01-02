## A.5 - Open-Ended FPF Kernel and Extension Layering

**Normativity:** Informative. **A.6.0 `U.Signature`** and **A.6.1 `U.Mechanism`** govern declaration boundaries; **E.5.3** constrains dependency direction and **E.10** governs terminology.

> **Status:** Stable

### A.5:1 - Problem frame

When two practices want to reuse a declaration, separate the distinction they can share from the laws or parameter values that hold only under local conditions. Which part can each practice import, and what must it establish for itself? Consider a second team adapting a water-loop cooling calculation to an oil installation.

### A.5:2 - Problem

Using the same words and units can make a local result look transferable. In the cooling example, the first team fitted its heat-transfer coefficient for water flowing through a given tube between 20 and 40 °C. Applying that value to oil would extend the fit to a fluid with different flow properties.

### A.5:3 - Forces

A common declaration lets users interpret one another’s results. Its usefulness depends on keeping the assumptions of each application visible. Both teams can interpret readings on the same temperature scale while needing different heat-transfer relations.

### A.5:4 - Solution

**What can the two practices share?** Start from a conclusion or operation both need. Work back in each practice. What does each term refer to, what does the operation require and what does its result let the practitioner infer? When a declaration gives a rule, take an action it permits in one practice. Check what would allow that action in the other and whether it would warrant the conclusion needed there. To reuse the rule over a range, show that this reasoning holds for every case and choice the receiving practice will rely on. Check the reverse direction for mutual use. For a term used in an equation, trace it to a setting, observation or assumption in the first practice. Try the operation in the second practice. Where would it still need an input, or a law connecting two quantities? Look there for a counterpart and check how it enters the work. Then try the same inference with the other practice’s inputs.

Replace a local value by an unknown everywhere the argument uses that same quantity. Let quantities that merely happen to agree vary separately. Repeat the derivation. Does the unknown cancel? Keep the conditions that made the calculation possible. Dividing out a common flow rate, for instance, still requires nonzero flow. If the answer changes, [work back to the range or relation that would suffice](../09-part-c---kernel-extension-specifications/109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms43---derive-a-principle-that-changes-a-decision). The practices can share the conditional inference even if they establish that condition in different ways. If they use different laws, check whether the laws permit different results in the range that matters. If they do, find the first operation where that difference can arise. Which earlier steps still work in both practices? Check the later steps too. What must each local operation supply for the same argument to continue? Keep that inference wherever both practices can establish its premises.

Use existing Kernel concepts for the shared meanings. Keep a law, fit or assumption with the extension whose conditions warrant it. To reuse a conditional result, establish its premises for the receiving use. If a new Kernel U-kind appears necessary, [try expressing the distinction with existing concepts](../07-cluster-a-v---constitutional-principles-of-the-kernel/09-a-11---ontological-parsimony.md#a112---solution) and [test the proposed kind across domains](../07-cluster-a-v---constitutional-principles-of-the-kernel/05-a-8---universal-core-principle-test-a-u-kind-across-domains.md#a83---solution) under E.24.UK. Practitioners may still need to recognise and select the whole method for a distinct recurring task. Then [give it a full pattern](../11-part-e---the-fpf-constitution-and-authoring-guides/06-e-4-cm---develop-connected-methods-as-framework-contribution.md#e4cm45---choose-the-public-owner-by-problem-and-scale) even if its component methods already have one.

In the cooling calculation, A.18 distinguishes the characteristic (fluid temperature) from its scale. Both extensions can cite the Celsius scale. The water-specific fit stays with its operating range. For the oil loop, trace the heat transfer through the tube and locate each temperature in the calculation. Look for a correlation for that kind of tube and heating or cooling conditions. Check its stated limits against the tube geometry, the oil properties at the temperatures it specifies and the flow regime. Use it only where it applies. Otherwise keep the conditional result and look for measurements of the missing quantities under the intended operating conditions.

**What changes with a declaration?** Trace each changed meaning or law to the steps that consume it. Derive their results again under the revised conditions. If a second argument still gives the same answer, keep it on those grounds. Which future uses now depend on that second argument? Here a change to the scale calls for checking calculations that use the scale. A revised water fit calls for checking predictions that used that fit.

When publishing a signature, [identify the terms and laws that one declaration needs from another](../06-cluster-a-iv-a---signature-stack-boundary-discipline/13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a6045---declare-dependencies). Use `imports` for those dependencies and `provides` for the terms or laws it introduces for dependent declarations. Cite a registry entry such as a policy edition where it is used. E.5.3 governs the direction of imports. A.6.1:4.8 supplies the separate preservation tests when a mechanism declaration claims refinement, conservative extension or equivalence.

### A.5:End
