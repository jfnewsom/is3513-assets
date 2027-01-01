#!/usr/bin/env python3
"""
render_module_overview.py
Renders Module Overview JSON → class-based HTML using site.css.
No inline styles, no external SVG images.
Header generated via .nx-header CSS classes (same as labs).

Usage:
  python3 render_module_overview.py                                  # all 5 modules
  python3 render_module_overview.py <src.json> <out.html>            # single file

Source filename convention: module_N_overview.json
Output filename convention: Module_N.html
"""
import json, sys, os, glob, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_recordings import render_module_recordings_block
from nx_deadline import render_deadline_callout  # single-source deadline callout
from nx_hero import render_hero  # page hero image (generated NEXUS art)
import nx_tabbed                 # tabbed layout shared with the lab assignment sheets

CSS_PATH = "../../site.css"   # relative from pages/support/ to repo root

CLIENT_RGB = {
    "#FF9F1C": "255, 159, 28",
    "#00BCD4": "0, 188, 212",
    "#00D26A": "0, 210, 106",
    "#E63946": "230, 57, 70",
    "#7B68EE": "123, 104, 238",
}


def shell(module_num, title, accent, body, hero=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Module {module_num}: {title} &#8211; IS3513</title>
  <link rel="icon" type="image/png" href="https://jfnewsom.github.io/is3513-assets/favicon.png">
  <link rel="stylesheet" href="{CSS_PATH}">
  <link rel="stylesheet" href="https://fonts.googleapis.com/icon?family=Material+Icons">
</head>
<body>

<div class="nx-page">

<div class="nx-section">

  <!-- Header — generated from JSON, no external SVG -->
  <div class="nx-header" style="--accent: {accent};">
    <div class="nx-header-top">
      <div class="nx-kw">module</div>
      <div class="nx-sec">{module_num}</div>
    </div>
    <div class="nx-sub">{title}</div>
  </div>

  <!-- Main card -->
  <div class="nx-card nx-card--sym" style="--accent: {accent};">

{hero}{body}

  </div>

</div>

</div>
<script src="https://jfnewsom.github.io/is3513-assets/nav.js"></script>
</body>
</html>"""


ASSETS = "https://jfnewsom.github.io/is3513-assets"


def render_client_logo(logo):
    """Optional client logo(s), floated right of overview paragraph.

    Schema:
      "logo": {                                  # single logo
        "src": "branding/brazos-financial-dark.svg",
        "alt": "Brazos Financial Group logo",
        "cssClass": "nx-logo-glow"   # optional
      }
      OR
      "logo": [ {...}, {...} ]                   # multiple logos, stacked vertically
    """
    if not logo:
        return ""

    # Normalize to list
    logos = logo if isinstance(logo, list) else [logo]

    def one(item):
        src = item.get("src", "")
        if src and not src.startswith("http"):
            src = f"{ASSETS}/{src.lstrip('/')}"
        alt = item.get("alt", "")
        cls = "nx-module-logo"
        if item.get("cssClass"):
            cls += f" {item['cssClass']}"
        # width attribute is intentional: SVGs without intrinsic dimensions can
        # otherwise render at the container's full width if CSS fails to load.
        return f'<img class="{cls}" src="{src}" alt="{alt}" width="160" height="160" style="width:160px;height:auto;">'

    if len(logos) == 1:
        return one(logos[0])

    # Multiple logos: wrap in a floated stack container so they share one float column
    inner = "".join(one(l) for l in logos)
    return f'<div class="nx-module-logo-stack">{inner}</div>'


def render_stakeholder_quote(s):
    """One stakeholder concern bubble (reuses .nx-quote-* lab pattern).

    Schema:
      {
        "name": "Ray Jimenez",
        "title": "CTO, Brazos Financial",
        "portrait": "headshots/ray-jimenez.png",
        "concern": "I need ammunition for my budget presentation to the board."
      }
    """
    portrait = s.get("portrait", "")
    if portrait and not portrait.startswith("http"):
        portrait = f"{ASSETS}/{portrait.lstrip('/')}"
    name = s.get("name", "")
    title = s.get("title", "")
    concern = s.get("concern", "")
    return f"""      <div class="nx-quote">
        <div class="nx-quote-main">
          <div class="nx-quote-avatar"><img src="{portrait}" alt="{name} portrait"></div>
          <div class="nx-quote-bubble"><p>&ldquo;{concern}&rdquo;</p></div>
        </div>
        <div class="nx-quote-attribution">
          <div class="nx-quote-name">{name}</div>
          <div class="nx-quote-title">{title}</div>
        </div>
      </div>"""


def load_chapter_metadata(chapter_num, base_dir=None):
    """Load reading metadata for a given chapter number from its JSON file.

    Returns a dict with title, assignment, partial, or None if the chapter
    JSON isn't found. Renderer is forgiving: missing chapters render as
    "Ch.N — (not found)" rather than erroring.
    """
    if base_dir is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base_dir, "pages", "reading", "json", f"CH{chapter_num:02d}_reading.json")
    if not os.path.isfile(path):
        return None
    with open(path) as f:
        data = json.load(f)
    return {
        "title":      data.get("title", ""),
        "assignment": data.get("assignment", ""),
        "partial":    data.get("partial", False),
    }


def render_readings_block(chapter_nums, accent):
    """Render the 'Reading Assignments' block between Client Context and Skills.

    Each row links to the chapter's rendered reading page and shows:
      Ch.N — Title · assignment string
    Plus a 'partial' tag where applicable.

    Schema in module overview JSON:
      "readings": [9, 13, 18]
    """
    if not chapter_nums:
        return ""

    rows = []
    for ch in chapter_nums:
        meta = load_chapter_metadata(ch)
        if meta is None:
            # Graceful fallback when chapter JSON is missing
            rows.append(
                f"""      <div class="nx-reading-row">
        <div class="nx-reading-row__chnum">Ch.{ch}</div>
        <div class="nx-reading-row__body">
          <div class="nx-reading-row__title">(reading not found)</div>
        </div>
      </div>"""
            )
            continue

        title = meta["title"]
        assignment = meta["assignment"]
        partial = meta["partial"]
        url = f"../reading/CH{ch:02d}-Reading.html"

        partial_tag = ('<span class="nx-reading-row__tag">partial</span>'
                       if partial else '')

        rows.append(
            f"""      <a class="nx-reading-row" href="{url}">
        <div class="nx-reading-row__chnum">Ch.{ch}</div>
        <div class="nx-reading-row__body">
          <div class="nx-reading-row__title">{title}{partial_tag}</div>
          <div class="nx-reading-row__assignment">{assignment}</div>
        </div>
      </a>"""
        )

    return f"""    <div class="nx-readings-block">
      <div class="nx-section-label" style="--accent: {accent}; color: {accent}; border-bottom-color: {accent};">Reading Assignments</div>
{chr(10).join(rows)}
    </div>"""


def render_lesson_plan(plan, module_num, accent):
    """Optional one-table lesson plan: Read, Do, Watch, Log, Why (one row per lab).

    "Watch" links are pulled from recordings.json by labLabel so they stay
    single-sourced. A lab with no posted recording shows "Coming soon".
    """
    if not plan:
        return ""
    base = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(base, "pages", "support", "json", "support_pages", "recordings.json")) as f:
        modules = json.load(f).get("modules", [])
    recs = {r["labLabel"]: r for m in modules if m.get("num") == module_num for r in m.get("rows", [])}

    def watch(label):
        # plan rows say "EP 1"; the recordings page spells it out
        r = recs.get(label) or recs.get(label.replace("EP ", "Engagement Packet "), {})
        links = [(r.get("chapter_notes_url"), r.get("chapter_notes_label", "Chapter Notes")),
                 (r.get("lab_walkthrough_url"), "Lab Walkthrough")]
        out = [f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for u, t in links if u]
        return "<br>".join(out) or "Coming soon"

    rows = "\n".join(
        f"""          <tr>
            <td style="white-space: nowrap;"><strong>{r['lab']}</strong></td>
            <td>{r['read']}</td>
            <td>{r['do']}</td>
            <td style="white-space: nowrap;">{watch(r['lab'])}</td>
            <td>{r['log']}</td>
            <td>{r['why']}</td>
          </tr>"""
        for r in plan["rows"]
    )
    return f"""    <div>
      <div class="nx-section-label" style="--accent: {accent}; color: {accent}; border-bottom-color: {accent};">Lesson Plan</div>
      <p>{plan['intro']}</p>
      <div style="overflow-x: auto;">
        <table class="nx-data-table">
          <thead><tr><th>Lab</th><th>Read</th><th>Do</th><th>Watch</th><th>Log</th><th>Why</th></tr></thead>
          <tbody>
{rows}
          </tbody>
        </table>
      </div>
    </div>"""


BRIEFING_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages", "support", "json", "module_overviews")


def _inline(text):
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)


def load_briefing(module_num, accent):
    """The kickoff briefing (module_N_briefing.md) replaces the old overview
    narrative when the file exists. Returns {tab name: html} or None.

    Markup: "## Heading", paragraphs, "- " and "1. " lists, **bold**, and
    "@portrait-slug|Name|Title|Quote" for a character quote bubble."""
    path = os.path.join(BRIEFING_DIR, f"module_{module_num}_briefing.md")
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        sections = re.split(r"(?m)^## ", f.read())[1:]

    tabs = {"Overview": [], "Labs": [], "EP": [], "Action Items": []}
    for section in sections:
        heading, _, text = section.partition("\n")
        if heading.startswith(("The client", "What we owe", "Ground rules")):
            tab = "Overview"
        elif heading.startswith("Lab "):
            tab = "Labs"
        elif heading.startswith(("EP ", "The packet", "Where people")):
            tab = "EP"
        else:
            tab = "Action Items"
        out = [f'      <div class="nx-section-label" style="--accent: {accent}; color: {accent}; border-bottom-color: {accent};">{_inline(heading)}</div>']
        for block in re.split(r"\n\s*\n", text.strip()):
            lines = block.split("\n")
            if block.startswith("@"):
                slug, name, title, quote = block[1:].split("|", 3)
                out.append(render_stakeholder_quote({"name": name, "title": title.replace("&", "&amp;"),
                           "portrait": f"headshots/{slug}.png", "concern": _inline(quote)}))
            elif block.startswith("- ") or re.match(r"\d+\. ", block):
                tag = "ul" if block.startswith("- ") else "ol"
                items = "".join(f"<li>{_inline(re.sub(r'^(- |[0-9]+[.] )', '', l))}</li>" for l in lines)
                out.append(f"      <{tag}>{items}</{tag}>")
            else:
                out.append(f"      <p>{_inline(block)}</p>")
        tabs[tab].append("    <div>\n" + "\n".join(out) + "\n    </div>")
    return {k: "\n\n".join(v) for k, v in tabs.items()}


def render(data):
    accent       = data["accentColor"]
    client_color = data["clientColor"]
    client_rgb   = CLIENT_RGB.get(client_color, "255, 159, 28")
    n            = data["module"]
    title        = data["title"]

    # Info bar (now "Labs" instead of "Units")
    info_bar = f"""    <div class="nx-info-bar">
      <div class="nx-info-stat">
        <div class="nx-info-stat__label">Labs</div>
        <div class="nx-info-stat__value">{data['units']}</div>
      </div>
      <div class="nx-info-stat">
        <div class="nx-info-stat__label">Chapters</div>
        <div class="nx-info-stat__value">{data['chapters']}</div>
      </div>
      <div class="nx-info-stat" style="--client-color: {client_color};">
        <div class="nx-info-stat__label">Client</div>
        <div class="nx-info-stat__value nx-info-stat__value--client">{data['client']}</div>
      </div>
    </div>"""

    # Overview with optional floated logo
    logo_html = render_client_logo(data.get("logo"))
    overview = f'    <div class="nx-module-overview-block">{logo_html}<p>{data["overview"]}</p></div>'

    # Notice (optional)
    notice_html = ""
    if data.get("notice"):
        notice = data["notice"]
        notice_html = f"""    <div class="nx-client-ctx" style="--client-color: {notice['color']}; --client-rgb: {notice['colorRgb']};">
      <span class="nx-client-ctx__label">{notice['label']}</span>
      <span class="nx-client-ctx__body"> {notice['body']}</span>
    </div>"""

    # Lab breakdown (field name in JSON remains units_breakdown for backward compat;
    # the unitLabel values now say "LAB X.1" etc.)
    week_rows = []
    for week in data["units_breakdown"]:
        badge_color = week["badgeColor"]
        badge_text  = "#0A0E17" if week["type"] == "foundation" else "#ffffff"
        week_rows.append(
            f"""      <div class="nx-week-row" style="--badge-color: {badge_color}; --badge-text: {badge_text};">
        <div class="nx-week-badge">{week['unitLabel']}</div>
        <div class="nx-week-info">
          <div class="nx-week-title">{week['labTitle']}</div>
          <div class="nx-week-desc">{week['labDesc']}</div>
        </div>
        <div class="nx-week-type">{week['badgeLabel']}</div>
      </div>"""
        )

    week_section = f"""    <div class="nx-week-list">
      <div class="nx-section-label">This Module</div>
{chr(10).join(week_rows)}
    </div>"""

    # Engagement framing (optional): "one engagement, N graded parts". Rendered
    # only when present, so it can be piloted on one module before rollout.
    framing_html = ""
    if data.get("engagementFraming"):
        ef = data["engagementFraming"]
        accent_rgb = CLIENT_RGB.get(accent, client_rgb)
        framing_html = f"""    <div class="nx-client-ctx nx-engagement-framing" style="--client-color: {accent}; --client-rgb: {accent_rgb};">
      <div class="nx-client-ctx__label">{ef['label']}</div>
      <div class="nx-client-ctx__body">{ef['body']}</div>
    </div>"""

    # Client context (prose) + optional stakeholder bubbles below
    ctx = data["clientContext"]
    client_ctx_prose = f"""    <div class="nx-client-ctx" style="--client-color: {client_color}; --client-rgb: {client_rgb};">
      <div class="nx-client-ctx__label">{ctx['label']}</div>
      <div class="nx-client-ctx__body">{ctx['body']}</div>
    </div>"""

    stakeholders = data.get("stakeholders", [])
    if stakeholders:
        bubbles = "\n".join(render_stakeholder_quote(s) for s in stakeholders)
        client_ctx_bubbles = f"""    <div class="nx-stakeholder-quotes">
{bubbles}
    </div>"""
        client_ctx = client_ctx_prose + "\n\n" + client_ctx_bubbles
    else:
        client_ctx = client_ctx_prose

    # Reading Assignments (between Client Context and Skills)
    readings_section = render_readings_block(data.get("readings", []), accent)

    # Lesson plan (optional; only modules whose JSON carries "lessonPlan")
    plan_section = render_lesson_plan(data.get("lessonPlan"), n, accent)

    # Skills
    skills_left  = "\n          ".join(f"&bull; {s}<br>" for s in data["skills"]["left"])
    skills_right = "\n          ".join(f"&bull; {s}<br>" for s in data["skills"]["right"])
    skills_section = f"""    <div>
      <div class="nx-section-label nx-section-label--green">Skills You&#8217;ll Build</div>
      <div class="nx-skills">
        <div class="nx-skills-col">
          {skills_left}
        </div>
        <div class="nx-skills-col">
          {skills_right}
        </div>
      </div>
    </div>"""

    # Footer
    footer = f'    <div class="nx-page-footer">{data["footer"]}</div>'

    # Recordings (after Skills, before footer)
    recordings_section = render_module_recordings_block(n, accent)

    # Deadline / time-zone reminder — single-sourced across all surfaces.
    deadline_section = render_deadline_callout()

    # Tabbed layout (mirrors the lab assignment sheets): Overview . Labs .
    # Client . Reading . Skills . Recordings. The deadline reminder rides with
    # the Labs tab; the footer closes the last tab. Empty tabs are dropped.
    hero = render_hero(data.get("heroImage"))
    brief = load_briefing(n, accent)
    if brief:
        # The briefing replaces overview text, lab breakdown, client context,
        # skills and notices. Lesson plan, reading and recordings stay.
        # Logo goes under the first heading so it never sits on the heading's rule.
        head, sep, rest = brief["Overview"].partition("</div>\n")
        body_html = head + sep + logo_html + rest if sep and "nx-section-label" in head else logo_html + brief["Overview"]
        overview = f'    <div class="nx-module-overview-block">\n{body_html}\n    </div>'
        notice_html = framing_html = client_ctx = skills_section = ""
        week_section = brief["Labs"]
    if not nx_tabbed.wanted(data):   # classic single-page layout (tabs are opt-in)
        body = "\n\n".join(filter(None, [info_bar, overview, notice_html, framing_html, week_section, plan_section, client_ctx, readings_section, skills_section, recordings_section, deadline_section, footer]))
        return shell(n, title, accent, body, hero)
    groups = [
        ("Overview",   [hero, info_bar, overview, notice_html, framing_html]),
        ("Labs",       [week_section, deadline_section]),
        ("EP",         [brief["EP"] if brief else ""]),
        ("Action Items", [brief["Action Items"] if brief else ""]),
        ("Plan",       [plan_section]),
        ("Client",     [client_ctx]),
        ("Reading",    [readings_section]),
        ("Skills",     [skills_section]),
        ("Recordings", [recordings_section]),
    ]
    groups = [(name, "\n\n".join(filter(None, parts))) for name, parts in groups]
    groups = [(name, body) for name, body in groups if body.strip()]
    groups[-1] = (groups[-1][0], groups[-1][1] + "\n\n" + footer)
    tabs = []
    for i, (name, body) in enumerate(groups):
        sub = title if i == 0 else f"{title}: {name}"
        tabs.append({"id": name.lower().replace(" ", "-"), "name": name, "body": body,
                     "header": nx_tabbed.header_row("module", n, sub, accent)})
    return nx_tabbed.page(f"Module {n}: {title} &#8211; IS3513", f"module {n}: {title}", tabs, accent,
                          aria="Module sections", doc_dir_css=CSS_PATH)


def main():
    if len(sys.argv) == 3:
        src, dst = sys.argv[1], sys.argv[2]
        with open(src) as f:
            data = json.load(f)
        with open(dst, "w") as f:
            f.write(render(data))
        print(f"Rendered: {dst}")
    else:
        base    = os.path.dirname(os.path.abspath(__file__))
        src_dir = os.path.join(base, "pages", "support", "json", "module_overviews")
        out_dir = os.path.join(base, "pages", "support")
        os.makedirs(out_dir, exist_ok=True)
        for src in sorted(glob.glob(os.path.join(src_dir, "module_*_overview.json"))):
            with open(src) as f:
                data = json.load(f)
            n   = data["module"]
            dst = os.path.join(out_dir, f"Module_{n}.html")
            with open(dst, "w") as f:
                f.write(render(data))
            print(f"Rendered: Module_{n}.html")


if __name__ == "__main__":
    main()
