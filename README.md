# anti-atrophy

Personal Cursor skills to keep coding sharp while using AI agents.

| Skill | Purpose |
|-------|---------|
| `repo-drills` | Codebase-grounded Python drills → write in `tmp/solution.py` → tests → Elo → Big O + optimize |
| `anti-atrophy-coach` | Work-session coach: path trace, own-a-slice, post-diff quiz |

## Install (Cursor)

Skills load from `~/.agents/skills/`. From this repo:

```bash
git clone https://github.com/shreyansh232/anti-atrophy.git ~/anti-atrophy
mkdir -p ~/.agents/skills
ln -sfn ~/anti-atrophy/repo-drills ~/.agents/skills/repo-drills
ln -sfn ~/anti-atrophy/anti-atrophy-coach ~/.agents/skills/anti-atrophy-coach
```

## Usage

In Cursor chat:

- `repo-drills` — start a coding drill (default Python)
- `grade this` — run tests on `repo-drills/tmp/solution.py`, update Elo, then Big O + optimize
- `show elo` — print ratings
- `anti-atrophy-coach` — coach a real work task

Coding file: `~/anti-atrophy/repo-drills/tmp/solution.py` (same path via the symlink).
