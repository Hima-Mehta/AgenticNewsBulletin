"""Dedupe across sources, drop what earlier bulletins already covered, and score relevance."""
from __future__ import annotations

import math
import re
from concurrent.futures import ThreadPoolExecutor

from .core import Item, State, canonical_url, http, now

_WORD = re.compile(r"[a-z0-9][a-z0-9.\-]+")
_STOP = set(("the a an and or of for to in on with by from at is are new how why what your you we our this that its as "
             "via vs into about release released releases period launches launch introduces introducing announces").split())


def _tokens(title: str) -> set[str]:
    return {w for w in _WORD.findall(title.lower()) if w not in _STOP and len(w) > 2}


def _similar(a: set[str], b: set[str], threshold: float = 0.55) -> bool:
    if not a or not b:
        return False
    return len(a & b) / min(len(a), len(b)) >= threshold and len(a & b) >= 3


def dedupe(items: list[Item]) -> list[Item]:
    """Merge the same story reported by several sources; keep every source as a reference."""
    by_url: dict[str, Item] = {}
    for it in items:
        key = canonical_url(it.url)
        if key in by_url:
            _merge(by_url[key], it)
        else:
            by_url[key] = it
    clusters: list[tuple[set[str], Item]] = []
    for it in sorted(by_url.values(), key=lambda x: -x.weight):
        toks = _tokens(it.title)
        for ctoks, head in clusters:
            # release items from two different repos are different stories, however alike their titles
            if _is_release(it) and _is_release(head) and it.source != head.source:
                continue
            if _similar(toks, ctoks):
                _merge(head, it)
                break
        else:
            clusters.append((toks, it))
    return [head for _, head in clusters]


def _is_release(it: Item) -> bool:
    return it.source.startswith("GitHub releases")


def _merge(head: Item, other: Item) -> None:
    seen = {canonical_url(r.url) for r in head.refs}
    head.refs += [r for r in other.refs if canonical_url(r.url) not in seen]
    head.points = max(head.points, other.points)
    if len(other.text) > len(head.text) and not head.text:
        head.text = other.text
    if other.published and (head.published is None or other.published < head.published):
        head.published = other.published


def sync_with_history(items: list[Item], state: State) -> list[Item]:
    """Drop stories already published; flag new developments on earlier stories as follow-ups."""
    prior = [(_tokens(t), d) for t, d in state.published_titles()]
    out = []
    for it in items:
        if state.was_published(it):
            continue
        toks = _tokens(it.title)
        for ptoks, date in prior:
            if _similar(toks, ptoks, 0.7):
                it.follow_up_of = date
                break
        out.append(it)
    return out


def score(items: list[Item], cfg: dict) -> list[Item]:
    kw = cfg["relevance_keywords"]
    t = now()
    for it in items:
        hay = f"{it.title} {it.text[:400]}".lower()
        rel = 2.0 * sum(k in hay for k in kw["strong"]) + 1.2 * sum(k in hay for k in kw["models"]) + \
            1.0 * sum(k in hay for k in kw["infra"])
        age_h = max(1.0, (t - it.published).total_seconds() / 3600) if it.published else 72
        recency = 1 / (1 + age_h / 72)
        social = math.log10(1 + it.points)
        coverage = 0.8 * (len({r.source for r in it.refs}) - 1)
        it.score = round(it.weight * (1 + min(rel, 10)) * (0.6 + recency) + 1.5 * social + coverage
                         - (1.5 if it.follow_up_of else 0), 3)
    return sorted(items, key=lambda x: -x.score)


def diversify(items: list[Item], k: int, max_per_source: int = 4) -> list[Item]:
    """Heuristic top-K that avoids one noisy source dominating."""
    out, per = [], {}
    for it in items:
        src = it.source.split(" · ")[0]
        if per.get(src, 0) >= max_per_source:
            continue
        per[src] = per.get(src, 0) + 1
        out.append(it)
        if len(out) == k:
            break
    return out


def verify_links(items: list[Item]) -> list[str]:
    """Check every reference URL resolves. Broken references are removed; items left with none are dropped."""
    broken: list[str] = []

    def ok(url: str) -> bool:
        try:
            with http() as c:
                r = c.head(url)
                if r.status_code in (403, 405, 429) or r.status_code >= 500:  # many sites reject HEAD/bots
                    r = c.get(url, headers={"Range": "bytes=0-2048"})
                return r.status_code < 400 or r.status_code in (403, 429)
        except Exception:
            return False

    urls = sorted({r.url for it in items for r in it.refs} | {it.url for it in items})
    with ThreadPoolExecutor(max_workers=16) as pool:
        status = dict(zip(urls, pool.map(ok, urls)))
    for it in items:
        it.refs = [r for r in it.refs if status.get(r.url)]
        if not status.get(it.url):
            broken.append(it.url)
            if it.refs:
                it.url = it.refs[0].url
    return broken


def topic_heat(stories: list[Item], topics: dict[str, list[str]]) -> dict[str, dict]:
    """Share of stories mentioning each topic. Grounded, countable trend signal (no LLM)."""
    pats = {}
    for name, kws in topics.items():
        parts = [re.escape(k[:-1]) + r"\w*" if k.endswith("*") else re.escape(k) + r"\b" for k in kws]
        pats[name] = re.compile(r"(?<![\w-])(?:" + "|".join(parts) + ")", re.I)
    n = max(1, len(stories))
    out = {}
    for name, pat in pats.items():
        hits = [s for s in stories if pat.search(f"{s.title} {s.text[:600]}")]
        out[name] = {"count": len(hits), "share": round(100 * len(hits) / n, 1),
                     "examples": [{"title": h.title, "url": h.url} for h in sorted(hits, key=lambda x: -x.score)[:3]]}
    return out
