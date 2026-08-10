#!/usr/bin/env python3
"""Update repo-drills Elo ratings in elo.json."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
ELO_PATH = SKILL_DIR / "elo.json"

DIFFICULTY_RATING = {
    "easy": 1000,
    "medium": 1200,
    "hard": 1400,
    "expert": 1600,
}

RESULT_SCORE = {
    "fail": 0.0,
    "partial": 0.5,
    "pass": 1.0,
}

K_FACTOR = 32


def expected_score(player: float, opponent: float) -> float:
    return 1.0 / (1.0 + 10 ** ((opponent - player) / 400.0))


def load_elo() -> dict:
    with ELO_PATH.open() as f:
        return json.load(f)


def save_elo(data: dict) -> None:
    with ELO_PATH.open("w") as f:
        json.dump(data, f, indent=2)
        f.write("\n")


def update(
    aspect: str,
    difficulty: str,
    result: str,
    *,
    repo: str | None,
    language: str,
    problem_id: str | None,
    note: str | None,
) -> dict:
    if aspect not in (
        "implementation",
        "debugging",
        "concurrency",
        "scaling",
        "code_reading",
        "decomposition",
        "data_structures",
        "api_design",
    ):
        raise SystemExit(f"unknown aspect: {aspect}")
    if difficulty not in DIFFICULTY_RATING:
        raise SystemExit(f"unknown difficulty: {difficulty}")
    if result not in RESULT_SCORE:
        raise SystemExit(f"unknown result: {result}")

    data = load_elo()
    aspect_data = data["aspects"][aspect]
    before = float(aspect_data["elo"])
    opponent = float(DIFFICULTY_RATING[difficulty])
    score = RESULT_SCORE[result]
    exp = expected_score(before, opponent)
    delta = round(K_FACTOR * (score - exp))
    after = before + delta
    now = datetime.now(timezone.utc).isoformat()

    aspect_data["elo"] = after
    aspect_data["games"] = int(aspect_data.get("games", 0)) + 1
    aspect_data["last_practiced"] = now
    data["updated_at"] = now
    data["history"].append(
        {
            "ts": now,
            "aspect": aspect,
            "difficulty": difficulty,
            "result": result,
            "delta": delta,
            "elo_before": before,
            "elo_after": after,
            "repo": repo,
            "language": language,
            "problem_id": problem_id,
            "note": note,
        }
    )
    save_elo(data)
    return {
        "aspect": aspect,
        "elo_before": before,
        "elo_after": after,
        "delta": delta,
        "expected": round(exp, 3),
        "score": score,
    }


def show_stats() -> None:
    data = load_elo()
    print(f"default_language: {data.get('default_language', 'python')}")
    print(f"updated_at: {data.get('updated_at')}")
    print()
    rows = sorted(
        data["aspects"].items(),
        key=lambda item: (item[1].get("last_practiced") is not None, item[1]["elo"]),
    )
    print(f"{'aspect':<18} {'elo':>7} {'games':>6}  last_practiced")
    for name, meta in rows:
        print(
            f"{name:<18} {meta['elo']:>7.0f} {meta.get('games', 0):>6}  "
            f"{meta.get('last_practiced') or '-'}"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    stats = sub.add_parser("stats", help="Print current Elo table")
    stats.set_defaults(fn=lambda _: show_stats())

    upd = sub.add_parser("update", help="Apply one graded drill result")
    upd.add_argument("--aspect", required=True)
    upd.add_argument("--difficulty", required=True, choices=sorted(DIFFICULTY_RATING))
    upd.add_argument("--result", required=True, choices=sorted(RESULT_SCORE))
    upd.add_argument("--repo", default=None)
    upd.add_argument("--language", default="python")
    upd.add_argument("--problem-id", default=None)
    upd.add_argument("--note", default=None)

    def run_update(args: argparse.Namespace) -> None:
        out = update(
            args.aspect,
            args.difficulty,
            args.result,
            repo=args.repo,
            language=args.language,
            problem_id=args.problem_id,
            note=args.note,
        )
        print(json.dumps(out, indent=2))

    upd.set_defaults(fn=run_update)

    args = parser.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
