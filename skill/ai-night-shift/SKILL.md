---
name: ai-night-shift
description: Keeps AI agents working unattended without losing progress or sitting idle. A Markdown queue of orders, a status file with stamped handoff lines, and a stale check. Use when an agent runs in scheduled sessions (overnight, cron, a supervisor) or when work must survive a session that stops.
---

# ai-night-shift: unattended agent work that never stalls

Standard library Python only. Script: `scripts/night_shift.py`.

## Files
- Queue (`queue.md`): sections `## ORDER N - title` are open, `## DONE N - title` are finished. A title with `PRIORITY` goes first.
- Status (`status.md`): the top line is the newest `HANDOFF (YYYY-MM-DD HH:MM): where I stopped and the next step`.

## Loop for every session
1. Read the newest handoff in `status.md`, then run `python scripts/night_shift.py open queue.md`.
2. Do the first open order (priority first). Never ask the user a question: pick the safest path and record the choice and the reason.
3. After EACH step: `python scripts/night_shift.py handoff status.md "stopped at X, next Y"`. A session can end at any moment; the handoff is how the next one continues.
4. Finished order: `python scripts/night_shift.py done queue.md N`.
5. Waiting on a long process? Do another open order meanwhile; if none, stamp a handoff saying where the result will appear and end the session. Never sleep waiting.
6. Anything that needs a human (money, password, irreversible action) goes in the handoff as NEEDS HUMAN, and you continue with other work.

## Supervisor check
`python scripts/night_shift.py stale status.md --max-min 30` exits 1 when no handoff was stamped in time. A running process is not proof of progress; a fresh handoff is.

## Rules
- Change the user's files only through the script; never delete orders.
- Do not send queue or status contents outside the user's computer.
