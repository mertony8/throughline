"""Shared helpers for Throughline commands. Python 3.9+, standard library only."""
import datetime, json, os, re, sys

PLUGIN_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAGE_DIRS = ["00-intake", "01-data", "02-synthesis", "03-concepts", "04-selection", "04b-visual", "05-spec", "06-copy",
              "07-prototype", "08-usertest", "09-review", "10-handoff", "11-retro"]
# USD per 1M tokens (input, output), Anthropic API list prices, checked 2026-12-06.
PRICES = {"claude-fable-5-2": (8.0, 40.0), "claude-opus-5-5": (4.0, 20.0),
          "claude-sonnet-5-5": (2.0, 10.0), "claude-haiku-5-5": (0.10, 0.50)}


def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()


def find_project(start=None):
    """Walk up from start until a directory with method.config.yaml is found."""
    d = os.path.abspath(start or os.getcwd())
    while True:
        if os.path.exists(os.path.join(d, "method.config.yaml")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            return None
        d = parent


def require_project():
    p = find_project()
    if not p:
        sys.exit("Not inside a Throughline project (no method.config.yaml found). Run tl-init first.")
    if os.path.exists(os.path.join(p, ".claude-plugin", "plugin.json")):
        sys.exit("Refusing to run inside the Throughline plugin repo.")
    return p


def read_runs(p, until=None):
    """logs/runs.jsonl with one entry per subagent: a run logged again after it grew replaces the earlier line.
    Lines from hooks before 0.9 (no agent_id: launch records, last-request tokens) are dropped once transcript-based
    lines exist, because the backfill covers the same runs completely."""
    out, seen = [], {}
    lines = read_jsonl(os.path.join(p, "logs", "runs.jsonl"), until)
    if any(r.get("agent_id") for r in lines):
        lines = [r for r in lines if r.get("agent_id")]
    for r in lines:
        k = r.get("agent_id")
        if k and k in seen:
            out[seen[k]] = r
        else:
            if k:
                seen[k] = len(out)
            out.append(r)
    return out


def run_cost(r):
    """Estimated USD at list prices: cache reads at 0.1x and cache writes at 1.25x the input price. None if unknown."""
    total, known = 0.0, False
    for m, u in (r.get("models_used") or {}).items():
        if m in PRICES and isinstance(u, dict):
            pin, pout = PRICES[m]
            total += (u.get("input", 0) * pin + u.get("output", 0) * pout + u.get("cache_read", 0) * pin * 0.1
                      + u.get("cache_write", 0) * pin * 1.25) / 1e6
            known = True
    return round(total, 4) if known else None


def parse_ts(s):
    try:
        d = datetime.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)
    except (TypeError, ValueError):
        return None


def read_jsonl(path, until=None):
    """All lines of a JSONL log; with `until` (a datetime), only entries whose ts is at or before it."""
    if not os.path.exists(path):
        return []
    with open(path) as f:
        rows = [json.loads(l) for l in f if l.strip()]
    if until is None:
        return rows
    return [r for r in rows if (parse_ts(r.get("ts")) or until) <= until]


def append_jsonl(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


FM = re.compile(r"^---\n(.*?)\n---\n", re.S)


def read_frontmatter(path):
    """Very small flat-key frontmatter reader (top-level 'key: value' lines only)."""
    try:
        text = open(path).read()
    except (UnicodeDecodeError, OSError):
        return None
    m = FM.search(text)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        if line and not line.startswith(" ") and ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.split("#", 1)[0].strip()
    return out
