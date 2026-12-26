---
name: adversarial-review
description: Audit code or assess specific findings against production callers and contracts. Skip review status questions.
---

# Adversarial review

Respect read-only scope, including generated files. Use isolated scratch
space or disable side effects such as Python bytecode (`python3 -B`).

Pin the scope and revision. Start from an invariant and construct a failure
through a real entry point. Follow inputs, event order, upstream checks and
downstream handling across components. Test the claimed consequence. A bug
in the same line can have a different cause or even the opposite effect.

Try to disprove each claim against code, contracts or a focused experiment.
For each material finding, establish the failure, refute it with evidence
or state what remains unresolved. A proposed fix needs its own justification.
When independent review is called for, give a fresh reviewer the original
evidence, scope and disputed assumptions. Ask for specific counterexamples
that could change the judgment. Label self-checks honestly. Reconcile
disagreements yourself.

Keep stable references across rounds. Merge duplicates, separate new and
old claims, check revisions, impact criteria and totals before combining.
Replay the counterexample against a fix and check adjacent behavior.
Repeated failures around one premise call for design review.

Review thoroughly, report proportionately. Explain the decisive reason
for rejecting a claim. Give enough detail to reproduce a real failure.
Connect the trigger to a reachable path (file:line), actual impact and
severity. Distinguish design from implementation defects and weigh the
remedy against its cost. Mention material uncertainties. Stop once the
evidence and recommendation are clear. Keep internal bookkeeping out of
the reply.
