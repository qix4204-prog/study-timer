# study-timer

A small Pomodoro-style focus timer written in Python using only the standard library.

I made it as a Python learning project and a practical tool for study sessions.

## Usage

Start a 25-minute session:

```bash
python3 study_timer.py start --minutes 25 --label "Python practice"
```

Show today's completed sessions:

```bash
python3 study_timer.py today
```

Sessions are saved to `study_log.jsonl` in the current folder.
