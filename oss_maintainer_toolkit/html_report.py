"""Self-contained, offline HTML reports for repository audits."""

import html


_STYLE = """
:root{color-scheme:dark;--bg:#0b1020;--panel:#131c31;--line:#263451;--text:#edf3ff;
--muted:#a5b2ca;--mint:#69e0bd;--amber:#ffcb70;--red:#ff8c9b}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 15% 0%,#1a3150 0,transparent 38%),var(--bg);
color:var(--text);font:16px/1.55 ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:1080px;margin:auto;padding:52px 24px 80px}.eyebrow{color:var(--mint);font-size:.76rem;
font-weight:750;letter-spacing:.16em;text-transform:uppercase}.hero{display:flex;justify-content:space-between;
align-items:end;gap:24px;padding-bottom:32px}.hero h1{font-size:clamp(2rem,5vw,3.8rem);letter-spacing:-.055em;
line-height:1.04;margin:12px 0}.hero p,.note{color:var(--muted);max-width:680px}.count{border:1px solid var(--line);
border-radius:16px;padding:14px 18px;min-width:160px;background:#10192b}.count strong{display:block;font-size:1.8rem}
.count span{color:var(--muted);font-size:.86rem}.toolbar{display:flex;gap:12px;flex-wrap:wrap;padding:16px 0 22px;
border-top:1px solid var(--line)}input,select{background:var(--panel);border:1px solid var(--line);border-radius:10px;
color:var(--text);font:inherit;padding:11px 13px}input{flex:1;min-width:210px}select{min-width:155px}
input:focus,select:focus{outline:2px solid var(--mint);outline-offset:2px}.grid{display:grid;
grid-template-columns:repeat(auto-fit,minmax(min(100%,310px),1fr));gap:14px}.card{background:linear-gradient(145deg,#151f35,#10182a);
border:1px solid var(--line);border-radius:15px;padding:18px;min-height:180px}.card[hidden]{display:none}
.topline{display:flex;justify-content:space-between;align-items:center;gap:10px}.tag{border-radius:99px;padding:3px 9px;
font-size:.73rem;font-weight:750;letter-spacing:.04em}.ready{color:var(--mint);background:#123d3a}
.action{color:var(--amber);background:#49351e}.priority[data-priority="P1"]{color:var(--red)}
.priority[data-priority="P2"]{color:var(--amber)}.priority[data-priority="P3"]{color:var(--muted)}
.card h2{font-size:1rem;margin:16px 0 7px;overflow-wrap:anywhere}.card p{margin:0;color:var(--muted);font-size:.91rem}
.category{color:#c3d0e7;font-size:.78rem}.empty{display:none;color:var(--muted);padding:24px 0}.empty.visible{display:block}
.note{border-top:1px solid var(--line);margin-top:30px;padding-top:18px;font-size:.86rem}
@media(max-width:650px){main{padding:32px 16px 56px}.hero{align-items:start;flex-direction:column}.count{width:100%}}
"""

_SCRIPT = """
const search=document.querySelector('#search');
const status=document.querySelector('#status');
const category=document.querySelector('#category');
const cards=[...document.querySelectorAll('.card')];
const empty=document.querySelector('.empty');
function filterCards(){
  const query=search.value.trim().toLowerCase();
  let visible=0;
  for(const card of cards){
    const matchesText=card.textContent.toLowerCase().includes(query);
    const matchesStatus=status.value==='all'||card.dataset.status===status.value;
    const matchesCategory=category.value==='all'||card.dataset.category===category.value;
    card.hidden=!(matchesText&&matchesStatus&&matchesCategory);
    if(!card.hidden) visible++;
  }
  empty.classList.toggle('visible',visible===0);
}
search.addEventListener('input',filterCards);
status.addEventListener('change',filterCards);
category.addEventListener('change',filterCards);
"""


def build_html_report(project_name: str, result: dict[str, object]) -> str:
    """Render a self-contained report without loading or sending repository data."""
    checks = result["checks"]
    categories = sorted({check["category"] for check in checks})
    missing = result["missing"]
    safe_name = html.escape(project_name, quote=True)
    category_options = "\n".join(
        f'<option value="{html.escape(category, quote=True)}">{html.escape(category)}</option>'
        for category in categories
    )
    cards = []
    for check in checks:
        present = check["present"]
        status = "ready" if present else "action"
        category = html.escape(check["category"], quote=True)
        path = html.escape(check["path"])
        recommendation = (
            "File found. Review it periodically to keep the guidance current."
            if present
            else check["recommendation"]
        )
        cards.append(
            f'<article class="card" data-status="{status}" data-category="{category}">'
            f'<div class="topline"><span class="tag {"ready" if present else "action"}">'
            f'{"READY" if present else "ACTION"}</span>'
            f'<span class="priority" data-priority="{check["priority"]}">'
            f'{check["priority"] if not present else ""}</span></div>'
            f'<h2>{path}</h2><p>{html.escape(recommendation)}</p>'
            f'<p class="category">{html.escape(check["category"])}</p></article>'
        )

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>Project Compass — {safe_name}</title>
<style>{_STYLE}</style>
</head>
<body>
<main>
  <header class="hero">
    <div><div class="eyebrow">Project Compass · local report</div>
    <h1>{safe_name}</h1>
    <p>A practical, prioritized checklist for your next maintainer improvements.
    This is guidance—not a score, ranking, or program-eligibility decision.</p></div>
    <div class="count"><strong>{missing} action{"s" if missing != 1 else ""}</strong>
    <span>{result["passed"]} of {result["total"]} essentials present</span></div>
  </header>
  <section class="toolbar" aria-label="Filter recommendations">
    <input id="search" type="search" placeholder="Find a file or recommendation" aria-label="Search checks">
    <select id="status" aria-label="Filter by status">
      <option value="all">All checks</option><option value="action">Needs attention</option>
      <option value="ready">Already present</option>
    </select>
    <select id="category" aria-label="Filter by category">
      <option value="all">All categories</option>{category_options}
    </select>
  </section>
  <section class="grid" aria-label="Project checks">
    {"".join(cards)}
  </section>
  <p class="empty" role="status">No checks match these filters.</p>
  <footer class="note">Privacy by design: this report checks file names only. It makes no network requests,
  reads no file contents, and makes no claims about project quality or eligibility.</footer>
</main>
<script>{_SCRIPT}</script>
</body>
</html>
"""
