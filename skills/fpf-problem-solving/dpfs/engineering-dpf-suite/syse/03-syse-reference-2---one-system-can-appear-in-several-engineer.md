## SYSE.Reference:2 - One System can appear in several engineering structures

An engineered System can be the project focus, a part of a using or containing System, the bearer of functions,
the result of realization Work, one configuration in a product family, a participant in operation, and the subject
of evidence. Each position expresses a different relation. Each pattern states that relation and the decision
for which it matters. Ownership does not prove parthood; interaction does not prove membership; a description is not
the described System; a release record is not the released configuration; and a passed component test does not establish an
outside benefit.

An engineer can say, “I am considering the aircraft at three scales: the fuel pump, the engine of which it is a subsystem, and the aircraft incorporating that engine. At the engine scale I need the pump interface. To release the aircraft under our local requirement I also need the demonstrated supply in the installed configuration.” Here pump, engine and aircraft are all Systems. A drawing of the same aircraft can include or omit the pump. Each version may serve a different inquiry. For procurement of a pump already qualified at its interface, the full release argument may be unnecessary.

The engineer can also name the rule connecting those scopes. “At the engine inlet the fuel system must maintain at least the specified pressure at the take-off flow. The bench run establishes the pump’s outlet pressure at that flow. To carry it to the **installed fuel system**, I subtract the pressure loss between the pump outlet and the engine inlet, provided the pump still delivers that outlet pressure with the installed supply conditions and the loss model applies to our installation. Without a bound on that loss, a passing pump can still leave the engine inlet below its minimum.” This calculation assumes the stated path and no other pressure contribution along it. A direct inlet measurement under the required conditions could answer the inlet question by another route.

Describe the operational environment through the containing, using, neighbouring, and interacting Systems
and the conditions that matter to the current use. Call a System a suprasystem only when the engineered System under discussion is its proper part. `SYSE.16` restores those relations; `SYSE.17` follows the
planned use, realization, operation, maintenance, misuse, and change to Systems that can bear benefit, harm, or
another engineering consequence.
