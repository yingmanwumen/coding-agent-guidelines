---
name: init-memory
description: >-
  Initialize the project's .memory/ working memory system (gitignored local
  notes, always-on .agents/rules/memory-index.md sync across compaction,
  redundancy review above 10 notes, and .agents/hooks/ sync hooks), with optional
  docs/ convention setup. Manual invocation only via /init-memory.
disable-model-invocation: true
---

# Initialize Project Memory System

Set up the `.memory/` working memory system and its lifecycle hooks in the current project, and optionally configure the `docs/` documentation convention if the user wants it.

## Memory System Architecture

1. **`.memory/` (Required — Untracked, Local Working Memory)**
   - Excluded via `.gitignore` and never committed to Git.
   - File naming: `YYYYMMDD-topic.md`, starting with a concise `# Title` heading so the hook index includes a clear summary.
   - Follow the rule block in step 3 for recording decisions, recovering evidence, and reviewing overlapping notes.

2. **`.agents/hooks.json`, `.agents/hooks/memory_hook.py` & `.agents/rules/memory-index.md` (Required — Automatic Index Sync)**
   - Both `SessionStart` and `PreInvocation` run `python3 ./hooks/memory_hook.py` (`sync_index()`).
   - Builds the `.memory/*.md` index (timestamps and descriptions/headings, plus a redundancy review reminder when `.memory/` exceeds 10 files) and atomically writes it to gitignored `.agents/rules/memory-index.md` with `trigger: always_on` frontmatter so the index remains available across auto-compaction without waiting for another turn.
   - Removes `.agents/rules/memory-index.md` when `.memory/` has no `.md` files.
   - Whenever `.agents/rules/memory-index.md` changes, also returns `injectSteps` (`systemMessage`) so the current session receives the update immediately without accumulating identical messages on unchanged calls.

3. **`docs/` (Optional — Tracked, Shared Documentation)**
   - Committed to Git for durable design docs, architecture, benchmarks, and domain references.
   - File naming: `YYYYMMDD-title.md`.
   - Top of file: YAML frontmatter with `name`, `description`, `created`, and `updated`.

## Procedure

### 1. Inspect Current Project State

Check the project root for:
- `AGENTS.md` (and whether it already defines `## Documentation & Memory`, `## Memory`, or `.memory/` rules)
- `.gitignore` (and whether `.memory` and `/.agents/rules/memory-index.md` are ignored)
- `.memory/` directory existence
- `.agents/hooks.json` and `.agents/hooks/memory_hook.py`

### 2. Ask About Optional `docs/` Configuration

Use `ask_question` to ask the user whether they also want to configure the `docs/` convention (`YYYYMMDD-title.md` + YAML frontmatter) alongside `.memory/`. Do **not** add the `docs/` rule unless the user explicitly opts in.

### 3. Update or Create `AGENTS.md`

- If `AGENTS.md` does not exist, create it with the memory rules (plus the `docs/` rule only if the user opted in).
- If `AGENTS.md` exists without these rules, add the section without altering existing rules.
- If `AGENTS.md` already has memory rules, add missing rules and replace obsolete template wording while preserving project-specific requirements.

Default `.memory/` rule block (use heading `## Memory` when `docs/` is not configured, or `## Documentation & Memory` when `docs/` is included):

```markdown
- Store local working notes, audit findings, and cross-session context in `.memory/` as `YYYYMMDD-topic.md` (start each note with a concise `# Title` heading). Keep `.memory/` in `.gitignore` and never commit it to Git. Read relevant files in `.memory/` when starting related work or after context compaction; if exact details were lost during compaction, recover them from the conversation transcript.
- Before a long implementation, put settled acceptance criteria and hard constraints at the top of the relevant working note. Update them when they change.
- After a consequential decision or experiment, record what is costly to reconstruct. Preserve scope, rejected options and why, exact values with units, corrections, pending work and evidence locations. If the only source is temporary, retain the relevant non-sensitive evidence locally before it disappears.
- When `.memory/` exceeds 10 notes, review for redundancy. Merge only overlapping records, keeping distinct decisions, counterexamples and source references. Mark superseded facts explicitly.
```

Optional `docs/` rule (include only if the user confirmed via `ask_question`):

```markdown
- Name files in `docs/` as `YYYYMMDD-title.md` and include YAML frontmatter (`name`, `description`, `created`, `updated`) at the top of each document.
```

### 4. Configure `.agents/` Hooks

- Copy [resources/memory_hook.py](./resources/memory_hook.py) to `.agents/hooks/memory_hook.py`.
- If `.agents/hooks.json` does not exist, copy [resources/hooks.json](./resources/hooks.json) to `.agents/hooks.json`.
- If `.agents/hooks.json` already exists, merge or update the `"memory-sync"` entry from [resources/hooks.json](./resources/hooks.json) into it without removing existing hook entries.

### 5. Update `.gitignore` and Create `.memory/`

- Ensure `.memory` (or `.memory/`) and `/.agents/rules/memory-index.md` are present in `.gitignore`. Create `.gitignore` if the project is a Git repository without one.
- Create the `.memory/` directory if it does not exist. Do **not** place a tracked `.gitkeep` inside `.memory/`.

### 6. Verify

- Verify `.agents/hooks.json` is valid JSON and `.agents/hooks/memory_hook.py` passes `python3 -m py_compile .agents/hooks/memory_hook.py`.
- Smoke-test `.agents/hooks/memory_hook.py` from `.agents/` (matching how `hooks.json` runs `python3 ./hooks/memory_hook.py`):
  `python3 ./hooks/memory_hook.py` (returns `{}` when `.memory/` is empty or `.agents/rules/memory-index.md` is already up to date; writes `.agents/rules/memory-index.md` and returns `injectSteps` when `.memory/*.md` exists and changed).
- If in a Git repository, run `git check-ignore -q .memory && git check-ignore -q .agents/rules/memory-index.md` and `git status --short` to confirm `.memory/` and `.agents/rules/memory-index.md` are ignored and `.agents/hooks/` files are ready.
- Report the files created or updated to the user.
