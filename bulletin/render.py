"""Render the bulletin as a self-contained HTML page (with charts) and as Markdown (for Slack/email/GitHub)."""
from __future__ import annotations

import math
from collections import Counter
from datetime import datetime
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

TEMPLATES = Path(__file__).parent / "templates"


def _fmt_int(n):
    if n is None:
        return "—"
    return f"{n/1e6:.1f}M" if n >= 1e6 else f"{n/1e3:.1f}k" if n >= 1e3 else str(n)


def _fmt_ctx(n):
    if not n:
        return "—"
    k, m = (1024, 1024 * 1024) if n % 1024 == 0 else (1000, 1_000_000)   # 1048576 → 1M, 131072 → 128K
    return f"{n/m:.2f}".rstrip("0").rstrip(".") + "M" if n >= m else f"{round(n/k)}K"


def _fmt_price(p):
    return "—" if p is None else f"${p:,.2f}" if p >= 0.1 else f"${p:,.3f}"


def _ago(iso):
    if not iso:
        return "—"
    d = datetime.fromisoformat(str(iso).replace("Z", "+00:00"))
    days = (datetime.now(d.tzinfo) - d).days
    return "today" if days <= 0 else f"{days}d ago"


def bars(rows, value_key, label_key, log=False):
    """Pre-compute bar widths (0-100%) so the template stays dumb. log scale for prices spanning decades."""
    vals = [r[value_key] for r in rows if r.get(value_key) is not None]
    if not vals:
        return []
    f = (lambda v: math.log10(1 + v * 100)) if log else (lambda v: v)
    top = max(f(v) for v in vals) or 1
    return [{"label": r[label_key], "value": r[value_key], "pct": max(1.5, 100 * f(r[value_key]) / top), "row": r}
            for r in rows if r.get(value_key) is not None]


def render(ctx: dict, out_dir: Path, stem: str) -> dict[str, Path]:
    env = Environment(loader=FileSystemLoader(TEMPLATES), autoescape=select_autoescape(["html", "j2"]),
                      trim_blocks=True, lstrip_blocks=True)
    env.filters.update(fint=_fmt_int, fctx=_fmt_ctx, fprice=_fmt_price, ago=_ago)

    fw = sorted([r for r in ctx["frameworks"] if "stars" in r], key=lambda r: -r["stars"])
    ctx["charts"] = {
        "stars": bars(fw, "stars", "name"),
        "price": bars(sorted(ctx["openrouter"], key=lambda r: r["blended_per_m"]), "blended_per_m", "name", log=True),
        "aa": bars(ctx["aa"] or [], "intelligence", "name"),
        "categories": bars([{"c": c, "n": n} for c, n in Counter(i.category for i in ctx["items"]).most_common()], "n", "c"),
    }
    ctx["frameworks_sorted"] = fw
    ctx["frameworks_missing"] = sum(1 for r in ctx["frameworks"] if "stars" not in r)
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = {}
    for ext, tpl in (("html", "bulletin.html.j2"), ("md", "bulletin.md.j2")):
        p = out_dir / f"{stem}.{ext}"
        p.write_text(env.get_template(tpl).render(**ctx))
        paths[ext] = p
        (out_dir / f"latest.{ext}").write_text(p.read_text())
    write_index(out_dir, ctx["title"])
    return paths


def write_index(out_dir: Path, title: str) -> None:
    """index.html = latest edition + archive of every past edition (what GitHub Pages serves at /)."""
    import html
    editions = sorted((p for p in out_dir.glob("20*-*.html")), reverse=True)
    rows = "\n".join(f'<li><a href="{p.name}">{p.stem[:10]}</a> · {p.stem[11:]}</li>' for p in editions)
    (out_dir / "index.html").write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(title)}</title>
<style>:root{{color-scheme:light dark}}body{{margin:0;font:16px/1.6 system-ui,sans-serif;background:Canvas;color:CanvasText}}
main{{max-width:640px;margin:0 auto;padding:40px 16px}}a{{color:#2a78d6}}li{{margin:6px 0}}</style></head>
<body><main><h1>{html.escape(title)}</h1>
<p>Daily/weekly briefing for developers building with AI agents: model and framework comparison, trends, top stories,
startup buzz and two knowledge games.</p>
<p><a href="latest.html"><strong>→ Read the latest edition</strong></a></p>
<h2>Archive</h2><ul>{rows}</ul></main></body></html>""")
