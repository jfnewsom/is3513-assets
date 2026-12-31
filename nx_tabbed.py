#!/usr/bin/env python3
"""
nx_tabbed.py - Tabbed page layout for the support pages (same look as the
tabbed lab assignment sheets).

Support pages, module overviews, study worksheets and Home all use this so they
mirror the Spring 2027 lab layout: a pinned tab bar, a one-row header directly
under it, Back/Next buttons, and a "Show all" switch for searching and printing.
The CSS is the existing `.nx-tabbed` / `.nx-tb-*` block in site.css; the page
script is the same as render_lab_tabbed.py's (kept here so the lab renderer is
left untouched).

A tab is a dict:
    id        short id used in the URL hash (#start-here deep-links to a tab)
    name      text on the tab
    header    header row html (use header_row())
    body      html placed inside the dark card
    sections  True when `body` is already whole sections that carry their own
              headers (study worksheets); header/card wrapping is skipped
    tip       optional hover title (the full name)

Pages built here:  render_support_page.py, render_module_overview.py,
                   render_study_worksheet.py, render_home.py
Tab layout for the support pages lives in each page's JSON ("tabs": a name and
an inclusive [first, last] range of section numbers for each tab).
"""
import html as H
import os
import re

FAVICON = "https://jfnewsom.github.io/is3513-assets/favicon.png"
ASSETS = "https://jfnewsom.github.io/is3513-assets"


def wanted(data):
    """Tabs are opt-in (Spring 2027). A page renders tabbed when its JSON has
    "layout": "tabs", or when NX_LAYOUT=tabs is set in the environment, e.g.
        NX_LAYOUT=tabs python3 render_support_page.py
    Otherwise it renders in the classic single-page layout (hero image included)."""
    return data.get("layout") == "tabs" or os.environ.get("NX_LAYOUT") == "tabs"


def is_light(hex_color):
    """True when the color is bright enough to need black text on it."""
    c = hex_color.lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    return (0.299 * r + 0.587 * g + 0.114 * b) > 130


def header_row(kw, sec, sub, accent):
    """One-row header: keyword block, second block, title bar."""
    sec_part = f'\n      <div class="nx-sec">{sec}</div>' if sec else ""
    sub_part = f'\n    <div class="nx-sub">{sub}</div>' if sub else ""
    return (f'  <div class="nx-header" style="--accent: {accent};">\n'
            f'    <div class="nx-header-top">\n'
            f'      <div class="nx-kw">{kw}</div>{sec_part}\n'
            f'    </div>{sub_part}\n'
            f'  </div>\n')


def slug(text, used):
    s = re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>|&[#\w]+;", " ", text).lower()).strip("-") or "tab"
    base, n = s, 2
    while s in used:
        s, n = f"{base}-{n}", n + 1
    used.add(s)
    return s


def page(doc_title, bar_title, tabs, accent, aria="Page sections", doc_dir_css="../../site.css",
         body_class="", main_class="", extra_scripts=""):
    """Return the full tabbed HTML page. tabs: list of tab dicts (see module doc)."""
    order = [t["id"] for t in tabs]
    dark = is_light(accent)
    buttons = panels = ""
    for i, t in enumerate(tabs):
        tip = f' title="{H.escape(re.sub(chr(60) + "[^>]+>", "", t["tip"]), quote=True)}"' if t.get("tip") else ""
        buttons += (f'<a class="nx-tb-tab{" nx-tb-tab--dark" if dark else ""}" role="tab" href="#{t["id"]}" '
                    f'data-tab="{t["id"]}" style="--tab:{accent}"{tip}>{t["name"]}</a>')
        back = nxt = ""
        if i > 0:
            p = tabs[i - 1]
            back = f'<a class="nx-tb-back" href="#{p["id"]}" data-tab="{p["id"]}">&larr; Back: {p["name"]}</a>'
        if i < len(tabs) - 1:
            n = tabs[i + 1]
            nxt = f'<a class="nx-tb-next" href="#{n["id"]}" data-tab="{n["id"]}">Next: {n["name"]} &rarr;</a>'
        if t.get("sections"):
            inner, cls = t["body"], " nx-tb-panel--sections"
        else:
            inner = (f'<div class="nx-section">\n{t["header"]}'
                     f'  <div class="nx-card nx-card--sym" style="--accent: {accent};">\n\n{t["body"]}\n\n  </div>\n</div>\n')
            cls = ""
        panels += (f'<section class="nx-tb-panel{cls}" id="p-{t["id"]}" data-tab="{t["id"]}" role="tabpanel" '
                   f'style="--tab-accent:{accent}" hidden>\n{inner}<div class="nx-tb-botnav">{back}{nxt}</div>\n</section>\n')
    t0 = H.escape(H.unescape(re.sub(r"<[^>]+>", "", bar_title)))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{doc_title}</title>
  <link rel="icon" type="image/png" href="{FAVICON}">
  <link rel="stylesheet" href="{doc_dir_css}">
  <link rel="stylesheet" href="https://fonts.googleapis.com/icon?family=Material+Icons">
</head>
<body class="nx-tabbed{(" " + body_class) if body_class else ""}">
<h1 class="nx-sr-only">{t0}</h1>
<div class="nx-tb-bar">
  <div class="nx-tb-title" style="color:{accent}">{t0}</div>
  <div class="nx-tb-scroller">
    <button type="button" class="nx-tb-fade l" aria-label="More tabs to the left">&lsaquo;</button>
    <nav class="nx-tb-tabs" role="tablist" aria-label="{H.escape(aria)}">{buttons}</nav>
    <button type="button" class="nx-tb-fade r" aria-label="More tabs to the right">&rsaquo;</button>
  </div>
  <div class="nx-tb-tools">
    <button type="button" class="nx-tb-all" aria-pressed="false" title="Show every tab on one page, for searching (Ctrl+F) and printing">Show all</button>
    <a class="nx-tb-newtab" id="nx-tb-newtab" href="#" target="_blank" rel="noopener" hidden>Open in new tab &#8599;</a>
  </div>
</div>
<main class="nx-tb-main{(" " + main_class) if main_class else ""}">
{panels}</main>
<script>
(function(){{
const nav=document.querySelector('.nx-tb-tabs'), inIframe=window.self!==window.top, pos={{}}; let cur=null;
// Hidden content stays findable: browsers that support hidden="until-found"
// (Chrome, Edge) let Ctrl+F search every tab and open the match.
const UF='onbeforematch' in document.body, HIDE=UF?'until-found':true;
const allBtn=document.querySelector('.nx-tb-all');
function setAll(on){{document.body.classList.toggle('nx-showall',on);allBtn.setAttribute('aria-pressed',on);allBtn.textContent=on?'Show one tab':'Show all';}}
function show(id,push){{
  if(!document.getElementById('p-'+id)) id='{order[0]}';
  if(cur) pos[cur]=scrollY;
  document.querySelectorAll('.nx-tb-panel').forEach(p=>p.hidden=p.dataset.tab!==id?HIDE:false);
  document.querySelectorAll('.nx-tb-tab').forEach(t=>t.setAttribute('aria-selected',t.dataset.tab===id));
  cur=id;
  const a=nav.querySelector('[aria-selected=true]'); if(a) a.scrollIntoView({{block:'nearest',inline:'center'}});
  if(a) document.body.style.setProperty('--cur',a.style.getPropertyValue('--tab'));
  scrollTo(0,pos[id]||0);
  if(push) history.replaceState(null,'','#'+id);
  document.getElementById('nx-tb-newtab').href=location.href.split('#')[0]+'#'+id;
  fades();
}}
document.addEventListener('click',e=>{{
  const a=e.target.closest('a[data-tab]'); if(a){{e.preventDefault();show(a.dataset.tab,true);}}
}});
const L=document.querySelector('.nx-tb-fade.l'),Rt=document.querySelector('.nx-tb-fade.r');
function fades(){{L.classList.toggle('on',nav.scrollLeft>4);Rt.classList.toggle('on',nav.scrollLeft+nav.clientWidth<nav.scrollWidth-4);}}
nav.addEventListener('scroll',fades); addEventListener('resize',fades);
L.onclick=()=>nav.scrollBy({{left:-nav.clientWidth*.7,behavior:'smooth'}});
Rt.onclick=()=>nav.scrollBy({{left:nav.clientWidth*.7,behavior:'smooth'}});
if(inIframe) document.getElementById('nx-tb-newtab').hidden=false;
document.addEventListener('beforematch',e=>{{
  const pn=e.target.closest('.nx-tb-panel'); if(pn&&pn.dataset.tab!==cur)show(pn.dataset.tab,true);
}},true);
allBtn.addEventListener('click',()=>setAll(!document.body.classList.contains('nx-showall')));
// Browsers without until-found: Ctrl/Cmd+F shows everything first so find works.
addEventListener('keydown',e=>{{if(!UF&&(e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='f')setAll(true);}});
addEventListener('beforeprint',()=>setAll(true));
addEventListener('hashchange',()=>show(location.hash.slice(1),false));
show(location.hash.slice(1)||'{order[0]}',false);
}})();
</script>
<script src="{ASSETS}/nav.js"></script>
{extra_scripts}</body>
</html>"""
