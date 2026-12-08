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

Identify the existing Kernel concept that each application can use. Keep a law, fit or assumption with the extension whose conditions warrant it. A receiving practice may reuse that result once it establishes those conditions for its own question. If a new Kernel U-kind appears necessary, check under A.11 whether an existing concept suffices and test the proposed kind for cross-domain use under A.8. In the cooling calculation, A.18 distinguishes the characteristic (fluid temperature) from its scale. Both extensions can cite the Celsius scale. The water-specific fit stays with its operating range. For the oil loop, choose a correlation that covers its fluid, tube and flow conditions.

When publishing a signature under A.6.0, distinguish the declarations the extension imports from those it provides. Follow each changed declaration to the results that depend on it. Here a change to the scale calls for checking calculations that use the scale. A revised water fit calls for checking predictions that used that fit. E.5.3 governs the direction of imports. A.6.1:4.8 supplies the separate preservation tests when a mechanism declaration claims refinement, conservative extension or equivalence. Cite a registry entry such as a policy edition where it is used. List in `provides` the declarations the extension actually supplies.

### A.5:End
