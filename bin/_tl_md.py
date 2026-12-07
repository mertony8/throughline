"""Minimal Markdown to HTML for Throughline review pages. Standard library only.
Covers what review files use: headings, paragraphs, lists (two levels), tables, fenced code, quotes and inline
code / bold / italic / links. A table cell that starts with a percentage gets a small bar."""
import html, re

PCT = re.compile(r"^\s*(\d{1,3}(?:\.\d+)?)\s?%")


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*([^*\n]+)\*(?![*\w])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{html.escape(m.group(2))}">{m.group(1)}</a>', s)
    return s


def cell(s):
    m = PCT.match(s)
    if not m:
        return inline(s)
    w = max(0.0, min(100.0, float(m.group(1))))
    return f'<span class="pct"><span class="pbar"><span style="width:{w:.0f}%"></span></span>{inline(s)}</span>'


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def render(md):
    lines, out, i = md.splitlines(), [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre><code>" + html.escape("\n".join(lines[i + 1:j])) + "</code></pre>")
            i = j + 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            n = min(len(m.group(1)) + 1, 5)
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
            i += 1
            continue
        if line.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{2,}", lines[i + 1]):
            head = split_row(line)
            i += 2
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            th = "".join(f"<th>{inline(h)}</th>" for h in head)
            tb = "".join("<tr>" + "".join(f"<td>{cell(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f'<div class="tw"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>')
            continue
        if line.startswith(">"):
            q = []
            while i < len(lines) and lines[i].startswith(">"):
                q.append(lines[i][1:].strip())
                i += 1
            out.append(f"<blockquote>{inline(' '.join(q))}</blockquote>")
            continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", line):
            tag = "ol" if re.match(r"^\s*\d+\.", line) else "ul"
            items = []
            while i < len(lines) and (re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]) or
                                      (lines[i].startswith("  ") and lines[i].strip() and items)):
                l = lines[i]
                mm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", l)
                if mm:
                    items.append([len(mm.group(1)) >= 2, mm.group(3)])
                else:
                    items[-1][1] += " " + l.strip()
                i += 1
            html_items, open_sub = [], False
            for sub, text in items:
                if sub and not open_sub:
                    html_items.append("<ul>")
                    open_sub = True
                if not sub and open_sub:
                    html_items.append("</ul>")
                    open_sub = False
                html_items.append(f"<li>{inline(text)}</li>")
            if open_sub:
                html_items.append("</ul>")
            out.append(f"<{tag}>{''.join(html_items)}</{tag}>")
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|```|>|\s*\||\s*([-*]|\d+\.)\s+)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        if not para:  # a line no rule consumed; never loop on it
            para.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)
