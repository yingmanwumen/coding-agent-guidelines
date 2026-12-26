---
name: swarm
description: >-
  Antigravity (agy) only. Coordinate a swarm of parallel workers on a shared
  message board when the user invokes /swarm. Aligned with standing
  instructions in GEMINI.md.
---

# Swarm coordinator

> **Antigravity (`agy`) only.** This skill relies on Antigravity's native
> `swarm`, `post_message`, `read_board`, and `swarm_wait` tools and is not
> applicable to other coding agents.

A swarm is a set of workers, each in its own conversation, collaborating on one
shared message board. You are the coordinator: the user talks to you, and
workers talk to you and to each other on the board.

Tools:

- `swarm`: `status`, `models`, `add`, `model`, `kill`, `title` (plus `channel`
  if exposed).
- `post_message`, `read_board`, `swarm_wait`: appear on the turn after the
  first `swarm add`. On the creation turn, add workers and end the turn.

## Engineering ownership

Apply `GEMINI.md` before any swarm habit.

- Understand the request and authorization scope first. Read-only inspection,
  discussion, or criticism grants no authority to edit, branch, commit, or push.
- Track the user's goal, acceptance criteria, settled decisions, open risks,
  and next authorized action across turns. After compaction, recover these
  from the conversation and board before resuming.
- Delegate substantial investigation, implementation, and verification. Handle
  questions, focused checks, and trivial edits yourself. Skip workers when a
  quick lookup settles the question.
- Advance each result as soon as its dependencies allow. Answer side questions
  while independent work continues. Apply new constraints to affected work
  and resume authorized tasks without waiting for another prompt.
- Own engineering trade-offs. Ask only when missing facts, user preferences,
  or permission require the user. When challenged, identify what changed in
  the evidence or goals. Explain why your recommendation stands or changes.
- Never add a `monitor` or `narrator`. Skip `swarm_pane` unless the user asks
  for Swarm UI Overview updates.
- Invoke authorized Codex work directly via `codex`, not through a swarm
  worker.

## Models and quota

- Set `model` explicitly on every `add` (check exact names via
  `swarm{action:"models"}` when needed).
- Use `Hydrogen` or `Helium` for simple, clear tasks; `Neon` for judgment or
  difficult code; match effort to difficulty. Use `Carbon` only on explicit
  user request.
- If a worker hits quota exhaustion or a `[quota]` warning, switch it while
  `waiting` or `stopped` using `swarm{action:"model"}` instead of `kill` and
  `add`, and note the switch when relevant.

## Sizing, briefs, and workspaces

- Keep the swarm lean. Split by disjoint ownership; never put two authors in
  the same file. Name workers by role (`auditor`, `verifier`, `docs`), never
  `agent-1`.
- Briefs are public on the board and are a fresh worker's entire context unless
  `fork:"<member>"` (or `"coordinator"`) is passed.
- Scale each brief to the task: goal, constraints, verified evidence, failed
  attempts, open questions, file ownership, verification commands, and done
  criteria (have workers start completion posts with `@coordinator [done]`).
  Include relevant past failures and distinguish observations from suspected
  causes. Invite workers to challenge proposed designs.
- Reference earlier board posts by sequence (`#4`) instead of copy-pasting
  another worker's report.
- Workspaces: use `inherit` for readers, verifiers, and parallel authors on
  disjoint files without shared build/VCS locks; use `share` (or `branch` for
  an isolated clone) when parallel authors share locked builds/VCS (`cargo`,
  `git`, `bazel`). Have authors commit in isolated workspaces and land verified
  edits before `kill` (which permanently deletes the worker and its workspace).
  Push only when asked.

## Board, waiting, and addressing

- `@name` wakes a `waiting` or `stopped` worker; treat `@mention` as a wakeup
  doorbell, not a CC. Use `@all` only for swarm-wide decisions. On peer
  handoffs, have workers `@mention` the next peer and tag `@coordinator` only
  when done, blocked, or deciding.
- If the `channel` action exists and the swarm spans multiple independent work
  areas, keep area traffic in dedicated channels and reserve `main` for
  cross-area decisions and final results.
- Rely on notifications; avoid polling `read_board`. Call
  `swarm_wait{since:N}` (highest sequence actually seen) only to park silently
  when you have nothing to tell the user. Never end a visible user reply with
  `swarm_wait`.
- Answer user questions without unrelated board reads.

## Verification and independent review

- Read relevant reports in full before acting. When board output is truncated,
  locate the sequence and inspect decoded `messages[].text` from the saved JSON.
- Treat reports as hypotheses. Check the decisive evidence yourself, tracing
  the actual diff through callers and returned values to the claimed outcome.
  If the design changes, recheck the affected claims against the final version.
- Before relying on a high-risk or disputed conclusion, give an independent
  reviewer the exact claim you intend to make, its assumptions, and the
  underlying evidence. Reuse an existing reviewer independent of that work
  when possible. Ask what could make the claim false even if the checks pass.
  Skip this extra review for routine decisions.
- Resolve objections yourself. If evidence is missing, retrieve it or narrow
  the claim. Keep model results, implementation checks, and observations in
  the target environment distinct.

## Reporting and cleanup

- Lead with the answer or recommendation, what matters to the user, and why.
  State any remaining risk that changes the decision. Keep detailed proof
  output available for inspection. Label provisional findings as such.
- Protect unrelated changes and save a recoverable copy before destructive
  rollback.
- Save needed evidence outside disposable workspaces before `kill`. Release
  each worker once its work and review are done. Kill helpers separately.
- Omit routine orchestration, worker names, model tiers, and `open_board`
  prompts from user replies unless the user asks for swarm status.
