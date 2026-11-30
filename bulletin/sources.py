"""Fetchers. Every item keeps the exact URL it came from so references stay verifiable."""
from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

import feedparser

from .core import Item, Reference, clean_text, github_headers, http, now

log = logging.getLogger("bulletin")


def _dt(entry) -> datetime | None:
    for k in ("published_parsed", "updated_parsed"):
        t = entry.get(k)
        if t:
            return datetime(*t[:6], tzinfo=timezone.utc)
    for k in ("published", "updated"):
        if entry.get(k):
            try:
                return parsedate_to_datetime(entry[k]).astimezone(timezone.utc)
            except Exception:
                pass
    return None


# ---------------------------------------------------------------- RSS / Atom
def fetch_feed(src: dict, since: datetime) -> list[Item]:
    with http() as c:
        r = c.get(src["url"])
        r.raise_for_status()
    feed = feedparser.parse(r.content)
    out = []
    for e in feed.entries[: src.get("max_items", 60)]:
        pub = _dt(e)
        if pub is None or pub < since or not e.get("link"):
            continue
        source = src["name"]
        # Google News items carry the real publisher in <source>
        if "news.google.com" in src["url"] and e.get("source", {}).get("title"):
            source = f"{e['source']['title']} (via Google News)"
        text = clean_text(e.get("summary") or e.get("description") or "")
        title = clean_text(e.get("title", ""), 300)
        out.append(Item(title=title, url=e.link, source=source, category=src.get("category", "news"),
                        published=pub, text=text, weight=src.get("weight", 1.0),
                        refs=[Reference(source, e.link, pub.isoformat())]))
    return out


# ---------------------------------------------------------------- Hacker News
def fetch_hn(cfg: dict, since: datetime) -> list[Item]:
    items: dict[str, Item] = {}
    with http() as c:
        for q in cfg["queries"]:
            r = c.get("https://hn.algolia.com/api/v1/search", params={
                "query": q, "tags": "story", "hitsPerPage": 50,
                "numericFilters": f"created_at_i>{int(since.timestamp())},points>={cfg['min_points']}"})
            if r.status_code != 200:
                continue
            for h in r.json().get("hits", []):
                hn_url = f"https://news.ycombinator.com/item?id={h['objectID']}"
                url = h.get("url") or hn_url
                if url in items:
                    continue
                pub = datetime.fromtimestamp(h["created_at_i"], timezone.utc)
                items[url] = Item(
                    title=h["title"], url=url, source="Hacker News", category="community", published=pub,
                    text=clean_text(h.get("story_text") or "") or f"Hacker News discussion: {h.get('points')} points, {h.get('num_comments')} comments.",
                    weight=1.0, points=h.get("points") or 0,
                    refs=[Reference("Hacker News discussion", hn_url, pub.isoformat())] +
                         ([Reference(_domain(url), url, pub.isoformat())] if h.get("url") else []))
    return list(items.values())


def _domain(url: str) -> str:
    from urllib.parse import urlparse
    return urlparse(url).netloc.removeprefix("www.")


# ---------------------------------------------------------------- GitHub frameworks
def fetch_framework(fw: dict, since: datetime) -> tuple[dict, list[Item]]:
    repo = fw["repo"]
    with http() as c:
        c.headers.update(github_headers())
        r = c.get(f"https://api.github.com/repos/{repo}")
        if r.status_code != 200:
            log.warning("GitHub %s -> %s %s", repo, r.status_code, r.text[:120])
            return {"name": fw["name"], "repo": repo, "kind": fw.get("kind"), "error": r.status_code}, []
        meta = r.json()
        rel = c.get(f"https://api.github.com/repos/{repo}/releases", params={"per_page": 10})
        releases = rel.json() if rel.status_code == 200 else []
    stable = [x for x in releases if not x.get("draft")]
    latest = next((x for x in stable if not x.get("prerelease")), stable[0] if stable else None)
    in_window = [x for x in stable if x.get("published_at") and
                 datetime.fromisoformat(x["published_at"].replace("Z", "+00:00")) >= since]
    row = {
        "name": fw["name"], "repo": repo, "kind": fw.get("kind", "framework"),
        "url": meta["html_url"], "language": meta.get("language"), "stars": meta["stargazers_count"],
        "forks": meta["forks_count"], "open_issues": meta["open_issues_count"],
        "license": (meta.get("license") or {}).get("spdx_id"), "pushed_at": meta.get("pushed_at"),
        "latest_release": latest and latest["tag_name"], "latest_release_url": latest and latest["html_url"],
        "latest_release_at": latest and latest.get("published_at"), "releases_in_window": len(in_window),
    }
    news = []
    if fw.get("release_news", True) and in_window:
        # one story per project: the newest release, with the notes of every release in the period
        head = in_window[0]
        pub = datetime.fromisoformat(head["published_at"].replace("Z", "+00:00"))
        tags = [x["tag_name"] for x in in_window]
        title = f"{fw['name']} {head['tag_name']} released" + (f" ({len(tags)} releases this period)" if len(tags) > 1 else "")
        notes = " ".join(f"[{x['tag_name']}] {clean_text(x.get('body') or '', 900)}" for x in in_window[:4])
        news.append(Item(title=title, url=head["html_url"], source=f"GitHub releases · {repo}",
                         category="frameworks" if fw.get("kind") != "inference" else "infra",
                         published=pub, text=notes[:2000],
                         weight=1.2 if not head.get("prerelease") else 0.8,
                         refs=[Reference(f"GitHub release {x['tag_name']}", x["html_url"], x["published_at"])
                               for x in in_window[:4]]))
    return row, news


# ---------------------------------------------------------------- model landscape
def fetch_openrouter(cfg: dict) -> list[dict]:
    with http() as c:
        data = c.get("https://openrouter.ai/api/v1/models").json()["data"]
    rows = []
    for m in data:
        mid = m["id"]
        provider = mid.split("/")[0]
        # skip router aliases (~x) and variants like :free / :batch / :extended
        if mid.startswith("~") or ":" in mid or provider not in cfg["providers"]:
            continue
        p = m.get("pricing") or {}
        try:
            pin, pout = float(p.get("prompt", 0)) * 1e6, float(p.get("completion", 0)) * 1e6
        except ValueError:
            continue
        if pin <= 0 and pout <= 0:
            continue
        arch = m.get("architecture") or {}
        params = m.get("supported_parameters") or []
        rows.append({
            "id": mid, "name": m["name"], "provider": provider,
            "created": datetime.fromtimestamp(m["created"], timezone.utc).date().isoformat(),
            "context": m.get("context_length"), "input_per_m": round(pin, 3), "output_per_m": round(pout, 3),
            "blended_per_m": round((3 * pin + pout) / 4, 3),
            "vision": "image" in (arch.get("input_modalities") or []),
            "tools": "tools" in params, "reasoning": "reasoning" in params or "include_reasoning" in params,
            "url": f"https://openrouter.ai/{mid}",
        })
    from datetime import timedelta
    cutoff = (now() - timedelta(days=cfg.get("max_age_days", 365))).date().isoformat()
    rows = [r for r in rows if r["created"] >= cutoff]
    rows.sort(key=lambda r: r["created"], reverse=True)
    out, per = [], {}
    for r in rows:
        if per.get(r["provider"], 0) < cfg["per_provider"]:
            per[r["provider"]] = per.get(r["provider"], 0) + 1
            out.append(r)
    return out


def fetch_hf(cfg: dict) -> dict:
    expand = ["safetensors", "downloads", "likes", "createdAt", "trendingScore", "pipeline_tag"]
    out = {}
    with http() as c:
        for key, tag in (("text", "text-generation"), ("vision", "image-text-to-text")):
            r = c.get("https://huggingface.co/api/models", params=[("pipeline_tag", tag), ("sort", "trendingScore"),
                       ("limit", cfg["trending_limit"])] + [("expand[]", e) for e in expand])
            rows = []
            for m in r.json():
                total = (m.get("safetensors") or {}).get("total")
                rows.append({"id": m["id"], "params_b": round(total / 1e9, 2) if total else None,
                             "downloads": m.get("downloads", 0), "likes": m.get("likes", 0),
                             "trending": m.get("trendingScore", 0), "created": (m.get("createdAt") or "")[:10],
                             "url": f"https://huggingface.co/{m['id']}"})
            out[key] = rows
    lim, n = cfg["slm_max_params_b"], cfg["show_top"]
    text = [r for r in out["text"] if r["params_b"]]           # skip GGUF/quant mirrors without safetensors
    return {
        "slm": [r for r in text if r["params_b"] <= lim][:n],
        "llm": [r for r in text if r["params_b"] > lim][:n],
        "vlm": [r for r in out["vision"] if r["params_b"]][:n],
        "slm_max_params_b": lim,
    }


def fetch_artificial_analysis(cfg: dict) -> list[dict] | None:
    import os
    key = os.environ.get("ARTIFICIAL_ANALYSIS_API_KEY")
    if not key:
        return None
    with http() as c:
        r = c.get("https://artificialanalysis.ai/api/v2/data/llms/models", headers={"x-api-key": key})
        r.raise_for_status()
        data = r.json().get("data", [])
    rows = []
    for m in data:
        ev, pr = m.get("evaluations") or {}, m.get("pricing") or {}
        idx = ev.get("artificial_analysis_intelligence_index")
        if idx is None:
            continue
        rows.append({"name": m.get("name"), "creator": (m.get("model_creator") or {}).get("name"),
                     "intelligence": idx, "coding": ev.get("artificial_analysis_coding_index"),
                     "price_blended": pr.get("price_1m_blended_3_to_1"),
                     "tokens_per_s": m.get("median_output_tokens_per_second"),
                     "ttft_s": m.get("median_time_to_first_token_seconds"),
                     "url": f"https://artificialanalysis.ai/models/{m.get('slug', '')}"})
    rows.sort(key=lambda r: r["intelligence"], reverse=True)
    return rows[: cfg["show_top"]]


# ---------------------------------------------------------------- orchestration
def collect(cfg: dict, since: datetime) -> dict:
    """Fetch everything in parallel. Failures in one source never sink the bulletin."""
    errors: list[str] = []
    items: list[Item] = []
    fw_rows: list[dict] = []
    src = cfg["sources"]

    def guard(name, fn, *a):
        try:
            return fn(*a)
        except Exception as e:  # noqa: BLE001
            log.warning("source %s failed: %s", name, e)
            errors.append(f"{name}: {type(e).__name__}: {e}"[:200])
            return None

    with ThreadPoolExecutor(max_workers=12) as pool:
        feed_f = [pool.submit(guard, f["name"], fetch_feed, f, since) for f in src["feeds"]]
        hn_f = pool.submit(guard, "Hacker News", fetch_hn, src["hackernews"], since) if src["hackernews"]["enabled"] else None
        fw_f = [pool.submit(guard, fw["repo"], fetch_framework, fw, since) for fw in cfg["frameworks"]]
        mc = cfg["models_comparison"]
        or_f = pool.submit(guard, "OpenRouter", fetch_openrouter, mc["openrouter"]) if mc["openrouter"]["enabled"] else None
        hf_f = pool.submit(guard, "Hugging Face", fetch_hf, mc["huggingface"]) if mc["huggingface"]["enabled"] else None
        aa_f = pool.submit(guard, "Artificial Analysis", fetch_artificial_analysis, mc["artificial_analysis"]) \
            if mc["artificial_analysis"]["enabled"] else None

        for f in feed_f:
            items += f.result() or []
        if hn_f:
            items += hn_f.result() or []
        for f in fw_f:
            res = f.result()
            if res:
                fw_rows.append(res[0])
                items += res[1]
    return {
        "items": items, "frameworks": fw_rows,
        "openrouter": (or_f.result() if or_f else None) or [],
        "hf": hf_f.result() if hf_f else None,
        "aa": aa_f.result() if aa_f else None,
        "errors": errors, "fetched_at": now().isoformat(),
    }
