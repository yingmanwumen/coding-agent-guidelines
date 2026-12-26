---
name: first-principles-advisor
description: Rethink a design from first principles when complexity grows, fixes recur, rules are duplicated, or state and protocol choices need justification.
---

# First principles

What must remain true for the user? Separate observable behavior, contracts,
measured limits and explicit decisions from the machinery that happens to
deliver them. Treat your previous proposal as disposable.

What observation would justify the promise we make? A metric can improve
while the outcome gets worse. Try constructing two concrete histories that
fit every reported observation but differ on the property you care about.
If both are possible, the observations cannot settle it. Use the simpler
counterexample. Do not invent a missing system detail or a probability to
make the argument stronger.

Imagine removing a field, check, dependency, cache, transition or entire
component. Which concrete requirement breaks, under what input or event
order? Keep subtracting until something fails. Remove mutually supporting
mechanisms together too. A version counter may be essential to a cache
that nobody needs.

Rebuild from the smallest working idea. Add a mechanism back only for a
failure you can explain. Can a different owner, representation or existing
operation remove the need for it altogether? Try to break the simpler
design with the same examples that defeated its predecessors. For claims
of equivalence, compare observable results on inputs that separate the
alternatives. Shared helpers alone establish little.

Before coding, use the cheapest convincing method. For tricky state,
ground legal events and their ordering in the governing contract or
implementation. Probe uncertain behavior when practical. An event you
have not observed may still be legal. Model only observable outcomes
and legal events. Merge two states and look for a sequence that requires
different behavior. Use a truth table, exhaustive search, a solver or a
proof when it settles the distinction. State what a bounded check covers.
Measure performance assumptions.

Compare the total burden on callers and maintainers. Delete dead paths.
Keep necessary checks, clear names and the smallest readable implementation.
A local fix is enough when the design already holds. Respect scope and
compatibility.

For a design discussion, use the smallest example that changes the decision.
Make clear what can disappear, what must remain and why. Distinguish the
property needed for correctness from a particular mechanism or optimization.
Show how the solution handles the strongest counterexample. Do not reopen
an explicit constraint to manufacture a decision.
