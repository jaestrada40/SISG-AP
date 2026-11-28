#!/usr/bin/env python3
"""Convierte GUION.md en GUION.html (un solo archivo, se abre con doble clic).
Uso:  python3 -I tools/guion.py
shortcut: entiende solo el Markdown que usa GUION.md (títulos, tablas, listas, citas, negrita, cursiva, código).
"""
import os, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, "GUION.md"), encoding="utf8").read().splitlines()

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    return t.replace("⚠", '<span class="w">⚠</span>')

out, toc, i, n = [], [], 0, 0
while i < len(src):
    l = src[i]
    if l.startswith("# "):
        out.append(f"<h1>{inline(l[2:])}</h1>")
    elif l.startswith("## "):
        slug = f"b{len(toc)}"; toc.append((2, slug, l[3:]))
        out.append(f'<h2 id="{slug}">{inline(l[3:])}</h2>')
    elif l.startswith("### "):
        slug = f"s{len(toc)}"; toc.append((3, slug, l[4:]))
        out.append(f'<h3 id="{slug}">{inline(l[4:])}</h3>')
    elif l.strip() == "---":
        out.append("<hr>")
    elif l.startswith(">"):
        out.append(f"<blockquote>{inline(l.lstrip('> '))}</blockquote>")
    elif l.startswith("|"):
        rows = []
        while i < len(src) and src[i].startswith("|"):
            rows.append([c.strip() for c in src[i].strip().strip("|").split("|")]); i += 1
        i -= 1
        head, body = rows[0], [r for r in rows[2:]]
        out.append("<div class='tw'><table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                   + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table></div>")
    elif l.startswith("- "):
        items = []
        while i < len(src) and src[i].startswith("- "):
            items.append(f"<li>{inline(src[i][2:])}</li>"); i += 1
        i -= 1
        out.append("<ul>" + "".join(items) + "</ul>")
    elif l.strip():
        out.append(f"<p>{inline(l)}</p>")
    i += 1

nav = "".join(f'<a class="l{lv}" href="#{s}">{inline(t)}</a>' for lv, s, t in toc)
page = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Guion · SISG · Administración de Proyectos</title>
<style>
:root{{--paper:#f4ebe0;--card:#faf4ea;--ink:#1d1b18;--muted:#6f6961;--line:rgba(29,27,24,.16);--sun:#f6e2a8;--warn:#a8741a}}
@media(prefers-color-scheme:dark){{:root{{--paper:#1a1815;--card:#23201c;--ink:#efe6d8;--muted:#a39a8c;--line:rgba(239,230,216,.18);--sun:#5e5028;--warn:#e0b45a}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:16px/1.65 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;display:grid;grid-template-columns:300px 1fr}}
nav{{position:sticky;top:0;height:100vh;overflow:auto;padding:20px 14px;border-right:1px solid var(--line);font-size:13px}}
nav a{{display:block;color:var(--muted);text-decoration:none;padding:3px 6px;border-radius:4px;line-height:1.35}}nav a:hover{{background:var(--sun);color:var(--ink)}}
nav .l2{{margin-top:12px;font-weight:700;color:var(--ink);text-transform:uppercase;letter-spacing:.05em;font-size:12px}}nav .l3{{padding-left:14px}}
main{{max-width:860px;padding:32px 40px 80px}}h1{{font-size:26px;margin:0 0 16px}}
h2{{margin:44px 0 8px;padding-top:12px;border-top:2px solid var(--ink);font-size:20px;letter-spacing:.04em}}
h3{{margin:26px 0 4px;font-size:16px;background:var(--sun);display:inline-block;padding:3px 10px;border-radius:6px;scroll-margin-top:12px}}
h3 em{{font-weight:400;color:var(--muted)}}p{{margin:6px 0 4px;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 16px}}
blockquote{{margin:12px 0;padding:10px 16px;border-left:4px solid var(--warn);background:var(--card)}}
.w{{color:var(--warn);font-weight:700}}code{{background:var(--sun);padding:0 4px;border-radius:3px;font-size:.9em}}
.tw{{overflow:auto;margin:10px 0}}table{{border-collapse:collapse;font-size:13px;min-width:100%}}th,td{{border:1px solid var(--line);padding:6px 9px;text-align:left;vertical-align:top}}th{{background:var(--card)}}
ul{{padding-left:22px}}li{{margin:4px 0}}hr{{border:0;border-top:1px solid var(--line);margin:30px 0}}
@media(max-width:820px){{body{{display:block}}nav{{position:static;height:auto;border:0}}main{{padding:20px}}}}
@media print{{nav{{display:none}}body{{display:block;background:#fff;color:#000}}main{{padding:0;max-width:none}}h3,p{{break-inside:avoid}}}}
</style></head><body><nav>{nav}</nav><main>{"".join(out)}</main></body></html>"""
dst = os.path.join(ROOT, "GUION.html")
open(dst, "w", encoding="utf8").write(page)
print(f"{dst}: {len(page):,} bytes, {sum(1 for t in toc if t[0]==3)} diapositivas")
