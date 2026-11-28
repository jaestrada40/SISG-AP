#!/usr/bin/env python3
"""Convierte un .md en un .html de un solo archivo, con índice lateral y buscador de texto completo.
Uso:  python3 -I tools/md2html.py ENTRADA.md SALIDA.html "Título"
shortcut: entiende solo el Markdown de estas guías (títulos, tablas, listas con «- », citas, negrita, cursiva, código, ---).
"""
import html, os, re, sys

src, dst, title = sys.argv[1], sys.argv[2], sys.argv[3]
lines = open(src, encoding="utf8").read().splitlines()

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    return t

out, toc, i = [], [], 0
while i < len(lines):
    l = lines[i]
    if l.startswith("# "):
        out.append(f"<h1>{inline(l[2:])}</h1>")
    elif l.startswith("## ") or l.startswith("### "):
        lv = 2 if l.startswith("## ") else 3
        txt = l[lv + 1:]; slug = f"h{len(toc)}"; toc.append((lv, slug, txt))
        out.append(f'<h{lv} id="{slug}">{inline(txt)}</h{lv}>')
    elif l.strip() == "---":
        out.append("<hr>")
    elif l.startswith(">"):
        out.append(f"<blockquote class='it'>{inline(l.lstrip('> '))}</blockquote>")
    elif l.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
        i -= 1
        out.append("<div class='tw'><table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>"
                   + "".join("<tr class='it'>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[2:]) + "</tbody></table></div>")
    elif l.startswith("- "):
        items = []
        while i < len(lines) and lines[i].startswith("- "):
            items.append(f"<li class='it'>{inline(lines[i][2:])}</li>"); i += 1
        i -= 1
        out.append("<ul>" + "".join(items) + "</ul>")
    elif l.strip():
        out.append(f"<p class='it'>{inline(l)}</p>")
    i += 1

nav = "".join(f'<a class="l{lv}" href="#{s}">{inline(t)}</a>' for lv, s, t in toc)
page = """<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__T__</title>
<style>
:root{--paper:#f4ebe0;--card:#faf4ea;--ink:#1d1b18;--muted:#6f6961;--line:rgba(29,27,24,.16);--sun:#f6e2a8}
@media(prefers-color-scheme:dark){:root{--paper:#1a1815;--card:#23201c;--ink:#efe6d8;--muted:#a39a8c;--line:rgba(239,230,216,.18);--sun:#5e5028}}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.65 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;display:grid;grid-template-columns:300px 1fr}
nav{position:sticky;top:0;height:100vh;overflow:auto;padding:16px 14px;border-right:1px solid var(--line);font-size:13px}
nav a{display:block;color:var(--muted);text-decoration:none;padding:3px 6px;border-radius:4px;line-height:1.35}nav a:hover{background:var(--sun);color:var(--ink)}
nav .l2{margin-top:10px;font-weight:700;color:var(--ink)}nav .l3{padding-left:14px}
#q{width:100%;padding:9px 10px;margin-bottom:6px;font:inherit;font-size:14px;color:var(--ink);background:var(--card);border:1.5px solid var(--ink);border-radius:8px}
#n{font-size:12px;color:var(--muted);margin:0 0 8px;min-height:16px}
main{max-width:880px;padding:32px 40px 80px}h1{font-size:25px;margin:0 0 16px}
h2{margin:40px 0 8px;padding-top:12px;border-top:2px solid var(--ink);font-size:19px;scroll-margin-top:8px}
h3{margin:22px 0 4px;font-size:16px;background:var(--sun);display:inline-block;padding:3px 10px;border-radius:6px;scroll-margin-top:8px}
p,blockquote{margin:6px 0;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:11px 15px}
blockquote{border-left:4px solid var(--ink)}code{background:var(--sun);padding:0 4px;border-radius:3px;font-size:.9em}
.tw{overflow:auto;margin:10px 0}table{border-collapse:collapse;font-size:14px;min-width:100%}th,td{border:1px solid var(--line);padding:6px 9px;text-align:left;vertical-align:top}th{background:var(--card)}
ul{padding-left:22px}li{margin:5px 0}hr{border:0;border-top:1px solid var(--line);margin:28px 0}
mark{background:#ffd54a;color:#1d1b18;border-radius:2px;padding:0 1px}.hide{display:none!important}
@media(max-width:820px){body{display:block}nav{position:static;height:auto;border:0}main{padding:20px}}
@media print{nav{display:none}body{display:block;background:#fff;color:#000}main{padding:0;max-width:none}}
</style></head><body><nav><input id="q" type="search" placeholder="Buscar en todo el texto ( / )" autocomplete="off" aria-label="Buscar"><p id="n"></p>__NAV__</nav><main>__MAIN__</main>
<script>
const norm = (s) => s.normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase();
const items = [...document.querySelectorAll(".it")], heads = [...document.querySelectorAll("main h2,main h3")], links = [...document.querySelectorAll("nav a")];
const orig = new Map(items.map((e) => [e, e.innerHTML])), q = document.getElementById("q"), n = document.getElementById("n");
function mark(e, t) { // resalta t (sin acentos) en los nodos de texto, sin tocar las etiquetas
  const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT), ns = []; while (w.nextNode()) ns.push(w.currentNode);
  ns.forEach((x) => { const s = x.nodeValue, i = norm(s).indexOf(t); if (i < 0 || norm(s).length !== s.length) return;
    const f = document.createDocumentFragment(); let p = 0, j = i;
    while (j >= 0) { f.append(s.slice(p, j)); const m = document.createElement("mark"); m.textContent = s.slice(j, j + t.length); f.append(m); p = j + t.length; j = norm(s).indexOf(t, p); }
    f.append(s.slice(p)); x.replaceWith(f); });
}
function run() {
  const t = norm(q.value.trim()); let hits = 0;
  items.forEach((e) => { e.innerHTML = orig.get(e); const ok = !t || norm(e.textContent).includes(t); e.classList.toggle("hide", !ok); if (t && ok) { hits++; mark(e, t); } });
  heads.forEach((h, k) => { let el = h.nextElementSibling, vis = !t; while (el && !/^H[123]$/.test(el.tagName) && !vis) { if (el.querySelector(".it:not(.hide)") || (el.classList.contains("it") && !el.classList.contains("hide"))) vis = true; el = el.nextElementSibling; }
    h.classList.toggle("hide", !vis); const a = links.find((x) => x.getAttribute("href") === "#" + h.id); if (a) a.classList.toggle("hide", !vis); });
  n.textContent = t ? hits + (hits === 1 ? " resultado" : " resultados") : "";
}
q.addEventListener("input", run);
document.addEventListener("keydown", (e) => { if (e.key === "/" && document.activeElement !== q) { e.preventDefault(); q.focus(); q.select(); } else if (e.key === "Escape") { q.value = ""; run(); q.blur(); } });
</script></body></html>
""".replace("__T__", html.escape(title)).replace("__NAV__", nav).replace("__MAIN__", "".join(out))
open(dst, "w", encoding="utf8").write(page)
print(f"{dst}: {len(page):,} bytes, {len(toc)} secciones")
