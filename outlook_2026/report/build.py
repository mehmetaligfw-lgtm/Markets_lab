"""Build the outlook PDF: HTML pages -> headless Chrome -> PDF.

python report/build.py            # writes report/Markets_Lab_Outlook_2026.pdf
"""
from __future__ import annotations

import base64
import html
import subprocess
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from content_global import PAGES as GLOBAL  # noqa: E402
from content_turkey import PAGES as TURKEY  # noqa: E402
import content_misc  # noqa: E402
from content_misc import FRONT, BACK  # noqa: E402

CHARTS = ROOT / "output" / "charts"
TABLES = ROOT / "output" / "tables"
OUT_HTML = HERE / "outlook.html"
OUT_PDF = HERE / "Markets_Lab_Outlook_2026.pdf"

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: 'Inter', 'DejaVu Sans', sans-serif; color: #1d2433; font-size: 9.6pt; line-height: 1.5; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 210mm; height: 297mm; padding: 15mm 16mm 14mm 16mm; position: relative; page-break-after: always; overflow: hidden; background: white; }
.page:last-child { page-break-after: auto; }
.runner { position: absolute; top: 7mm; left: 16mm; right: 16mm; display: flex; justify-content: space-between; font-size: 7.2pt; letter-spacing: .08em; text-transform: uppercase; color: #6b7280; border-bottom: 1px solid #e5e7eb; padding-bottom: 2mm; }
.runner b { color: #0B2545; }
.folio { position: absolute; bottom: 7mm; left: 16mm; right: 16mm; display: flex; justify-content: space-between; font-size: 7.2pt; color: #9ca3af; }
.tag { display: inline-block; font-size: 7.4pt; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #f47230; margin: 3mm 0 1.5mm; }
.tag.tr { color: #c8102e; }
h1 { font-family: 'Gelasio', 'DejaVu Serif', serif; font-weight: 700; font-size: 21pt; line-height: 1.14; color: #0B2545; margin: 0 0 2.5mm; }
h2 { font-family: 'Gelasio', serif; font-size: 13pt; color: #0B2545; margin: 4mm 0 1.5mm; }
.dek { font-size: 11pt; line-height: 1.45; color: #374151; margin: 0 0 4mm; font-weight: 400; }
p { margin: 0 0 2.6mm; text-align: left; hyphens: auto; }
.cols { column-count: 2; column-gap: 7mm; }
.cols p { break-inside: avoid-column; }
.chart { width: 100%; margin: 1mm 0 3mm; }
.chart.half { width: 49%; display: inline-block; vertical-align: top; }
.chart img { width: 100%; display: block; }
.box { background: #f3f6fa; border-left: 3px solid #0B2545; padding: 3mm 4mm; margin: 2mm 0 3mm; font-size: 9.2pt; break-inside: avoid; }
.box.orange { border-left-color: #f47230; background: #fff6f1; }
.box.red { border-left-color: #c8102e; background: #fdf2f4; }
.box h3 { margin: 0 0 1.5mm; font-size: 8pt; letter-spacing: .1em; text-transform: uppercase; color: #0B2545; }
.box ul { margin: 0; padding-left: 4.5mm; }
.box li { margin: 0 0 1.2mm; }
table.t { width: 100%; border-collapse: collapse; font-size: 8.6pt; margin: 2mm 0 3mm; }
table.t th { text-align: left; font-weight: 700; color: #0B2545; border-bottom: 1.5px solid #0B2545; padding: 1.6mm 2mm; font-size: 8pt; }
table.t td { border-bottom: 1px solid #e5e7eb; padding: 1.5mm 2mm; vertical-align: top; }
table.t td.num, table.t th.num { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
.kpis { display: grid; grid-template-columns: repeat(4, 1fr); gap: 3mm; margin: 2mm 0 4mm; }
.kpi { border-top: 3px solid #0B2545; padding: 2mm 0 0; }
.kpi .v { font-family: 'Gelasio', serif; font-size: 19pt; font-weight: 700; color: #0B2545; line-height: 1.1; }
.kpi .l { font-size: 8pt; color: #4b5563; line-height: 1.3; margin-top: 1mm; }
.kpi.o { border-top-color: #f47230; } .kpi.r { border-top-color: #c8102e; } .kpi.g { border-top-color: #00b894; }
.small { font-size: 8pt; color: #4b5563; }
.src { font-size: 7.6pt; color: #6b7280; line-height: 1.4; }
.src li { margin-bottom: 0.8mm; word-break: break-all; }
/* cover */
.cover { background: #0B2545; color: white; padding: 0; }
.cover .inner { position: absolute; inset: 0; padding: 24mm 18mm; }
.cover .brand { font-size: 9pt; letter-spacing: .3em; text-transform: uppercase; color: #9fb3c8; }
.cover h1 { color: white; font-size: 46pt; line-height: 1.02; margin: 46mm 0 6mm; }
.cover .sub { font-size: 15pt; color: #f2c6a8; font-family: 'Gelasio', serif; font-style: italic; }
.cover .meta { position: absolute; bottom: 24mm; left: 18mm; right: 18mm; font-size: 9pt; color: #c7d2de; border-top: 1px solid #36507a; padding-top: 5mm; display: flex; justify-content: space-between; }
.cover .band { position: absolute; left: 18mm; top: 120mm; width: 40mm; height: 3px; background: #f47230; }
.divider { background: #0B2545; color: white; }
.divider .inner { position: absolute; inset: 0; padding: 30mm 18mm; }
.divider .num { font-family: 'Gelasio', serif; font-size: 90pt; color: #f47230; line-height: 1; }
.divider.tr .num { color: #ff5a6e; }
.divider h1 { color: white; font-size: 36pt; margin-top: 8mm; }
.divider p { color: #c7d2de; font-size: 12pt; max-width: 140mm; line-height: 1.5; }
.toc-wrap { column-count: 2; column-gap: 8mm; }
.toc-item { display: flex; justify-content: space-between; font-size: 8.6pt; padding: 1.15mm 0; border-bottom: 1px solid #eef0f3; break-inside: avoid; }
.toc-item.sec { font-weight: 700; color: #0B2545; border-bottom: 1.5px solid #0B2545; margin-top: 3mm; font-size: 9.5pt; }
.toc-item span:last-child { color: #6b7280; }
.toc td.pg { text-align: right; color: #6b7280; width: 14mm; }
.toc tr.sec td { font-weight: 700; color: #0B2545; padding-top: 4mm; border-bottom: 1.5px solid #0B2545; }
"""


def img(name: str, half=False) -> str:
    data = base64.b64encode((CHARTS / f"{name}.png").read_bytes()).decode()
    cls = "chart half" if half else "chart"
    return f'<div class="{cls}"><img src="data:image/png;base64,{data}"/></div>'


def csv_table(name, cols=None, num=(), rename=None, fmt=None, index=True):
    df = pd.read_csv(TABLES / f"{name}.csv")
    if rename:
        df = df.rename(columns=rename)
    if cols:
        df = df[cols]
    return df_table(df, num=num, fmt=fmt)


def df_table(df, num=(), fmt=None):
    fmt = fmt or {}
    h = "<table class='t'><tr>" + "".join(
        f"<th class='{'num' if c in num else ''}'>{html.escape(str(c))}</th>" for c in df.columns) + "</tr>"
    for _, r in df.iterrows():
        h += "<tr>" + "".join(
            f"<td class='{'num' if c in num else ''}'>{fmt[c](r[c]) if c in fmt else r[c]}</td>" for c in df.columns) + "</tr>"
    return h + "</table>"


def render_block(b):
    k = b[0]
    if k == "p":
        return f"<p>{b[1]}</p>"
    if k == "cols":
        return "<div class='cols'>" + "".join(f"<p>{x}</p>" for x in b[1]) + "</div>"
    if k == "h2":
        return f"<h2>{b[1]}</h2>"
    if k == "img":
        return img(b[1])
    if k == "imgs":
        return img(b[1], True) + " " + img(b[2], True)
    if k == "box":
        style = b[3] if len(b) > 3 else ""
        items = "".join(f"<li>{x}</li>" for x in b[2])
        return f"<div class='box {style}'><h3>{b[1]}</h3><ul>{items}</ul></div>"
    if k == "html":
        return b[1]
    if k == "kpis":
        return "<div class='kpis'>" + "".join(
            f"<div class='kpi {c}'><div class='v'>{v}</div><div class='l'>{l}</div></div>" for v, l, c in b[1]) + "</div>"
    if k == "table":
        return b[1]()
    raise ValueError(k)


def page(p, n, section):
    if p.get("raw"):
        return p["raw"](n)
    tag_cls = "tag tr" if section == "Türkiye" else "tag"
    body = "".join(render_block(b) for b in p["blocks"])
    return f"""<section class="page">
<div class="runner"><span><b>Markets Lab</b> · Annual Outlook 2026/27</span><span>{section}</span></div>
<div class="{tag_cls}">{p['tag']}</div>
<h1>{p['title']}</h1>
{f'<div class="dek">{p["dek"]}</div>' if p.get('dek') else ''}
{body}
<div class="folio"><span>Not investment advice. Data to 11 Dec 2026 unless stated.</span><span>{n}</span></div>
</section>"""


def splice(pages, after, extra_blocks, extra_img=None):
    out = []
    for p in pages:
        t = p.get("toc")
        if t in extra_blocks and "blocks" in p:
            p = dict(p, blocks=list(p["blocks"]))
            b = extra_blocks[t]
            if b[0] == "box":
                p["blocks"].append(b)
            else:
                p["blocks"].insert(1, b)
        if extra_img and t in extra_img:
            p = dict(p, blocks=list(p["blocks"]))
            p["blocks"].insert(1, ("img", extra_img[t]))
        out.append(p)
        if t in after:
            out.append(after[t])
            # allow chains (an inserted page can itself be a key)
            nxt = after[t].get("toc")
            while nxt in after:
                out.append(after[nxt])
                nxt = after[nxt].get("toc")
    return out


def build():
    import content_extra as cx
    global GLOBAL, TURKEY
    GLOBAL = splice(GLOBAL, cx.GLOBAL_AFTER, cx.GLOBAL_EXTRA_BLOCKS, cx.GLOBAL_EXTRA_IMG)
    TURKEY = splice(TURKEY, cx.TURKEY_AFTER, cx.TURKEY_EXTRA_BLOCKS)
    pages = [(p, "Front") for p in FRONT] + [(p, "Global Markets") for p in GLOBAL] + \
            [(p, "Türkiye") for p in TURKEY] + [(p, "Appendix") for p in BACK]
    content_misc.TOC_ITEMS.clear()
    for i, (p, s) in enumerate(pages):
        if p.get("toc"):
            content_misc.TOC_ITEMS.append((p["toc"], i + 1, p.get("section_start", False)))
    html_pages = [page(p, i + 1, s) for i, (p, s) in enumerate(pages)]
    doc = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(html_pages)}</body></html>"
    OUT_HTML.write_text(doc, encoding="utf-8")
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--no-pdf-header-footer", f"--print-to-pdf={OUT_PDF}", OUT_HTML.as_uri()],
                   check=True, capture_output=True)
    print(f"{len(html_pages)} pages -> {OUT_PDF}")


if __name__ == "__main__":
    build()
