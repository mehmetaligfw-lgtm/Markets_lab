"""Small helpers shared by the content files."""
import html as _html


def T(rows, header, num=()):
    """Render a simple table from a list of rows."""
    h = "<table class='t'><tr>" + "".join(
        f"<th class='{'num' if c in num else ''}'>{_html.escape(c)}</th>" for c in header) + "</tr>"
    for r in rows:
        h += "<tr>" + "".join(
            f"<td class='{'num' if header[i] in num else ''}'>{v}</td>" for i, v in enumerate(r)) + "</tr>"
    return h + "</table>"


def divider(num, title, text, toc=None, turkey=False):
    cls = "page divider tr" if turkey else "page divider"

    def raw(n):
        return (f"<section class='{cls}'><div class='inner'><div class='num'>{num}</div>"
                f"<h1>{title}</h1><p>{text}</p></div>"
                f"<div class='folio' style='color:#6b84a3'><span>Markets Lab · Annual Outlook 2026/27</span><span>{n}</span></div></section>")
    return {"raw": raw, "toc": toc, "section_start": True}
