#!/usr/bin/env python3
"""Fill template.html from a JSON file and write the page.
usage: python3 -I build.py input.json out.html
input.json: {"title": str, "heading": str,
  "articles": [{"id": str, "category": str, "title": str, "toc_title": str, "toc_sub": str, "body_html": str,
                "sources": [{"name": str, "url": str}]}]}
body_html holds the article's inner HTML after the h2: <p class="lead">, <h3>, <p>, optional <div class="fig">, <p class="note">.
"""
import html, json, sys, pathlib, re
here = pathlib.Path(__file__).resolve().parent
data = json.load(open(sys.argv[1], encoding="utf-8"))
tpl = (here / "template.html").read_text(encoding="utf-8")
e = html.escape
toc, arts = [], []
for i, a in enumerate(data["articles"], 1):
    aid = re.sub(r"[^a-z0-9-]", "", a["id"].lower()) or f"a{i}"
    toc.append(f'<li><a href="#{aid}"><span class="n">{i}</span><span class="t">{e(a["toc_title"])}<span class="s">{e(a["toc_sub"])}</span></span></a></li>')
    src = ""
    good = [s for s in a.get("sources", []) if re.match(r"^https://[^/?#\s]+(/[^?#\s]*)?$", s.get("url", ""))]
    if good:
        items = "".join(f'<li><a href="{e(s["url"])}" rel="noopener noreferrer" target="_blank">{e(s["name"])}</a></li>' for s in good)
        src = f'<div class="sources">出典<ul>{items}</ul></div>'
    arts.append(f'<article id="{aid}" class="band"><div class="kick"><b>{i}</b>{e(a["category"])}</div>'
                f'<h2>{e(a["title"])}</h2>{a["body_html"]}{src}'
                f'<p class="top"><a href="#top-toc">目次へ戻る ↑</a></p></article>')
out = (tpl.replace("{{TITLE}}", e(data["title"])).replace("{{HEADING}}", e(data["heading"]))
          .replace("{{TOC}}", "\n".join(toc)).replace("{{ARTICLES}}", "\n".join(arts)))
pathlib.Path(sys.argv[2]).write_text(out, encoding="utf-8")
print("wrote", sys.argv[2], len(out), "bytes")
