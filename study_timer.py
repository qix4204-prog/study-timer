#!/usr/bin/env python3
"""A small Pomodoro-style study timer.

Examples:
    python3 study_timer.py start --minutes 25 --label "Python practice"
    python3 study_timer.py today
"""

import argparse
import json
import time
from datetime import date, datetime
from pathlib import Path

DEFAULT_LOG = Path("study_log.jsonl")


def append_record(log_path: Path, label: str, minutes: float, completed: bool) -> None:
    record = {
        "date": date.today().isoformat(),
        "finished_at": datetime.now().isoformat(timespec="seconds"),
        "label": label,
        "minutes": minutes,
        "completed": completed,
    }
    with log_path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")


def start_timer(args: argparse.Namespace) -> None:
    seconds = args.minutes * 60
    print(f"Focus: {args.label} ({args.minutes:g} minutes)")
    print("Press Ctrl+C to stop early.")
    completed = True
    try:
        time.sleep(seconds)
    except KeyboardInterrupt:
        completed = False
        print("\nStopped early.")
    append_record(Path(args.log), args.label, args.minutes, completed)
    print("Done. Session saved." if completed else "Partial session saved.")


def show_today(args: argparse.Namespace) -> None:
    log_path = Path(args.log)
    if not log_path.exists():
        print("No study sessions recorded yet.")
        return

    today = date.today().isoformat()
    total = 0.0
    count = 0
    for line in log_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        record = json.loads(line)
        if record.get("date") == today and record.get("completed"):
            total += float(record.get("minutes", 0))
            count += 1
    print(f"Today: {count} completed session(s), {total:g} minutes total.")


def main() -> None:
    parser = argparse.ArgumentParser(description="A small study timer.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    start = subparsers.add_parser("start", help="Start a focus session")
    start.add_argument("--minutes", type=float, default=25)
    start.add_argument("--label", default="Focus")
    start.add_argument("--log", default=str(DEFAULT_LOG))
    start.set_defaults(func=start_timer)

    today = subparsers.add_parser("today", help="Show today's completed sessions")
    today.add_argument("--log", default=str(DEFAULT_LOG))
    today.set_defaults(func=show_today)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
