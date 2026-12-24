---
name: codex
description: Run the local Codex CLI directly for an explicitly requested or already authorized external review, investigation or implementation.
---

# Codex CLI

Codex uses a separate quota. Call it yourself from the coordinating session.
Never spawn an intermediary or fan out duplicate requests. For lengthy work,
run asynchronously while advancing independent tasks. Stop on quota errors
and report which checks remain outstanding.

Use non-interactive `codex exec` or `codex review`. Default to
`gpt-6.3-astra` at `medium` effort unless the user specifies otherwise.
For ambiguous or unavailable models, check the installed model list before
asking. Keep the same model and effort on follow-up.

For a new review, pass the brief as one quoted argument or via stdin:

```sh
codex exec -m gpt-6.3-astra --effort medium -s read-only -C "$PWD" "$brief"
```

For authorized edits use workspace-write within the agreed scope. Preserve
the session ID. Continue the same problem from the same directory with
`codex exec resume "$session_id" "$brief"`. Use a fresh session for an
independent opinion. Avoid ambiguous --last in parallel work.

Send a neutral brief with requirements, revision, scope, context, known
counterexamples and the question to resolve. Separate confirmed decisions
from proposed fixes. Ask for reachable failures, concrete evidence and
repair cost. Zero findings is a valid result. Check claims against original
sources and reconcile disagreement before reporting your judgment.
