# anti-atrophy

Agent skills to keep coding sharp while using AI coding agents (Claude Code, Codex, Cursor, and anything else that speaks the [Agent Skills](https://skills.sh/) format).

| Skill | Purpose |
|-------|---------|
| `repo-drills` | Codebase-grounded drills → write in `tmp/solution.py` → run tests → Elo → Big O + optimize |
| `anti-atrophy-coach` | Work-session coach: path trace, own-a-slice, post-diff quiz, path journal |

## Install

```bash
npx skills add shreyansh232/anti-atrophy -g --all
```

That installs both skills globally for every detected agent (Claude Code, Codex, Cursor, etc.).

Useful variants:

```bash
# List skills in this repo
npx skills add shreyansh232/anti-atrophy -l

# One skill only
npx skills add shreyansh232/anti-atrophy -g -s repo-drills -y

# Specific agents
npx skills add shreyansh232/anti-atrophy -g -a claude-code -a codex -a cursor -y --skill '*'

# Update later
npx skills update -g
```

## Usage

In any supported agent chat:

- `repo-drills` — start a coding drill (default language: Python)
- `grade this` — run tests on the skill's `tmp/solution.py`, update Elo, then Big O + optimize
- `show elo` — print ratings
- `anti-atrophy-coach` — coach a real work task
  - `trace` — map the code path before changes
  - `slice` — you write one core piece yourself
  - `quiz` — explain the agent’s diff
  - `journal` — 5–10 line end-of-session path notes

Coding file: `<installed-skill-root>/tmp/solution.py` (open whatever path your agent installed `repo-drills` into).
