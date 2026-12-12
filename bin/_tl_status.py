"""Project status model + renderers (text and a self-contained STATUS.html). Standard library only."""
import html, json, os, re
from _tl_common import PLUGIN_ROOT, now, parse_ts, read_frontmatter, read_jsonl, read_runs, run_cost
from _tl_md import inline

# id, folder, has_gate, {lang: (name, what you decide at the gate)}
STAGES = [
    ("S0", "00-intake", True, {"en": ("Intake & data rules", "Approve data rules and project context"),
                               "tr": ("Başlangıç ve veri kuralları", "Veri kurallarını ve proje bağlamını onayla")}),
    ("S1", "01-data", True, {"en": ("Data prep", "Check the analysis script and cleaning log"),
                             "tr": ("Veri hazırlığı", "Analiz scriptini ve temizlik kaydını kontrol et")}),
    ("S2", "02-synthesis", True, {"en": ("Synthesis", "Decide what is in and out of scope"),
                                  "tr": ("Sentez", "Kapsama neyin girip girmeyeceğine karar ver")}),
    ("S3", "03-concepts", False, {"en": ("Benchmark & explore", "No gate: directions and new ideas go to selection"),
                                  "tr": ("Benchmark ve keşif", "Onay yok: yönler ve yeni fikirler seçim aşamasına gider")}),
    ("S4", "04-selection", True, {"en": ("Choose a direction", "Pick the direction to build and the new ideas to take"),
                                  "tr": ("Yön seçimi", "Hangi yönle devam edileceğini ve hangi yeni fikirlerin alınacağını seç")}),
    ("S4b", "04b-visual", True, {"en": ("Brand & visual language", "Choose the brand (if new) and one visual language (tokens)"),
                                 "tr": ("Marka ve görsel dil", "Markayı (yeniyse) ve görsel dili (token setini) seç")}),
    ("S5", "05-spec", True, {"en": ("IA, flows, states, edge cases", "Approve the IA; prune or add states and edge cases"),
                             "tr": ("Bilgi mimarisi, akışlar, durumlar, uç durumlar", "Bilgi mimarisini onayla; durumları ve uç durumları ayıkla veya ekle")}),
    ("S6", "06-copy", True, {"en": ("Copy", "Approve tone and accuracy"),
                             "tr": ("Metinler", "Ton ve doğruluğu onayla")}),
    ("S7", "07-prototype", True, {"en": ("Prototype", "Review visuals and interactions"),
                                  "tr": ("Prototip", "Görsel ve etkileşimleri incele")}),
    ("S8", "08-usertest", True, {"en": ("Synthetic pre-test", "Decide which findings to act on"),
                                 "tr": ("Sentetik ön test", "Hangi bulgulara göre hareket edileceğine karar ver")}),
    ("S9", "09-review", True, {"en": ("Review & QA", "Accept, fix or defer each finding"),
                               "tr": ("İnceleme ve QA", "Her bulguyu kabul et, düzelt ya da ertele")}),
    ("S10", "10-handoff", True, {"en": ("Handoff & package", "Choose the package, then the final read"),
                                 "tr": ("Teslim ve çıktı paketi", "Paketi seç, sonra son okuma")}),
    ("S11", "11-retro", False, {"en": ("Retrospective", "No gate; asks about a walkthrough video first"),
                                "tr": ("Retrospektif", "Onay yok; önce walkthrough videoyu sorar")}),
]
UI = {
    "en": {"preflight": "Before {sid}: decide the tools", "pf_S3": "How should the directions be explored (text, code sketches, design tool)?",
           "pf_S7": "Accept or change the prototype toolchain: design system, stack, where design lives, preview link.", "ds": "Design system", "wb": "Design tool",
           "title": "Project status", "now": "Now", "waiting": "Waiting for your decision", "next": "Next",
           "done": "Done", "review": "Waiting for you", "todo": "Not started", "off": "Off", "drafted": "Drafted",
           "stages": "Stages", "gate": "Your decision", "outputs": "Outputs", "decisions": "Recent decisions",
           "questions": "Open questions", "runs": "Agent runs", "none": "None yet", "updated": "Updated",
           "profile": "Profile", "all_done": "All enabled stages are done.", "cmd": "Type",
           "ai_errors": "AI errors caught", "of": "of", "review_page": "Review", "open_review": "Open the review",
           "journey": "Journey", "active": "Active time", "runs_cost": "Agent runs", "est": "est.", "overridden": "overridden",
           "open_now": "open now", "in_approved": "in finished stages", "no_run": "No agent run logged: did this stage run in the main session?",
           "theme": "Switch light or dark", "dec_tile": "Decisions", "stack": "Stack", "platform": "Platform", "stages_done": "stages done", "ask": "Ask", "who": {"users": "Clarify with users", "stakeholders": "Clarify with stakeholders", "team": "Settle in the team", "untagged": "Not tagged"}, "as_of": "Snapshot", "logs_until": "Logs up to",
           "phases": ["Understand", "Shape", "Build and check", "Hand off"],
           "short": {"S0": "Intake", "S1": "Data", "S2": "Synthesis", "S3": "Explore", "S4": "Choose", "S4b": "Visual",
                     "S5": "IA & flows", "S6": "Copy", "S7": "Prototype", "S8": "Pre-test", "S9": "Review", "S10": "Handoff", "S11": "Retro"},
           "plat": {"mobile-app": "Mobile app", "web-app": "Web app", "website": "Website", "desktop": "Desktop app",
                    "tablet": "Tablet", "wearable": "Wearable", "responsive": "Responsive", "other": "Other"}},
    "tr": {"preflight": "{sid} öncesi: araçlara karar ver", "pf_S3": "Yönler nasıl keşfedilsin (metin, kod eskizi, tasarım aracı)?",
           "pf_S7": "Prototip araç setini kabul et ya da değiştir: tasarım sistemi, teknoloji, tasarımın nerede duracağı, önizleme linki.", "ds": "Tasarım sistemi", "wb": "Tasarım aracı",
           "title": "Proje durumu", "now": "Şu an", "waiting": "Kararını bekliyor", "next": "Sıradaki",
           "done": "Tamamlandı", "review": "Seni bekliyor", "todo": "Başlamadı", "off": "Kapalı", "drafted": "Taslak hazır",
           "stages": "Aşamalar", "gate": "Senin kararın", "outputs": "Çıktılar", "decisions": "Son kararlar",
           "questions": "Açık sorular", "runs": "Agent çalışmaları", "none": "Henüz yok", "updated": "Güncellendi",
           "profile": "Profil", "all_done": "Açık olan tüm aşamalar tamamlandı.", "cmd": "Yaz",
           "ai_errors": "Yakalanan AI hataları", "of": "/", "review_page": "İnceleme", "open_review": "İncelemeyi aç",
           "journey": "Yolculuk", "active": "Aktif süre", "runs_cost": "Agent çalışmaları", "est": "tahmini", "overridden": "AI'den farklı",
           "open_now": "şu an açık", "in_approved": "biten aşamalarda", "no_run": "Agent çalışması kaydı yok: bu aşama ana oturumda mı çalıştı?",
           "theme": "Açık ya da koyu tema", "dec_tile": "Kararlar", "stack": "Teknoloji", "platform": "Platform", "stages_done": "aşama tamam", "ask": "Kime", "who": {"users": "Kullanıcılarla netleştir", "stakeholders": "Paydaşlarla netleştir", "team": "Ekipte karar ver", "untagged": "Etiketsiz"}, "as_of": "Anlık görüntü", "logs_until": "Kayıtlar şu ana kadar",
           "phases": ["Anla", "Şekillendir", "Kur ve kontrol et", "Teslim et"],
           "short": {"S0": "Başlangıç", "S1": "Veri", "S2": "Sentez", "S3": "Keşif", "S4": "Seçim", "S4b": "Görsel dil",
                     "S5": "IA ve akışlar", "S6": "Metinler", "S7": "Prototip", "S8": "Ön test", "S9": "İnceleme", "S10": "Teslim", "S11": "Retro"},
           "plat": {"mobile-app": "Mobil uygulama", "web-app": "Web uygulaması", "website": "Web sitesi", "desktop": "Masaüstü uygulama",
                    "tablet": "Tablet", "wearable": "Giyilebilir", "responsive": "Duyarlı (her ekran)", "other": "Diğer"}},
}


def read_config(p):
    """Two-level reader for method.config.yaml: {'profile': 'lite', 'stages': {'S0-intake': 'on'}, ...}."""
    cfg, section = {}, None
    path = os.path.join(p, "method.config.yaml")
    if not os.path.exists(path):
        return cfg
    for line in open(path):
        m = re.match(r"^(\s*)([A-Za-z0-9_.-]+):\s*([^#]*?)\s*(#.*)?$", line.rstrip("\n"))
        if not m:
            continue
        indent, k, v = m.group(1), m.group(2), m.group(3).strip('"')
        if indent == "":
            section = k
            if v:
                cfg[k] = v
            else:
                cfg.setdefault(k, {})
        elif indent == "  " and isinstance(cfg.get(section), dict):
            cfg[section][k] = v
    return cfg


def ui_lang(cfg):
    lang = (cfg.get("language") or {}).get("conversation", "auto")
    return lang if lang in UI else "en"


def stage_enabled(cfg, sid):
    for k, v in (cfg.get("stages") or {}).items():
        if k.split("-")[0] == sid:
            return v.lower() not in ("off", "false", "no")
    if sid == "S4b":  # optional stage: missing from older configs, runs only for a new visual language
        return (cfg.get("design_system") or {}).get("source") == "new"
    return True


def artifacts(p, folder):
    out = []
    for dirpath, dirs, files in os.walk(os.path.join(p, folder)):
        dirs[:] = [d for d in dirs if d not in ("node_modules", ".git", "dist", "build")]
        for f in sorted(files):
            if f.endswith((".md", ".yaml", ".yml")):
                fm = read_frontmatter(os.path.join(dirpath, f))
                if fm and fm.get("status"):
                    out.append({"path": os.path.relpath(os.path.join(dirpath, f), p),
                                "version": fm.get("version", "?"), "status": fm.get("status")})
    return out




PHASES = [["S0", "S1", "S2"], ["S3", "S4", "S4b", "S5", "S6"], ["S7", "S8", "S9"], ["S10", "S11"]]
STAGE_AGENTS = {"S0": ["tl-intake"], "S1": ["tl-data-prep"], "S2": ["tl-synthesis"], "S3": ["tl-explorer"],
                "S4": ["tl-critic"], "S4b": ["tl-visual"], "S5": ["tl-spec"], "S6": ["tl-copywriter"],
                "S7": ["tl-prototyper"], "S8": ["tl-persona-builder", "tl-persona-tester", "tl-aggregator"],
                "S9": ["tl-reviewer"], "S10": ["tl-handoff"], "S11": ["tl-retro"]}


def plugin_version():
    try:
        return json.load(open(os.path.join(PLUGIN_ROOT, ".claude-plugin", "plugin.json"))).get("version", "?")
    except (OSError, ValueError):
        return "?"


QUESTION = re.compile(r"\[NEEDS CLARIFICATION\s*(?:\((users|stakeholders|team)\))?:?\s*([^\]]*)\]", re.I)


def model(p, until=None):
    cfg = read_config(p)
    rows = []
    for sid, folder, has_gate, names in STAGES:
        arts = [a for a in artifacts(p, folder) if a["status"] != "superseded"]
        if not stage_enabled(cfg, sid):
            state = "off"
        elif not arts:
            state = "todo"
        elif all(a["status"] == "approved" for a in arts):
            state = "done"
        elif not has_gate:
            state = "drafted"
        else:
            state = "review"
        rows.append({"id": sid, "folder": folder, "gate": has_gate, "names": names, "state": state, "artifacts": arts})
    for i, r in enumerate(rows):  # a stage without a gate is done once a later stage has started
        if r["state"] == "drafted" and any(x["state"] in ("done", "review", "drafted") for x in rows[i + 1:]):
            r["state"] = "done"
    current = next((r for r in rows if r["state"] == "review"), None)
    nxt = next((r for r in rows if r["state"] == "todo"), None)
    if nxt and current is None:
        nxt["state"] = "next"
    questions = []  # (path, question, stage id, open now, who)
    for r in rows:
        for a in r["artifacts"]:
            for line in open(os.path.join(p, a["path"]), errors="ignore"):
                for who, q in QUESTION.findall(line):
                    questions.append((a["path"], q.strip(), r["id"], r["state"] not in ("done", "off"), who.lower() or "untagged"))
    decisions = read_jsonl(os.path.join(p, "logs", "decisions.jsonl"), until)
    runs = read_runs(p, until)
    logged = {(x.get("agent") or "").split(":")[-1] for x in runs}
    tracked = any(x.get("agent_id") for x in runs)
    for r in rows:
        r["no_run"] = tracked and r["state"] in ("done", "review", "drafted") and not (set(STAGE_AGENTS[r["id"]]) & logged)
    return {"cfg": cfg, "rows": rows, "current": current, "next": nxt, "questions": questions,
            "decisions": decisions, "runs": runs}


def render_text(p):
    m = model(p)
    lang = ui_lang(m["cfg"])
    t = UI[lang]
    out = []
    for r in m["rows"]:
        out.append(f"{r['id']:>4}  {t[r['state']]:<18} {r['names'][lang][0]}" + ("   ! " + t["no_run"] if r["no_run"] else ""))
        for a in r["artifacts"]:
            out.append(f"        {a['path']}  v{a['version']}  {a['status']}")
    if m["current"]:
        out.append(f"\n{t['waiting']}: {m['current']['id']} – {m['current']['names'][lang][1]}")
    elif m["next"]:
        out.append(f"\n{t['next']}: {m['next']['id']} – {m['next']['names'][lang][0]}")
    errs = sum(1 for d in m["decisions"] if d.get("type") == "ai-error")
    open_q = sum(1 for q in m["questions"] if q[3])
    out.append(f"{t['decisions']}: {len(m['decisions'])} · {t['ai_errors']}: {errs} · {t['questions']}: {open_q} "
               f"{t['open_now']} ({len(m['questions']) - open_q} {t['in_approved']})")
    out.append(f"Throughline {plugin_version()}")
    return "\n".join(out)


# Icons: simple 24x24 stroke drawings made for this page.
_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
ICONS = {
    "S0": '<rect x="5" y="4" width="14" height="17" rx="2"/><rect x="9" y="2.5" width="6" height="3.5" rx="1"/><path d="M8.5 11h7M8.5 15h5"/>',
    "S1": '<path d="M4 20h16"/><rect x="5" y="11" width="3" height="7" rx=".5"/><rect x="10.5" y="6" width="3" height="12" rx=".5"/><rect x="16" y="13" width="3" height="5" rx=".5"/>',
    "S2": '<path d="M9.5 18h5M10.5 21h3"/><path d="M12 3a6 6 0 0 0-3.6 10.8c.7.5 1.1 1.3 1.1 2.2h5c0-.9.4-1.7 1.1-2.2A6 6 0 0 0 12 3z"/>',
    "S3": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
    "S4": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
    "S4b": '<path d="M12 3a9 9 0 1 0 0 18c1.2 0 1.8-.8 1.8-1.7 0-1.3-1-1.6-1-2.7 0-1 .8-1.6 1.8-1.6H17a4 4 0 0 0 4-4C21 6.6 17 3 12 3z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>',
    "S5": '<rect x="3" y="3.5" width="6" height="5" rx="1"/><rect x="15" y="3.5" width="6" height="5" rx="1"/><rect x="9" y="15.5" width="6" height="5" rx="1"/><path d="M9 6h6M6 8.5v4.5h6v2.5M18 8.5v4.5h-6"/>',
    "S6": '<path d="M5 6h14M5 11h10M5 16h12M5 20h6"/>',
    "S7": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    "S8": '<circle cx="9" cy="8" r="3"/><path d="M3.5 20c0-3.2 2.5-5.5 5.5-5.5s5.5 2.3 5.5 5.5"/><circle cx="17" cy="9" r="2.3"/><path d="M15.5 14.6c2.9-.3 5 1.7 5 4.9"/>',
    "S9": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21M7.8 10.6l1.9 1.9 3.6-3.7"/>',
    "S10": '<path d="M21 3L10.5 13.5"/><path d="M21 3l-6.5 18-4-7.5L3 9.5z"/>',
    "S11": '<path d="M3.5 12a8.5 8.5 0 1 0 2.5-6"/><path d="M3 3.5V8h4.5"/><path d="M12 7.5V12l3 2"/>',
    "mobile-app": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    "web-app": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/><circle cx="6" cy="6.5" r=".6" fill="currentColor"/><circle cx="8.3" cy="6.5" r=".6" fill="currentColor"/>',
    "website": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.6 5.7 3.6 9s-1.1 6.3-3.6 9c-2.5-2.7-3.6-5.7-3.6-9S9.5 5.7 12 3z"/>',
    "desktop": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8.5 20h7M12 16v4"/>',
    "tablet": '<rect x="4.5" y="2.5" width="15" height="19" rx="2"/><path d="M11 18.5h2"/>',
    "wearable": '<rect x="7" y="7" width="10" height="10" rx="3"/><path d="M9 7l.6-4h4.8l.6 4M9 17l.6 4h4.8l.6-4"/>',
    "responsive": '<rect x="2.5" y="5" width="13" height="10" rx="1.5"/><path d="M6 19h6"/><rect x="16.5" y="9" width="5" height="10" rx="1.2"/>',
    "other": '<path d="M12 2.5l8.5 4.8v9.4L12 21.5l-8.5-4.8V7.3z"/><path d="M3.5 7.3L12 12l8.5-4.7M12 12v9.5"/>',
    "palette": '<path d="M12 3a9 9 0 1 0 0 18c1.2 0 1.8-.8 1.8-1.7 0-1.3-1-1.6-1-2.7 0-1 .8-1.6 1.8-1.6H17a4 4 0 0 0 4-4C21 6.6 17 3 12 3z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>',
    "code": '<path d="M8.5 7L3.5 12l5 5M15.5 7l5 5-5 5"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>',
    "moon": '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "bot": '<rect x="4" y="8" width="16" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 10"/>',
    "alert": '<path d="M12 3l9.5 17h-19z"/><path d="M12 10v4.5M12 17.5h.01"/>',
    "help": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 0 1 4.9.7c0 1.7-2.4 2.1-2.4 3.8M12 17.5h.01"/>',
}
icon = lambda k: _SVG.format(ICONS.get(k, ICONS["other"]))
short = lambda s, n=90: s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "…"

LIGHT = ("--bg:#f5f6f8;--card:#fff;--ink:#14161a;--muted:#5d6472;--line:#e3e6eb;--soft:#f0f2f5;--accent:#4f46e5;"
         "--accentb:#eef0ff;--done:#15803d;--doneb:#dcfce7;--rev:#b45309;--revb:#fef3c7;--next:#1d4ed8;--nextb:#dbeafe;"
         "--off:#6b7280;--offb:#f1f2f4;--shadow:0 1px 2px rgba(16,24,40,.06),0 2px 8px rgba(16,24,40,.05)")
DARK = ("--bg:#0e1014;--card:#171a20;--ink:#e8eaee;--muted:#a1a8b5;--line:#2a2f38;--soft:#1e222a;--accent:#a5b4fc;"
        "--accentb:#262a4a;--done:#4ade80;--doneb:#143d26;--rev:#fbbf24;--revb:#43320c;--next:#93c5fd;--nextb:#172b4d;"
        "--off:#8b93a1;--offb:#22262e;--shadow:0 1px 2px rgba(0,0,0,.4)")
CSS = (":root{" + LIGHT + "}:root[data-theme=dark]{" + DARK + "}@media (prefers-color-scheme:dark){:root:not([data-theme=light]){"
       + DARK + "}}" + """
*{box-sizing:border-box}html{color-scheme:light dark}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{max-width:1040px;margin:0 auto;padding:28px 20px 64px}h1{font-size:28px;line-height:1.2;margin:2px 0 10px;letter-spacing:-.01em}
.lede{margin:-4px 0 12px;max-width:68ch;color:var(--muted);font-size:15px;line-height:1.5}
h2{font-size:17px;margin:34px 0 12px}a{color:var(--accent)}code{background:var(--soft);padding:1px 6px;border-radius:5px;font-size:13px}
svg{width:18px;height:18px;flex:none}.meta{color:var(--muted);font-size:13px}
.top{display:flex;justify-content:space-between;align-items:flex-start;gap:16px}
.kicker{display:flex;align-items:center;gap:8px;color:var(--muted);font-size:13px;font-weight:600;letter-spacing:.02em}
.kicker .logo{width:22px;height:22px;border-radius:6px;background:var(--accent);color:var(--card);display:grid;place-items:center}
.kicker .logo svg{width:14px;height:14px}
.theme{border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:999px;width:40px;height:40px;
display:grid;place-items:center;cursor:pointer;box-shadow:var(--shadow)}.theme:hover{border-color:var(--accent)}
.theme .moon{display:none}:root[data-theme=dark] .theme .sun{display:none}:root[data-theme=dark] .theme .moon{display:block}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]) .theme .sun{display:none}:root:not([data-theme=light]) .theme .moon{display:block}}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chip{display:inline-flex;align-items:center;gap:6px;background:var(--card);
border:1px solid var(--line);border-radius:999px;padding:4px 12px 4px 9px;font-size:13px;box-shadow:var(--shadow)}
.chip svg{width:16px;height:16px;color:var(--accent)}.chip b{font-weight:600}.chip.plat{background:var(--accentb);border-color:transparent}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px;box-shadow:var(--shadow)}
.journey{margin-top:20px}.journey-head{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:6px}
.journey-head h2{margin:0}.pct{font-size:13px;color:var(--muted)}.pct b{color:var(--ink);font-size:15px}
.phases{display:flex;gap:8px;overflow-x:auto;padding:10px 2px 4px}.phase{flex:auto;min-width:fit-content}
.phase h3{font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);margin:0 0 10px;padding:0 4px;
border-bottom:2px solid var(--line);padding-bottom:6px}.phase.on h3{border-bottom-color:var(--accent);color:var(--accent)}
.steps{display:flex}.step{flex:1;min-width:62px;display:flex;flex-direction:column;align-items:center;gap:5px;text-decoration:none;
color:inherit;position:relative;padding:0 2px}.step::before{content:"";position:absolute;top:21px;right:50%;width:100%;height:3px;
background:var(--line);z-index:0}.step:first-child::before{display:none}.step.done::before,.step.review::before{background:var(--done)}
.dot{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:var(--card);border:2px solid var(--line);
color:var(--muted);position:relative;z-index:1;transition:transform .15s}.step:hover .dot{transform:scale(1.07)}.dot svg{width:20px;height:20px}
.step.done .dot{background:var(--done);border-color:var(--done);color:var(--card)}
.step.review .dot{border-color:var(--rev);color:var(--rev);background:var(--revb);box-shadow:0 0 0 0 var(--rev);animation:pulse 2.2s infinite}
.step.next .dot{border-color:var(--next);color:var(--next);border-style:dashed}.step.off{opacity:.4}.step.off .dot{border-style:dotted}
.badge{position:absolute;right:-3px;bottom:-3px;width:18px;height:18px;border-radius:50%;font-size:11px;font-weight:800;display:grid;
place-items:center;border:2px solid var(--card)}.done .badge{background:var(--card);color:var(--done)}.review .badge{background:var(--rev);color:var(--card)}
.slabel{font-size:12px;font-weight:600;text-align:center;line-height:1.25}.sstate{font-size:11px;color:var(--muted)}
.review .sstate{color:var(--rev);font-weight:700}.next .sstate{color:var(--next);font-weight:600}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(217,119,6,.45)}70%{box-shadow:0 0 0 10px rgba(217,119,6,0)}100%{box-shadow:0 0 0 0 rgba(217,119,6,0)}}
@media (prefers-reduced-motion:reduce){.step.review .dot{animation:none}.step:hover .dot{transform:none}}
.now{margin-top:16px;border-left:6px solid var(--rev);display:flex;gap:16px;align-items:flex-start}.now .big{width:46px;height:46px;border-radius:12px;
display:grid;place-items:center;background:var(--revb);color:var(--rev);flex:none}.now .big svg{width:24px;height:24px}
.now.next{border-left-color:var(--next)}.now.next .big{background:var(--nextb);color:var(--next)}
.now.alldone{border-left-color:var(--done)}.now.alldone .big{background:var(--doneb);color:var(--done)}.now h2{margin:0 0 4px}.now p{margin:4px 0}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-top:16px}
.tile{display:flex;gap:12px;align-items:center}.tile .ic{width:38px;height:38px;border-radius:10px;display:grid;place-items:center;background:var(--accentb);color:var(--accent);flex:none}
.tile .v{font-size:20px;font-weight:700;line-height:1.1}.tile .l{font-size:12px;color:var(--muted)}.tile .s{font-size:12px;color:var(--muted)}
.tile.warn .ic{background:var(--revb);color:var(--rev)}.tile.good .ic{background:var(--doneb);color:var(--done)}
ol.stages{list-style:none;padding:0;margin:0;display:grid;gap:10px}
ol.stages>li{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;display:grid;box-shadow:var(--shadow);
grid-template-columns:52px 1fr auto;gap:4px 14px;align-items:start;scroll-margin-top:16px}
ol.stages>li:target{outline:2px solid var(--accent)}.ico{display:flex;flex-direction:column;align-items:center;gap:3px}
.ico .dot{width:38px;height:38px}.ico .dot svg{width:18px;height:18px}.sid{font-size:11px;font-weight:700;color:var(--muted)}
li.done .ico .dot{background:var(--doneb);border-color:transparent;color:var(--done)}li.review .ico .dot{background:var(--revb);border-color:var(--rev);color:var(--rev)}
li.next .ico .dot{border-color:var(--next);color:var(--next);border-style:dashed}
.name{font-weight:650;font-size:16px;align-self:center}.gate{color:var(--muted);font-size:13px}
.pill{font-size:12px;font-weight:650;padding:3px 10px;border-radius:999px;white-space:nowrap;align-self:center}
.done .pill{background:var(--doneb);color:var(--done)}.review .pill{background:var(--revb);color:var(--rev)}.next .pill{background:var(--nextb);color:var(--next)}
.drafted .pill{background:var(--doneb);color:var(--done)}.todo .pill,.off .pill{background:var(--offb);color:var(--off)}li.off{opacity:.55}
ol.stages>li.review{border:2px solid var(--rev)}
.rb{grid-column:2/4;display:grid;gap:8px}.sum{margin:0;font-size:14px}
.decs{list-style:none;margin:0;padding:0;font-size:13px;color:var(--muted)}.decs li{margin:3px 0;display:flex;gap:6px}.decs strong{color:var(--ink);font-weight:600}
.ok{color:var(--done);font-weight:700}.arrow{color:var(--muted)}
.acts{display:flex;flex-wrap:wrap;gap:10px;align-items:center;font-size:13px}
.who{display:inline-block;white-space:nowrap;padding:1px 8px;border-radius:999px;font-size:12px;font-weight:600;background:rgba(127,127,127,.16)}.who.users{color:var(--accent)}.who.stakeholders{color:#b45309}
.btn{display:inline-flex;align-items:center;gap:6px;background:var(--accent);color:var(--card)!important;font-weight:600;text-decoration:none;padding:5px 12px;border-radius:8px}
.btn:hover{filter:brightness(1.1)}.err{background:var(--revb);color:var(--rev);font-weight:600;padding:3px 10px;border-radius:999px;font-size:12px}
.warnline{display:flex;gap:6px;align-items:center;font-size:12px;color:var(--rev)}.warnline svg{width:15px;height:15px}
.fl summary{cursor:pointer;color:var(--muted)}.files{font-size:13px;margin:6px 0 0;padding:0;list-style:none}.files a{color:inherit}
table{border-collapse:collapse;width:100%;font-size:13px}th,td{text-align:left;padding:7px 8px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--muted);font-weight:600}details.sec>summary{cursor:pointer;font-size:17px;font-weight:700;margin:30px 0 10px}
footer{margin-top:40px;color:var(--muted);font-size:12px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px}
@media (max-width:640px){h1{font-size:23px}ol.stages>li{grid-template-columns:44px 1fr}.pill{grid-column:2}.rb{grid-column:1/3}}
""")
THEME_JS = ("<script>(function(){var k='tl-theme',r=document.documentElement;try{var s=localStorage.getItem(k);if(s)r.dataset.theme=s}catch(e){}"
            "window.tlTheme=function(){var d=r.dataset.theme||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');"
            "var n=d==='dark'?'light':'dark';r.dataset.theme=n;try{localStorage.setItem(k,n)}catch(e){}}})();</script>")


def snapshot_name(label):
    slug = re.sub(r"[^a-z0-9]+", "-", str(label).lower()).strip("-") or "snapshot"
    return f"STATUS-{slug}.html"


def render_html(p, until=None, label=None):
    """STATUS.html; with `until`, a fixed snapshot of the logs up to that time in STATUS-<label>.html."""
    m = model(p, until)
    lang = ui_lang(m["cfg"])
    t, e = UI[lang], html.escape
    cfg = m["cfg"]
    proj = cfg.get("project") or {}
    title = proj.get("title") or proj.get("id") or "Throughline"
    desc = str(proj.get("description") or "").strip()
    lede = f'<p class="lede">{e(desc)}</p>' if desc else ""
    byid = {r["id"]: r for r in m["rows"]}
    enabled = [r for r in m["rows"] if r["state"] != "off"]
    done = sum(1 for r in enabled if r["state"] in ("done", "drafted"))
    pct = int(100 * done / len(enabled)) if enabled else 0
    wb, ds = cfg.get("workbench") or {}, cfg.get("design_system") or {}

    # Header chips: platform(s), design system, stack, profile.
    chips = []
    for pl in [x.strip() for x in str(proj.get("platform", "")).split(",") if x.strip()]:
        chips.append(f'<span class="chip plat">{icon(pl if pl in ICONS else "other")}<b>{e(t["plat"].get(pl, pl))}</b></span>')
    if ds.get("name") and ds.get("name") not in ("TBD", "none"):
        chips.append(f'<span class="chip">{icon("palette")}{t["ds"]}: <b>{e(str(ds["name"]))}</b></span>')
    if wb.get("stack") and wb.get("stack") not in ("decide-later", "none"):
        chips.append(f'<span class="chip">{icon("code")}{t["stack"]}: <b>{e(str(wb["stack"]))}</b></span>')
    chips.append(f'<span class="chip">{icon("layers")}{t["profile"]}: <b>{e(str(cfg.get("profile", "")))}</b></span>')

    # Journey: phases of stage dots.
    phase_html = []
    for name, ids in zip(t["phases"], PHASES):
        rs = [byid[i] for i in ids if i in byid and not (byid[i]["state"] == "off" and i == "S4b")]
        on = any(r["state"] in ("review", "next") for r in rs)
        steps = []
        for r in rs:
            badge = {"done": "✓", "drafted": "✓", "review": "!"}.get(r["state"], "")
            steps.append(f'<a class="step {r["state"]}" href="#{r["id"]}" title="{r["id"]} · {e(r["names"][lang][0])}: {t[r["state"]]}" '
                         f'aria-label="{r["id"]} {e(r["names"][lang][0])}: {t[r["state"]]}"><span class="dot">{icon(r["id"])}'
                         + (f'<span class="badge">{badge}</span>' if badge else "")
                         + f'</span><span class="slabel">{e(t["short"][r["id"]])}</span><span class="sstate">{r["id"]}'
                         + (f' · {t[r["state"]]}' if r["state"] in ("review", "next") else "") + "</span></a>")
        phase_html.append(f'<div class="phase{" on" if on else ""}"><h3>{e(name)}</h3><div class="steps">{"".join(steps)}</div></div>')

    # Now card.
    if m["current"]:
        c = m["current"]
        now_cls, big = "now", icon(c["id"])
        now_html = (f"<h2>{t['waiting']}: {c['id']} · {e(c['names'][lang][0])}</h2><p>{e(c['names'][lang][1])}.</p>"
                    + (f'<p><a class="btn" href="{c["folder"]}/review.html">{t["open_review"]} →</a></p>'
                       if os.path.exists(os.path.join(p, c["folder"], "review.html")) else "")
                    + f"<p class='meta'>{t['cmd']}: <code>/throughline:throughline gate {c['id']}</code></p>")
    elif m["next"] and ((m["next"]["id"] == "S3" and wb.get("explore_in", "decide-later") == "decide-later") or (
            m["next"]["id"] == "S7" and "decide-later" in (wb.get("stack", "decide-later"), ds.get("source", "decide-later")))):
        c = m["next"]
        now_cls, big = "now", icon("help")
        now_html = (f"<h2>{e(t['preflight'].format(sid=c['id']))}</h2><p>{e(t['pf_' + c['id']])}</p>"
                    f"<p class='meta'>{t['cmd']}: <code>/throughline:throughline next</code></p>")
    elif m["next"]:
        c = m["next"]
        now_cls, big = "now next", icon(c["id"])
        now_html = (f"<h2>{t['next']}: {c['id']} · {e(c['names'][lang][0])}</h2>"
                    f"<p class='meta'>{t['cmd']}: <code>/throughline:throughline next</code></p>")
    else:
        now_cls, big, now_html = "now alldone", icon("check"), f"<h2>{t['all_done']}</h2>"

    # Tiles.
    try:
        from _tl_time import compute, hm
        tm = compute(p, until=until)
        active = hm(tm["total"]["active_s"]) if tm["total"]["active_s"] else "–"
        ai_part = f"AI: {hm(tm['total']['ai_runs_s'])}"
        mark = parse_ts(proj.get("milestone"))
        if mark and not until:
            ai_part += f" · {proj.get('milestone_label') or mark.date()}: {hm(compute(p, until=mark)['total']['active_s'])}"
    except Exception:
        active, ai_part = "–", "–"
    costs = [run_cost(r) for r in m["runs"]]
    cost = sum(c for c in costs if c)
    errs = sum(1 for d in m["decisions"] if d.get("type") == "ai-error")
    over = sum(1 for d in m["decisions"] if d.get("ai_overridden"))
    open_q = [q for q in m["questions"] if q[3]]
    tiles = [
        ("clock", t["active"], active, ai_part, ""),
        ("bot", t["runs_cost"], str(len(m["runs"])), f"≈ USD {cost:.0f} {t['est']}" if cost else "", ""),
        ("check", t["dec_tile"], str(len(m["decisions"])),
         f"{over} {t['overridden']}" if over else "", "good"),
        ("alert", t["ai_errors"], str(errs), "", "warn" if errs else ""),
        ("help", t["questions"], str(len(open_q)),
         f"+{len(m['questions']) - len(open_q)} {t['in_approved']}" if len(m["questions"]) > len(open_q) else "", "warn" if open_q else ""),
    ]
    tile_html = "".join(f'<div class="card tile {cls}"><span class="ic">{icon(ic)}</span><div><div class="l">{e(lbl)}</div>'
                        f'<div class="v">{e(val)}</div>' + (f'<div class="s">{e(sub)}</div>' if sub else "") + "</div></div>"
                        for ic, lbl, val, sub, cls in tiles)

    # Stage rows.
    items = []
    for r in m["rows"]:
        files = "".join(f'<li><a href="{e(a["path"])}">{e(a["path"])}</a> · v{e(str(a["version"]))} · {e(a["status"])}</li>'
                        for a in r["artifacts"])
        rv = os.path.join(r["folder"], "review.html")
        has_rv = os.path.exists(os.path.join(p, rv))
        headline = ""
        try:
            headline = json.load(open(os.path.join(p, r["folder"], "review.json"), encoding="utf-8")).get("headline") or ""
        except (OSError, ValueError, AttributeError):
            pass
        sdecs = [d for d in m["decisions"] if str(d.get("stage", "")) == r["id"] or str(d.get("stage", "")).startswith(r["id"] + "-")]
        errs_n = sum(1 for d in sdecs if d.get("type") == "ai-error")
        made = [d for d in sdecs if d.get("type") != "ai-error"][-3:]
        dec_html = "".join(f'<li><span class="ok">✓</span><span>{e(str(d.get("title", "")))}'
                           + (f' <span class="arrow">→</span> <strong>{e(short(str(d.get("chosen", ""))))}</strong>' if d.get("chosen") else "")
                           + "</span></li>" for d in made)
        body = []
        if headline:
            body.append(f'<p class="sum">{inline(headline)}</p>')
        if dec_html:
            body.append(f'<ul class="decs">{dec_html}</ul>')
        if r["state"] not in ("done", "drafted") or not body:
            body.append(f'<span class="gate">{t["gate"]}: {e(r["names"][lang][1])}</span>')
        if r["no_run"]:
            body.append(f'<span class="warnline">{icon("alert")}{e(t["no_run"])}</span>')
        actions = []
        if has_rv:
            actions.append(f'<a class="btn" href="{rv}">{t["open_review"]} →</a>')
        if errs_n:
            actions.append(f'<span class="err">{t["ai_errors"]}: {errs_n}</span>')
        if files:
            actions.append(f'<details class="fl"><summary>{t["outputs"]} ({len(r["artifacts"])})</summary><ul class="files">{files}</ul></details>')
        items.append(f'<li id="{r["id"]}" class="{r["state"]}"><span class="ico"><span class="dot">{icon(r["id"])}</span>'
                     f'<span class="sid">{r["id"]}</span></span><span class="name">{e(r["names"][lang][0])}</span>'
                     f'<span class="pill">{t[r["state"]]}</span><div class="rb">{"".join(body)}'
                     + (f'<div class="acts">{"".join(actions)}</div>' if actions else "") + "</div></li>")

    dec_rows = "".join(f"<tr><td>{e(d['id'])}</td><td>{e(str(d.get('stage','')))}</td><td>{e(d.get('type',''))}</td>"
                       f"<td>{e(d.get('title',''))}</td><td>{e(str(d.get('chosen','')))}</td></tr>"
                       for d in m["decisions"][-8:][::-1])
    q_rows = "".join(f'<tr><td><span class="who {who}">{e(t["who"][who])}</span></td><td>{e(q)}</td><td>{e(sid)}</td><td>{e(f)}</td></tr>'
                     for f, q, sid, _, who in open_q[:20])
    by_who = [f"{t['who'][w]} {n}" for w in ("users", "stakeholders", "team", "untagged")
              for n in [sum(1 for q in open_q if q[4] == w)] if n]
    agg = {}
    for r in m["runs"]:
        k = (r.get("agent") or "?", r.get("resolved_model") or r.get("requested_model") or "?")
        a = agg.setdefault(k, [0, 0, 0, 0.0])
        a[0] += 1; a[1] += r.get("total_tokens") or 0; a[2] += (r.get("duration_ms") or 0) // 1000; a[3] += run_cost(r) or 0
    run_rows = "".join(f"<tr><td>{e(k[0])}</td><td>{e(k[1])}</td><td>{v[0]}</td><td>{v[1]:,}</td><td>{v[2] // 60}m {v[2] % 60:02d}s</td>"
                       f"<td>{v[3]:.2f}</td></tr>" for k, v in agg.items())
    table = lambda head, rows: (f"<table><thead><tr>{''.join(f'<th>{h}</th>' for h in head)}</tr></thead><tbody>{rows}</tbody></table>"
                                if rows else f"<p class='meta'>{t['none']}</p>")
    stamp = until.strftime("%Y-%m-%d %H:%M UTC") if until else ""
    kicker = f" · {t['as_of']}: {e(label or stamp)}" if until else ""
    refresh_tag = "" if until else '<meta http-equiv="refresh" content="20">'
    foot = f"{t['logs_until']}: {stamp}" if until else f"{t['updated']}: {now()}"
    doc = f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{refresh_tag}<title>{e(title)} · {t['title']}</title>{THEME_JS}<style>{CSS}</style></head><body><main>
<div class="top"><div><div class="kicker"><span class="logo">{icon("S5")}</span>Throughline · {t['title']}{kicker}</div>
<h1>{e(title)}</h1>{lede}<div class="chips">{''.join(chips)}</div></div>
<button class="theme" type="button" onclick="tlTheme()" title="{t['theme']}" aria-label="{t['theme']}"><span class="sun">{icon("sun")}</span><span class="moon">{icon("moon")}</span></button></div>
<section class="card journey" aria-labelledby="jh"><div class="journey-head"><h2 id="jh">{t['journey']}</h2>
<span class="pct" role="progressbar" aria-valuenow="{pct}" aria-valuemin="0" aria-valuemax="100"><b>{done}</b> {t['of']} {len(enabled)} {t['stages_done']}</span></div>
<div class="phases">{''.join(phase_html)}</div></section>
<section class="card {now_cls}" aria-label="{t['now']}"><span class="big">{big}</span><div><p class="meta">{t['now']}</p>{now_html}</div></section>
<div class="tiles">{tile_html}</div>
<h2>{t['stages']}</h2><ol class="stages">{''.join(items)}</ol>
<details class="sec"{' open' if open_q else ''}><summary>{t['questions']} ({len(open_q)} {t['open_now']}{''.join(' · ' + e(x) for x in by_who)})</summary>{table([t['ask'], '?', 'Stage', 'File'], q_rows)}</details>
<details class="sec"><summary>{t['decisions']}</summary>{table(['ID', 'Stage', 'Type', 'Title', 'Chosen'], dec_rows)}</details>
<details class="sec"><summary>{t['runs']}</summary>{table(['Agent', 'Model', 'Runs', 'Tokens', 'Time', 'USD (est.)'], run_rows)}</details>
<footer><span>Throughline {e(plugin_version())}</span><span>{foot}</span></footer>
</main></body></html>"""
    path = os.path.join(p, snapshot_name(label or stamp) if until else "STATUS.html")
    open(path, "w", encoding="utf-8").write(doc)
    return path


def refresh(p):
    """Best effort: never let a status render break the command that called it."""
    try:
        return render_html(p)
    except Exception:
        return None
