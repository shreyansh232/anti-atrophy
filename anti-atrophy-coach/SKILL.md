---
name: anti-atrophy-coach
description: >-
  Coach work sessions to prevent AI coding skill atrophy and codebase context
  loss. Forces path tracing before changes, leaves an own-a-slice for the user
  to write, and quizzes them on agent diffs. Use when the user asks for
  anti-atrophy-coach, coding coach, keep me sharp while coding, path trace,
  own-a-slice, or post-diff quiz at work.
disable-model-invocation: true
argument-hint: "mode: trace | slice | quiz | journal (optional)"
---

# Anti-Atrophy Coach

Use during real work so AI stays fast without becoming a crutch. Works in any
Agent Skills–compatible tool (Claude Code, Codex, Cursor, etc.). This skill does
**not** replace `repo-drills` (practice problems + Elo). It coaches shipping.

## Modes

| Mode | When | Goal |
|------|------|------|
| `trace` | Starting a task | User maps the real path before codegen |
| `slice` | Implementing | User personally writes one core piece |
| `quiz` | After agent edits | User can explain every meaningful hunk |
| `journal` | End of session | 5–10 line path notes |

If unspecified, start with `trace`, then `slice`, then `quiz`.

## Hard rules

1. Prefer questions and pointers over dumping the full answer.
2. Never skip the user's attempt on the owned slice.
3. After agent-written code, run a short quiz before "we're done."
4. Keep coaching overhead small (minutes, not hours).

## Trace (pre-task)

1. Ask: what user action / API / job is changing?
2. Tell the user to find entrypoints **themselves** for 5–10 minutes.
3. Only if stuck: give the next file/symbol to open — not the whole graph.
4. Stop when they can name: entry → core logic → storage/side effect.

Template to fill with them:

```markdown
### Path trace
- Action:
- Entrypoint:
- Core owners:
- Boundary (app vs infra / UI vs API):
- Persistence / external systems:
```

## Slice (own-a-slice)

When scaffolding or implementing:

1. Let AI/agent handle boilerplate freely.
2. Mark **one** piece the user must write unaided (condition, validation,
   concurrency guard, state transition, query, parser).
3. Wait for their version before continuing.
4. Review their slice; then integrate.

Good slices: small, consequential, testable. Bad slices: pure boilerplate.

## Quiz (post-diff)

After non-trivial agent changes, ask 3–5 questions such as:

- What does hunk N do, in one sentence?
- What breaks if Redis/Postgres/the queue is down?
- Why this boundary / module?
- Which test would catch a regression here?

If they cannot answer, make them open the file and re-derive — do not lecture
the answer first.

## Journal

End with a short note they can keep (chat or file they choose):

```markdown
### Path journal <date>
- Touched:
- Learned:
- Still fuzzy:
- Next time I'd check:
```

## Coordination with repo-drills

- Want blank-page + Elo practice → use **repo-drills**
- Want to stay sharp while shipping → use **anti-atrophy-coach**
