import sys, os
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import night_shift as n

Q = "# Queue\n\n## ORDER 2 - normal\ntext\n\n## ORDER 5 - PRIORITY first\ntext\n\n## DONE 1 - old\n"
NOW = datetime(2026, 12, 12, 23, 0)


def test_priority_first_and_done_skipped():
    assert [o[0] for o in n.open_orders(Q)] == [5, 2]


def test_mark_done():
    out = n.mark_done(Q, 2)
    assert "## DONE 2" in out and [o[0] for o in n.open_orders(out)] == [5]


def test_mark_done_unknown_order_fails():
    try:
        n.mark_done(Q, 9)
        assert False
    except ValueError:
        pass


def test_handoff_goes_under_title_and_is_fresh():
    out = n.add_handoff("# Status\nold line\n", "stopped at step 2", NOW)
    assert out.splitlines()[:3] == ["# Status", "", "HANDOFF (2026-12-12 23:00): stopped at step 2"]
    assert not n.is_stale(out, datetime(2026, 12, 12, 23, 20))


def test_stale_after_limit_or_without_handoff():
    out = n.add_handoff("# Status\n", "x", NOW)
    assert n.is_stale(out, datetime(2026, 12, 12, 23, 45))
    assert n.is_stale("# Status\n", NOW)


def test_newest_handoff_counts_and_old_label_accepted():
    t = "# S\nPASSAGEM (2026-12-12 22:00): a\nHANDOFF (2026-12-12 20:00): b\n"
    assert n.last_handoff(t) == datetime(2026, 12, 12, 22, 0)
