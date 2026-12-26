---
name: high-rigor-delivery
description: Coordinate evidence, design review, implementation and verification for cross-module, stateful/protocol, financial/accounting or high-regression changes. Never load unprompted: propose it in one sentence before designing and load only after user confirmation or explicit request; skip for routine edits and questions.
---

# High-rigor delivery

Work within the authorized scope. Advance without waiting for approval
between stages. Stop where missing evidence or authority prevents progress.
Use `codex` only when authorized.

## Establish the contract

Recover the goal, acceptance criteria, prohibited changes and required
evidence. Preserve them under the project's working memory rules when
present. Trace the affected behavior and establish which external rules
apply.

## Challenge the design

Use `first-principles-advisor`. Test the assumptions that could invalidate
the design with the smallest convincing model, probe or counterexample.
Obtain independent design review before implementation. Use
`adversarial-review` to settle material objections. Revisit the premises
if the evidence changes. Preserve the resulting design and its limits.

## Implement

Implement the agreed scope. If implementation exposes a false premise,
revisit the affected design decision before building on it.

## Verify

Check the final implementation against the original acceptance criteria.
Test required behavior and compatibility independently. Obtain independent
review of the final changes. Have reviewers also challenge any complexity
or workaround introduced by the diff that a cleaner solution avoids,
without expanding scope. Replay confirmed failures and recheck affected
claims after edits. Keep unresolved findings visible.

## Deliver

State what passed, what remains unverified and which limits matter.
Distinguish model results, implementation checks and observations in
the target environment. Do not claim completion against unmet criteria.
