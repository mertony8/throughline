"""Active working time per stage from the logs. Used by tl-time (report) and STATUS.html (headline figure).

All timestamps go on one timeline: subagent runs (start and end), activity (human messages, main-session replies and
work minutes), decisions and manual clock marks. A gap between two events counts as active when it is at most the
break threshold or when an agent run covers it (a long run with nothing else logged is work, not a break). Every
other gap is a break, left out and listed."""
import datetime, os, re
from _tl_common import read_jsonl, read_runs

AGENT_STAGE = {"tl-intake": "S0", "tl-data-prep": "S1", "tl-synthesis": "S2", "tl-explorer": "S3",
               "tl-visual": "S4b", "tl-spec": "S5", "tl-copywriter": "S6", "tl-prototyper": "S7",
               "tl-persona-builder": "S8", "tl-persona-tester": "S8", "tl-reviewer": "S9", "tl-handoff": "S10",
               "tl-retro": "S11"}  # tl-critic and tl-aggregator serve several stages: they take the stage around them
ORDER = ["S0", "S1", "S2", "S3", "S4", "S4b", "S5", "S6", "S7", "S8", "S9", "S10", "S11"]


def ts(s):
    try:
        d = datetime.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)
    except (TypeError, ValueError):
        return None


def stage_of(s):
    m = re.match(r"^(S\d+b?)", str(s or ""))
    return m.group(1) if m and m.group(1) in ORDER else None


def hm(sec):
    m = int(round((sec or 0) / 60))
    return f"{m // 60}h {m % 60:02d}m" if m >= 60 else f"{m}m"


def union(intervals):
    total, cur_s, cur_e = 0.0, None, None
    for s, e in sorted(intervals):
        if cur_e is None or s > cur_e:
            if cur_e is not None:
                total += (cur_e - cur_s).total_seconds()
            cur_s, cur_e = s, e
        else:
            cur_e = max(cur_e, e)
    if cur_e is not None:
        total += (cur_e - cur_s).total_seconds()
    return total


def compute(p, break_minutes=30):
    L = lambda f: read_jsonl(os.path.join(p, "logs", f))
    gap_max = break_minutes * 60
    events, runs = [], []  # events: [time, stage or None, kind]; runs: [start, end, stage or None]
    for r in read_runs(p):
        end = ts(r.get("ts"))
        if not end:
            continue
        st = AGENT_STAGE.get((r.get("agent") or "").split(":")[-1])
        start = ts(r.get("start")) or end - datetime.timedelta(seconds=(r.get("duration_ms") or 0) / 1000)
        events += [[start, st, "run-start"], [end, st, "run-end"]]
        runs.append([start, end, st, (r.get("duration_ms") or 0) / 1000])
    activity = L("activity.jsonl")
    for e in activity:
        t = ts(e.get("ts"))
        if t:
            events.append([t, stage_of(e.get("stage")), e.get("event", "activity")])
    for d in L("decisions.jsonl"):
        t = ts(d.get("ts"))
        if t:
            events.append([t, stage_of(d.get("stage")), "decision"])
    clock = [(ts(c.get("ts")), c.get("event")) for c in L("clock.jsonl") if ts(c.get("ts"))]
    for t, kind in clock:
        events.append([t, None, "clock-" + str(kind)])
    events.sort(key=lambda x: x[0])

    # Untagged events (shared agents, backfilled activity, clock marks) take the stage of the next tagged event: work
    # leads to the decision that follows it. A clock-out takes the stage before it. Fallback: the other side.
    before, after, last = [None] * len(events), [None] * len(events), None
    for i, ev in enumerate(events):
        before[i], last = last, ev[1] or last
    last = None
    for i in range(len(events) - 1, -1, -1):
        after[i], last = last, events[i][1] or last
    for i, ev in enumerate(events):
        if not ev[1]:
            ev[1] = (before[i] or after[i]) if ev[2] == "clock-out" else (after[i] or before[i])
    for r in runs:
        if r[2] is None:
            r[2] = next((ev[1] for ev in events if ev[0] == r[1] and ev[2] == "run-end"), None)

    covered = lambda a, b: any(s <= a and e >= b for s, e, _, _ in runs)
    active, breaks, sittings = {}, [], 0
    if events:
        sittings = 1
        for (t0, s0, _), (t1, s1, _) in zip(events, events[1:]):
            g = (t1 - t0).total_seconds()
            if g <= gap_max or covered(t0, t1):
                k = s1 or s0  # a gap belongs to the stage of the event that ends it
                active[k] = active.get(k, 0) + g
            else:
                breaks.append((t0, t1, g))
                sittings += 1

    rows = []
    for st in ORDER + [None]:
        mine = [r for r in runs if r[2] == st]
        act, wall = active.get(st, 0), union([(s, e) for s, e, _, _ in mine])
        agent_s = sum(r[3] for r in mine)
        if act or wall:
            act = max(act, wall)
            rows.append({"stage": st or "unassigned", "active_s": round(act), "ai_runs_s": round(wall),
                         "agent_time_s": round(agent_s), "human_and_main_s": round(act - wall), "runs": len(mine)})
    tot = {k: sum(r[k] for r in rows) for k in ("active_s", "ai_runs_s", "agent_time_s", "human_and_main_s")}
    span = (events[-1][0] - events[0][0]).total_seconds() if events else 0

    clock_s, open_in = 0, None
    for t, kind in clock:
        if kind == "in":
            open_in = t
        elif kind == "out" and open_in:
            clock_s += (t - open_in).total_seconds()
            open_in = None
    return {"break_minutes": break_minutes, "stages": rows, "total": tot, "calendar_span_s": round(span),
            "breaks": [{"from": f.isoformat(), "to": t.isoformat(), "s": round(g)} for f, t, g in breaks],
            "sittings": sittings, "manual_clock_s": round(clock_s) if clock else None,
            "manual_clock_open": bool(open_in),
            "coverage": {"activity_log_from": min((str(e.get("ts")) for e in activity if e.get("ts")), default=None),
                         "first_event": events[0][0].isoformat() if events else None}}
