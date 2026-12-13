Português: [README.pt-BR.md](README.pt-BR.md) | English

# ai-night-shift

Keeps AI agents working unattended without losing progress or sitting idle.

It came from a real failure: agent sessions ran on a schedule, hit their time or cost limit mid-task, and the next session started from zero. Two rules fixed it: every step ends with a stamped handoff line, and a supervisor judges a session by a fresh handoff, never by "the process is alive".

## What it does

- Reads a Markdown queue (`## ORDER N`) and lists the open orders, priority first.
- Marks an order done (`## DONE N`).
- Stamps a `HANDOFF (date time): where I stopped, next step` line at the top of a status file.
- `stale` exits 1 when no handoff was stamped in time, so a supervisor can act.

Python 3.9+, standard library only. It never touches the network.

## Install and use

```
git clone https://github.com/lucianatimnordeste-gif/ai-night-shift
cd ai-night-shift
python night_shift.py open exemplos/queue.md
python night_shift.py handoff exemplos/status.md "stopped at step 2, next: run tests"
python night_shift.py stale exemplos/status.md --max-min 30
python night_shift.py done exemplos/queue.md 1
```

## Use it with Claude

The skill is one file: `ai-night-shift-skill.zip` at the root of this repository.

- **Claude in the browser or desktop app:** Customize > Skills > + Add, upload the ZIP. "Code execution and file creation" must be on in Settings > Capabilities.
- **Claude Code:** unzip and put the `ai-night-shift` folder inside `~/.claude/skills/`.

Then tell the agent: "work the queue with ai-night-shift". This setup is a one-time step.

## Test it

```
pip install pytest
python -m pytest tests
```

MIT license.
