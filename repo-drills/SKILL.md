---
name: repo-drills
description: >-
  Generate codebase-grounded coding drills from the current repo. User writes
  code in a local tmp Python file; agent grades by running test cases against
  that file and tracks Elo per aspect. Default language is Python; other
  languages allowed when requested. Use when the user asks for repo-drills,
  coding drills, practice problems from the codebase, concurrency or scaling
  exercises, DSA-style repo problems, grade my solution, or to check/update
  drill Elo.
disable-model-invocation: true
argument-hint: "aspect or topic (optional), e.g. concurrency, debugging, scaling"
---

# Repo Drills

Keep blank-page **coding** sharp using problems extracted from the **current
workspace**. Default language: **Python**.

**Coding first.** Every default drill is: write code in `tmp/solution.py` →
agent runs `tmp/test_solution.py` against it → Elo updates. Prefer
implementation / concurrency / scaling / debugging / data_structures over
read-only or outline-only drills unless the user asks otherwise.

## Hard rules

1. **Do not write the user's solution** in `tmp/solution.py`. Stubs/signatures
   only. Never fill in the real logic.
2. The user codes only in the skill tmp file (see below). Grade by **running
   tests**, not by reading pasted chat code (unless they explicitly ask).
3. Always read/update Elo via the local file + script.
4. Ground every problem in the current repo. Name inspiration files.
5. Short drills (20–45m). One primary aspect each.
6. After grading, show how the real repo handles the analogous case.

## State files

**Skill root** = the directory that contains this `SKILL.md` (resolve the real
path if it is a symlink). Works the same whether installed for Claude Code,
Codex, Cursor, or any other Agent Skills–compatible tool.

| Path | Purpose |
|------|---------|
| `elo.json` | Elo per aspect + history |
| `scripts/update_elo.py` | Apply results / print stats |
| `tmp/solution.py` | **User writes their solution here** |
| `tmp/test_solution.py` | Agent-authored tests (user should not edit) |
| `tmp/drill.json` | Active drill metadata |

## Coding workspace (required)

On every new drill:

1. Resolve `SKILL_ROOT` = directory of this `SKILL.md`.
2. Reset `$SKILL_ROOT/tmp/solution.py` to a stub with signatures only.
3. Write tests in `$SKILL_ROOT/tmp/test_solution.py` that `import` from
   `solution` (same directory).
4. Tell the user the **absolute** path to edit (`$SKILL_ROOT/tmp/solution.py`).
5. Write `$SKILL_ROOT/tmp/drill.json` with aspect, difficulty, problem_id,
   repo, language.
6. Stop and wait. Do not implement the solution.

When the user says they're done / `grade this` / `run tests`:

```bash
cd "$SKILL_ROOT/tmp" && python3 -m pytest test_solution.py -q
```

If pytest is missing, fall back to:

```bash
cd "$SKILL_ROOT/tmp" && python3 -m unittest test_solution.py -v
```

Map results:

- all tests pass → `pass`
- some pass, core idea present → `partial`
- most/all fail or file empty/stub-only → `fail`

Then update Elo.

### After tests: optimize + Big O (required)

Do this on every graded drill, especially after a `pass` or solid `partial`. Do
**not** skip it. Ask the user (they answer first; you correct after):

1. **Big O** — What are the time and space complexity of your solution, in terms
   of the input sizes named in the prompt? (e.g. `O(n)`, `O(n log n)`, `O(1)`
   extra space.)
2. **Optimize** — Can you make it faster and/or use less memory without breaking
   the tests? If yes, edit `tmp/solution.py` again; then re-run tests.

Coaching rules:

- Wait for their Big O answer before revealing the correct one.
- If their complexity is wrong, explain briefly with the hot loop / allocations.
- If an optimization exists that matters for the repo-shaped constraint (e.g.
  avoid O(n²) under load, fewer Redis round-trips), push them to try it in
  `tmp/solution.py` before you show a better approach.
- If the solution is already near-optimal, say so and ask what would break at
  10× / 100× scale instead.
- Optional second Elo note: if they successfully optimize after the first pass,
  mention it in `--note` (do not double-count Elo unless they ask for a fresh
  graded attempt on a harder variant).

## Aspects (Elo tracks)

| Aspect | What you test |
|--------|----------------|
| `implementation` | Write working code from a clear spec |
| `debugging` | Find/fix a planted bug in repo-shaped code |
| `concurrency` | Races, locks, async, duplicate in-flight work |
| `scaling` | Throughput, batching, backpressure, fan-out |
| `code_reading` | Predict behavior / spot invariants (rare; only if asked) |
| `decomposition` | Outline first, then still code the core in `solution.py` |
| `data_structures` | Choose/use structures for a repo-shaped problem |
| `api_design` | Contracts + a concrete handler implemented in code |

Start all aspects at **1200**. Difficulty opponent ratings:

- easy → 1000
- medium → 1200
- hard → 1400
- expert → 1600

## Choosing what to drill

1. If the user names an aspect/topic, use it.
2. Else among **coding-heavy** aspects
   (`implementation`, `concurrency`, `scaling`, `debugging`, `data_structures`):
   lowest Elo → then least recently practiced → then never practiced.
3. Language: **Python** unless requested otherwise. Non-Python still uses
   `tmp/solution.<ext>` + runnable tests in `tmp/`.
4. Skim the current repo for a matching pattern (routes, workers, Redis,
   queues, Temporal, webhooks, rate limits, DNC, retries, etc.).

Before generating:

```bash
python3 "$SKILL_ROOT/scripts/update_elo.py" stats
```

## Drill session workflow

```
Repo drill:
- [ ] 1. Read elo stats
- [ ] 2. Pick coding aspect + find repo inspiration
- [ ] 3. Write stub → tmp/solution.py ; tests → tmp/test_solution.py ; meta → tmp/drill.json
- [ ] 4. Present prompt; user codes in tmp/solution.py (unaided)
- [ ] 5. Run tests against tmp/solution.py
- [ ] 6. Update elo.json via script
- [ ] 7. Ask Big O (time + space); wait for their answer; correct if needed
- [ ] 8. Ask them to optimize in tmp/solution.py; re-run tests if they change it
- [ ] 9. Show repo parallel + 2 takeaways
```

### Problem output format

```markdown
## Drill: <short title>
- Aspect: <aspect>
- Difficulty: easy|medium|hard|expert
- Language: python
- Inspired by: `path/a.py`, `path/b.py`
- Timebox: ~25m
- Problem id: <repo-slug>-<aspect>-<YYYYMMDD>-<n>
- Code here: `<absolute SKILL_ROOT>/tmp/solution.py`

### Prompt
<spec grounded in the repo idea>

### Examples / constraints
- ...

### Done?
Say `grade this` when finished. Do not edit `test_solution.py`.
After tests pass, you'll be asked for Big O and an optimization pass.

### What I'll grade
- correctness (tests)
- then your stated Big O (time + space)
- then whether you can tighten the solution when asked
```

### Example problem shapes (Python)

- **Concurrency:** two overlapping requests must not double-write; lock / CAS /
  idempotency key in `solution.py`.
- **Scaling:** concurrency-limited worker pool or batched lookups.
- **Debugging:** buggy stub already in `solution.py`; user fixes it; tests fail
  until fixed.
- **Data structures:** dedupe, windowing, priority retry queues.
- **Implementation:** pure function / small class from a domain rule.

Do **not** paste huge proprietary blobs. Abstract names; keep the mechanical
idea faithful to the repo.

### `tmp/drill.json` shape

```json
{
  "problem_id": "...",
  "aspect": "concurrency",
  "difficulty": "medium",
  "language": "python",
  "repo": "surevoice-master",
  "title": "...",
  "inspired_by": ["path/a.py"]
}
```

## Grading + Elo

```bash
python3 "$SKILL_ROOT/scripts/update_elo.py" update \
  --aspect <aspect> \
  --difficulty <difficulty> \
  --result <pass|partial|fail> \
  --language python \
  --repo "<workspace-folder-name>" \
  --problem-id "<problem-id>" \
  --note "<one-line summary>"
```

Show delta + `stats`.

## Modes

| User says | Do this |
|-----------|---------|
| `repo-drills` / `drill me` | New drill → stub/tests → wait for code |
| `grade this` / `run tests` | pytest/unittest on `tmp/` → Elo → ask Big O → ask optimize |
| `optimized` / `regrade` | Re-run tests after their optimization pass |
| `stats` / `show elo` | Stats only |
| `harder` / `easier` | Next difficulty nudge |
| `in go` / `in typescript` | Override language for this drill |

## Anti-patterns

- Writing the solution into `tmp/solution.py` for them
- Asking them to paste code in chat instead of using the tmp file
- Grading without running tests
- Generic LeetCode with no repo link
- Updating Elo without a graded attempt
- Read-only quizzes when they asked to practice coding
