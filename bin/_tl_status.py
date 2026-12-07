"""Project status model + renderers (text and a self-contained STATUS.html). Standard library only."""
import html, json, os, re
from _tl_common import now, read_frontmatter, read_jsonl
from _tl_md import inline

# id, folder, has_gate, {lang: (name, what you decide at the gate)}
STAGES = [
    ("S0", "00-intake", True, {"en": ("Intake & data rules", "Approve data rules and project context"),
                               "tr": ("Başlangıç ve veri kuralları", "Veri kurallarını ve proje bağlamını onayla")}),
    ("S1", "01-data", True, {"en": ("Data prep", "Check the analysis script and cleaning log"),
                             "tr": ("Veri hazırlığı", "Analiz scriptini ve temizlik kaydını kontrol et")}),
    ("S2", "02-synthesis", True, {"en": ("Synthesis", "Decide what is in and out of scope"),
                                  "tr": ("Sentez", "Kapsama neyin girip girmeyeceğine karar ver")}),
    ("S3", "03-concepts", False, {"en": ("Explore directions", "No gate: directions go to selection"),
                                  "tr": ("Yön keşfi", "Onay yok: yönler seçim aşamasına gider")}),
    ("S4", "04-selection", True, {"en": ("Choose a direction", "Pick the direction to build"),
                                  "tr": ("Yön seçimi", "Hangi yönle devam edileceğini seç")}),
    ("S4b", "04b-visual", True, {"en": ("Visual language", "Pick one visual language (tokens) for the prototype"),
                                 "tr": ("Görsel dil", "Prototipte kullanılacak görsel dili (token setini) seç")}),
    ("S5", "05-spec", True, {"en": ("Flows, states, edge cases", "Prune or add states and edge cases"),
                             "tr": ("Akışlar, durumlar, uç durumlar", "Durumları ve uç durumları ayıkla veya ekle")}),
    ("S6", "06-copy", True, {"en": ("Copy", "Approve tone and accuracy"),
                             "tr": ("Metinler", "Ton ve doğruluğu onayla")}),
    ("S7", "07-prototype", True, {"en": ("Prototype", "Review visuals and interactions"),
                                  "tr": ("Prototip", "Görsel ve etkileşimleri incele")}),
    ("S8", "08-usertest", True, {"en": ("Synthetic pre-test", "Decide which findings to act on"),
                                 "tr": ("Sentetik ön test", "Hangi bulgulara göre hareket edileceğine karar ver")}),
    ("S9", "09-review", True, {"en": ("Review & QA", "Accept, fix or defer each finding"),
                               "tr": ("İnceleme ve QA", "Her bulguyu kabul et, düzelt ya da ertele")}),
    ("S10", "10-handoff", True, {"en": ("Engineering handoff", "Final read and sign-off"),
                                 "tr": ("Mühendislik teslimi", "Son okuma ve onay")}),
    ("S11", "11-retro", False, {"en": ("Retrospective", "No gate"),
                                "tr": ("Retrospektif", "Onay yok")}),
]
UI = {
    "en": {"preflight": "Before {sid}: decide the tools", "pf_S3": "How should the directions be explored (text, code sketches, design tool)?",
           "pf_S7": "Accept or change the prototype toolchain: design system, stack, where design lives, preview link.", "ds": "Design system", "wb": "Design tool",
           "title": "Project status", "now": "Now", "waiting": "Waiting for your decision", "next": "Next",
           "done": "Done", "review": "Waiting for you", "todo": "Not started", "off": "Off", "drafted": "Drafted",
           "stages": "Stages", "gate": "Your decision", "outputs": "Outputs", "decisions": "Recent decisions",
           "questions": "Open questions", "runs": "Agent runs", "none": "None yet", "updated": "Updated",
           "profile": "Profile", "all_done": "All enabled stages are done.", "cmd": "Type",
           "ai_errors": "AI errors caught", "of": "of", "review_page": "Review", "open_review": "Open the review"},
    "tr": {"preflight": "{sid} öncesi: araçlara karar ver", "pf_S3": "Yönler nasıl keşfedilsin (metin, kod eskizi, tasarım aracı)?",
           "pf_S7": "Prototip araç setini kabul et ya da değiştir: tasarım sistemi, teknoloji, tasarımın nerede duracağı, önizleme linki.", "ds": "Tasarım sistemi", "wb": "Tasarım aracı",
           "title": "Proje durumu", "now": "Şu an", "waiting": "Kararını bekliyor", "next": "Sıradaki",
           "done": "Tamamlandı", "review": "Seni bekliyor", "todo": "Başlamadı", "off": "Kapalı", "drafted": "Taslak hazır",
           "stages": "Aşamalar", "gate": "Senin kararın", "outputs": "Çıktılar", "decisions": "Son kararlar",
           "questions": "Açık sorular", "runs": "Agent çalışmaları", "none": "Henüz yok", "updated": "Güncellendi",
           "profile": "Profil", "all_done": "Açık olan tüm aşamalar tamamlandı.", "cmd": "Yaz",
           "ai_errors": "Yakalanan AI hataları", "of": "/", "review_page": "İnceleme", "open_review": "İncelemeyi aç"},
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


def model(p):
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
    current = next((r for r in rows if r["state"] == "review"), None)
    nxt = next((r for r in rows if r["state"] == "todo"), None)
    if nxt and current is None:
        nxt["state"] = "next"
    questions = []
    for r in rows:
        for a in r["artifacts"]:
            for line in open(os.path.join(p, a["path"]), errors="ignore"):
                for q in re.findall(r"\[NEEDS CLARIFICATION:?\s*([^\]]*)\]", line):
                    questions.append((a["path"], q.strip()))
    decisions = read_jsonl(os.path.join(p, "logs", "decisions.jsonl"))
    runs = read_jsonl(os.path.join(p, "logs", "runs.jsonl"))
    return {"cfg": cfg, "rows": rows, "current": current, "next": nxt, "questions": questions,
            "decisions": decisions, "runs": runs}


def render_text(p):
    m = model(p)
    t = UI[ui_lang(m["cfg"])]
    lang = ui_lang(m["cfg"])
    out = []
    for r in m["rows"]:
        out.append(f"{r['id']:>4}  {t[r['state']]:<18} {r['names'][lang][0]}")
        for a in r["artifacts"]:
            out.append(f"        {a['path']}  v{a['version']}  {a['status']}")
    if m["current"]:
        out.append(f"\n{t['waiting']}: {m['current']['id']} – {m['current']['names'][lang][1]}")
    elif m["next"]:
        out.append(f"\n{t['next']}: {m['next']['id']} – {m['next']['names'][lang][0]}")
    errs = sum(1 for d in m["decisions"] if d.get("type") == "ai-error")
    out.append(f"{t['decisions']}: {len(m['decisions'])} · {t['ai_errors']}: {errs} · {t['questions']}: {len(m['questions'])}")
    return "\n".join(out)


CSS = """
:root{--bg:#fafaf9;--card:#fff;--ink:#1c1917;--muted:#57534e;--line:#e7e5e4;--done:#166534;--doneb:#dcfce7;
--rev:#92400e;--revb:#fef3c7;--next:#1e40af;--nextb:#dbeafe;--off:#57534e;--offb:#f5f5f4}
@media (prefers-color-scheme:dark){:root{--bg:#1c1917;--card:#292524;--ink:#fafaf9;--muted:#d6d3d1;--line:#44403c;
--done:#bbf7d0;--doneb:#14532d;--rev:#fde68a;--revb:#78350f;--next:#bfdbfe;--nextb:#1e3a8a;--off:#d6d3d1;--offb:#44403c}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{max-width:980px;margin:0 auto;padding:32px 20px 64px}h1{font-size:26px;margin:0 0 4px}h2{font-size:17px;margin:32px 0 12px}
.meta{color:var(--muted);font-size:13px}.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px 20px}
.now{border-left:6px solid var(--rev)}.now.next{border-left-color:var(--next)}.now.alldone{border-left-color:var(--done)}
.now h2{margin:0 0 6px}.bar{height:10px;background:var(--line);border-radius:6px;overflow:hidden;margin:14px 0 4px}
.bar span{display:block;height:100%;background:var(--done)}
ol.stages{list-style:none;padding:0;margin:0;display:grid;gap:8px}
ol.stages>li{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 16px;display:grid;
grid-template-columns:56px 1fr auto;gap:4px 14px;align-items:start}
.sid{font-weight:700;color:var(--muted)}.name{font-weight:600}.gate{color:var(--muted);font-size:13px;grid-column:2}
.files{grid-column:2;font-size:13px;margin:4px 0 0;padding:0;list-style:none}.files a{color:inherit}
.pill{font-size:12px;font-weight:600;padding:3px 10px;border-radius:999px;white-space:nowrap}
.done .pill{background:var(--doneb);color:var(--done)}.review .pill{background:var(--revb);color:var(--rev)}
.next .pill{background:var(--nextb);color:var(--next)}.drafted .pill{background:var(--doneb);color:var(--done)}
.todo .pill,.off .pill{background:var(--offb);color:var(--off)}.off{opacity:.6}
ol.stages>li.review{border:2px solid var(--rev)}code{background:var(--offb);padding:1px 6px;border-radius:5px}
.rb{grid-column:2/4;display:grid;gap:6px}.rb .gate{grid-column:auto}.sum{margin:2px 0 0;font-size:14px}
.decs{list-style:none;margin:0;padding:0;font-size:13px;color:var(--muted)}.decs li{margin:2px 0}.decs strong{color:var(--ink);font-weight:600}
.ok{color:var(--done);font-weight:700}.arrow{color:var(--muted)}
.acts{display:flex;flex-wrap:wrap;gap:10px;align-items:center;font-size:13px}
.btn{display:inline-block;background:var(--nextb);color:var(--next)!important;font-weight:600;text-decoration:none;padding:4px 12px;border-radius:8px}
.btn:hover{text-decoration:underline}.err{background:var(--revb);color:var(--rev);font-weight:600;padding:3px 10px;border-radius:999px;font-size:12px}
.fl summary{cursor:pointer;color:var(--muted)}.fl .files{margin-top:4px}
table{border-collapse:collapse;width:100%;font-size:13px}th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--line);vertical-align:top}
"""


def render_html(p):
    m = model(p)
    lang = ui_lang(m["cfg"])
    t, e = UI[lang], html.escape
    cfg = m["cfg"]
    proj = cfg.get("project") or {}
    title = proj.get("title") or proj.get("id") or "Throughline"
    enabled = [r for r in m["rows"] if r["state"] != "off"]
    done = sum(1 for r in enabled if r["state"] in ("done", "drafted"))
    pct = int(100 * done / len(enabled)) if enabled else 0
    wb, ds = cfg.get("workbench") or {}, cfg.get("design_system") or {}
    if m["current"]:
        c = m["current"]
        now_cls, now_html = "now", (f"<h2>{t['waiting']}: {c['id']} · {e(c['names'][lang][0])}</h2>"
                                    f"<p>{e(c['names'][lang][1])}.</p>"
                                    + (f'<p><a href="{c["folder"]}/review.html">{t["review_page"]}</a></p>'
                                       if os.path.exists(os.path.join(p, c["folder"], "review.html")) else "")
                                    + f"<p>{t['cmd']}: <code>/throughline:throughline gate {c['id']}</code></p>")
    elif m["next"] and ((m["next"]["id"] == "S3" and wb.get("explore_in", "decide-later") == "decide-later") or (
            m["next"]["id"] == "S7" and "decide-later" in (wb.get("stack", "decide-later"), ds.get("source", "decide-later")))):
        c = m["next"]
        now_cls, now_html = "now", (f"<h2>{e(t['preflight'].format(sid=c['id']))}</h2><p>{e(t['pf_' + c['id']])}</p>"
                                    f"<p>{t['cmd']}: <code>/throughline:throughline next</code></p>")
    elif m["next"]:
        c = m["next"]
        now_cls, now_html = "now next", (f"<h2>{t['next']}: {c['id']} · {e(c['names'][lang][0])}</h2>"
                                         f"<p>{t['cmd']}: <code>/throughline:throughline next</code></p>")
    else:
        now_cls, now_html = "now alldone", f"<h2>{t['all_done']}</h2>"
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
        dec_html = "".join(f'<li><span class="ok">✓</span> {e(str(d.get("title", "")))}'
                           + (f' <span class="arrow">→</span> <strong>{e(str(d.get("chosen", "")))[:90]}</strong>' if d.get("chosen") else "")
                           + "</li>" for d in made)
        body = []
        if headline:
            body.append(f'<p class="sum">{inline(headline)}</p>')
        if dec_html:
            body.append(f'<ul class="decs">{dec_html}</ul>')
        if r["state"] not in ("done", "drafted") or not body:
            body.append(f'<span class="gate">{t["gate"]}: {e(r["names"][lang][1])}</span>')
        actions = []
        if has_rv:
            actions.append(f'<a class="btn" href="{rv}">{t["open_review"]} →</a>')
        if errs_n:
            actions.append(f'<span class="err">{t["ai_errors"]}: {errs_n}</span>')
        if files:
            actions.append(f'<details class="fl"><summary>{t["outputs"]} ({len(r["artifacts"])})</summary><ul class="files">{files}</ul></details>')
        items.append(f'<li class="{r["state"]}"><span class="sid">{r["id"]}</span><span class="name">{e(r["names"][lang][0])}</span>'
                     f'<span class="pill">{t[r["state"]]}</span><div class="rb">{"".join(body)}'
                     + (f'<div class="acts">{"".join(actions)}</div>' if actions else "") + "</div></li>")
    dec_rows = "".join(f"<tr><td>{e(d['id'])}</td><td>{e(str(d.get('stage','')))}</td><td>{e(d.get('type',''))}</td>"
                       f"<td>{e(d.get('title',''))}</td><td>{e(str(d.get('chosen','')))}</td></tr>"
                       for d in m["decisions"][-8:][::-1])
    q_rows = "".join(f"<tr><td>{e(q)}</td><td>{e(f)}</td></tr>" for f, q in m["questions"][:15])
    agg = {}
    for r in m["runs"]:
        k = (r.get("agent") or "?", r.get("resolved_model") or r.get("requested_model") or "?")
        a = agg.setdefault(k, [0, 0, 0])
        a[0] += 1; a[1] += r.get("total_tokens") or 0; a[2] += (r.get("duration_ms") or 0) // 1000
    run_rows = "".join(f"<tr><td>{e(k[0])}</td><td>{e(k[1])}</td><td>{v[0]}</td><td>{v[1]:,}</td><td>{v[2]}s</td></tr>"
                       for k, v in agg.items())
    table = lambda head, rows: (f"<table><thead><tr>{''.join(f'<th>{h}</th>' for h in head)}</tr></thead><tbody>{rows}</tbody></table>"
                                if rows else f"<p class='meta'>{t['none']}</p>")
    errs = sum(1 for d in m["decisions"] if d.get("type") == "ai-error")
    doc = f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="20"><title>{e(title)} · {t['title']}</title><style>{CSS}</style></head><body><main>
<p class="meta">Throughline · {t['title']}</p><h1>{e(title)}</h1>
<p class="meta">{t['profile']}: {e(str(cfg.get('profile','')))} · {t['ds']}: {e(str(ds.get('name','')))} ({e(str(ds.get('source','public')))}) · {t['wb']}: {e(str((cfg.get('workbench') or {}).get('design_tool','')))} · {t['updated']}: {now()} · {t['decisions']}: {len(m['decisions'])} · {t['ai_errors']}: {errs}</p>
<section class="card {now_cls}" aria-labelledby="now"><p class="meta" id="now">{t['now']}</p>{now_html}
<div class="bar" role="progressbar" aria-valuenow="{pct}" aria-valuemin="0" aria-valuemax="100"><span style="width:{pct}%"></span></div>
<p class="meta">{done} {t['of']} {len(enabled)}</p></section>
<h2>{t['stages']}</h2><ol class="stages">{''.join(items)}</ol>
<h2>{t['questions']}</h2>{table(['?', 'File'], q_rows)}
<h2>{t['decisions']}</h2>{table(['ID', 'Stage', 'Type', 'Title', 'Chosen'], dec_rows)}
<h2>{t['runs']}</h2>{table(['Agent', 'Model', 'Runs', 'Tokens (logged)', 'Time'], run_rows)}
</main></body></html>"""
    path = os.path.join(p, "STATUS.html")
    open(path, "w", encoding="utf-8").write(doc)
    return path


def refresh(p):
    """Best effort: never let a status render break the command that called it."""
    try:
        return render_html(p)
    except Exception:
        return None
