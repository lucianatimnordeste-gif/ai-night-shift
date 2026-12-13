#!/usr/bin/env python3
"""ai-night-shift: queue + status file for AI agents that work unattended.

The queue is a Markdown file with sections "## ORDER N - title" (open) and
"## DONE N - title" (finished). The status file keeps one stamped
"HANDOFF (YYYY-MM-DD HH:MM): ..." line at the top, so the next session
resumes where the previous one stopped. Standard library only.

  python night_shift.py open  queue.md              list open orders (priority first)
  python night_shift.py done  queue.md N             mark order N as done
  python night_shift.py handoff status.md "text"     stamp a handoff line at the top
  python night_shift.py stale status.md [--max-min 30]   exit 1 if no handoff in time
"""
import re, sys, argparse
from datetime import datetime, timedelta

OPEN = re.compile(r"^## (?:ORDER|ORDEM) (\d+)\b(.*)$")
STAMP = re.compile(r"^(?:HANDOFF|PASSAGEM) \((\d{4})-(\d\d)-(\d\d) (\d\d):(\d\d)\)")


def open_orders(text):
    """Return [(number, title, priority)] with priority orders first."""
    found = []
    for line in text.splitlines():
        m = OPEN.match(line)
        if m:
            title = m.group(2).strip(" -")
            found.append((int(m.group(1)), title, "PRIORITY" in title.upper() or "PRIORIDADE" in title.upper()))
    return sorted(found, key=lambda o: (not o[2], o[0]))


def mark_done(text, n):
    """Rename '## ORDER n' to '## DONE n'. Raises ValueError if n is not open."""
    pat = re.compile(r"^## (?:ORDER|ORDEM) %d\b" % n, re.M)
    if not pat.search(text):
        raise ValueError("order %d is not open" % n)
    return pat.sub("## DONE %d" % n, text, count=1)


def add_handoff(text, msg, now):
    stamp = "HANDOFF (%s): %s" % (now.strftime("%Y-%m-%d %H:%M"), msg.strip())
    lines = text.splitlines()
    head = lines[:1] if lines and lines[0].startswith("#") else []
    rest = lines[len(head):]
    return "\n".join(head + ["", stamp] + rest) + "\n"


def last_handoff(text):
    for line in text.splitlines():
        m = STAMP.match(line)
        if m:
            return datetime(*map(int, m.groups()))
    return None


def is_stale(text, now, max_min=30):
    """True when the newest handoff is older than max_min (or there is none)."""
    t = last_handoff(text)
    return t is None or now - t > timedelta(minutes=max_min)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd", choices=["open", "done", "handoff", "stale"])
    p.add_argument("file")
    p.add_argument("arg", nargs="?")
    p.add_argument("--max-min", type=int, default=30)
    a = p.parse_args(argv)
    text = open(a.file, encoding="utf-8").read()
    if a.cmd == "open":
        orders = open_orders(text)
        for n, title, pri in orders:
            print("%s%d  %s" % ("[PRIORITY] " if pri else "", n, title))
        if not orders:
            print("no open orders")
    elif a.cmd == "done":
        out = mark_done(text, int(a.arg))
        open(a.file, "w", encoding="utf-8").write(out)
        print("order %s marked done" % a.arg)
    elif a.cmd == "handoff":
        open(a.file, "w", encoding="utf-8").write(add_handoff(text, a.arg or "", datetime.now()))
        print("handoff stamped")
    else:
        stale = is_stale(text, datetime.now(), a.max_min)
        print("STALE: no handoff in %d min" % a.max_min if stale else "FRESH")
        return 1 if stale else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
