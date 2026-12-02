"""Shared types, config loading, HTTP client and run-to-run state."""
from __future__ import annotations

import hashlib
import json
import os
import re
from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

import httpx
import yaml

ROOT = Path(__file__).resolve().parent.parent
UA = "agentic-news-bulletin/0.1 (+https://github.com/; RSS reader)"
FREQ_DAYS = {"daily": 1, "weekly": 7}


def now() -> datetime:
    return datetime.now(timezone.utc)


# ---------------------------------------------------------------- config
EFFORTS = ("low", "medium", "high", "xhigh", "max")


def load_config(path: str | Path = ROOT / "config.yaml", llm_overrides: dict | None = None, **overrides: Any) -> dict:
    llm_overrides = llm_overrides or {}
    cfg = yaml.safe_load(Path(path).read_text())
    b = cfg["bulletin"]
    for k, v in overrides.items():
        if v is not None:
            b[k] = v
    if b["frequency"] not in FREQ_DAYS:
        raise ValueError(f"frequency must be one of {list(FREQ_DAYS)}, got {b['frequency']!r}")
    b["top_k"] = int(b["top_k"])
    if not 1 <= b["top_k"] <= 50:
        raise ValueError(f"top_k must be between 1 and 50, got {b['top_k']}")

    # Model and effort: CLI flag > environment variable (e.g. a GitHub Actions variable) > config.yaml
    llm = cfg["llm"]
    llm["model"] = (llm_overrides.get("model") or os.environ.get("BULLETIN_MODEL") or llm["model"]).strip()
    llm["effort"] = (llm_overrides.get("effort") or os.environ.get("BULLETIN_EFFORT") or llm.get("effort", "medium")).strip()
    if not re.fullmatch(r"claude-[a-z0-9.\-]+", llm["model"]):
        raise ValueError(f"model must be a Claude model id like claude-sonnet-5-5, got {llm['model']!r}")
    if llm["effort"] not in EFFORTS:
        raise ValueError(f"effort must be one of {EFFORTS}, got {llm['effort']!r}")
    return cfg


def http() -> httpx.Client:
    headers = {"User-Agent": UA}
    return httpx.Client(headers=headers, timeout=20, follow_redirects=True)


def github_headers() -> dict:
    h = {"Accept": "application/vnd.github+json"}
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        h["Authorization"] = f"Bearer {tok}"
    return h


# ---------------------------------------------------------------- items
_TRACKING = re.compile(r"^(utm_|ref$|ref_|fbclid|gclid|mc_|source$|oc$)")


def is_safe_url(url: str | None) -> bool:
    """Only plain http(s) links reach the page: blocks javascript:, data:, file: and similar from hostile feeds."""
    if not url or any(c in url for c in "\n\r\t <>\"'`"):
        return False
    p = urlparse(url.strip())
    return p.scheme in ("http", "https") and bool(p.netloc)


def drop_unsafe_links(items: list["Item"]) -> list["Item"]:
    out = []
    for it in items:
        it.refs = [r for r in it.refs if is_safe_url(r.url)]
        if is_safe_url(it.url):
            out.append(it)
    return out


def canonical_url(url: str) -> str:
    p = urlparse(url.strip())
    q = [(k, v) for k, v in parse_qsl(p.query) if not _TRACKING.match(k)]
    path = p.path.rstrip("/") or "/"
    return urlunparse((p.scheme.lower() or "https", p.netloc.lower().removeprefix("www."), path, "", urlencode(q), ""))


def item_id(url: str) -> str:
    return hashlib.sha1(canonical_url(url).encode()).hexdigest()[:10]


@dataclass
class Reference:
    source: str
    url: str
    published: str | None = None


@dataclass
class Item:
    title: str
    url: str
    source: str
    category: str
    published: datetime | None
    text: str = ""                    # cleaned description/abstract (what Claude is allowed to summarise)
    weight: float = 1.0
    points: int = 0                   # HN points / social signal
    refs: list[Reference] = field(default_factory=list)   # every source reporting this story
    score: float = 0.0
    follow_up_of: str | None = None   # date of earlier bulletin that covered a related story
    # filled by curation
    headline: str | None = None
    summary: str | None = None
    why_it_matters: str | None = None
    impact: str | None = None         # high | medium | low
    action: str | None = None         # try it | upgrade | evaluate | watch | ...
    affects: list[str] = field(default_factory=list)
    quick_example: str | None = None
    tags: list[str] = field(default_factory=list)

    @property
    def id(self) -> str:
        return item_id(self.url)

    def to_json(self) -> dict:
        d = asdict(self)
        d["id"] = self.id
        d["published"] = self.published.isoformat() if self.published else None
        return d


_TAG = re.compile(r"<[^>]+>")
_WS = re.compile(r"\s+")


def clean_text(html: str, limit: int = 1200) -> str:
    import html as _h
    t = _WS.sub(" ", _h.unescape(_TAG.sub(" ", html or ""))).strip()
    return t[:limit] + ("…" if len(t) > limit else "")


# ---------------------------------------------------------------- state
class State:
    """Remembers what earlier bulletins published so each run is 'in sync' with the last one."""

    def __init__(self, path: Path):
        self.path = path
        self.data: dict = {"last_run": {}, "published": {}, "stars": {}, "models_seen": {}, "history": [],
                           "trends": {}, "topic_counts": {}}
        if path.exists():
            self.data.update(json.loads(path.read_text()))

    def last_run(self, frequency: str) -> datetime | None:
        v = self.data["last_run"].get(frequency)
        return datetime.fromisoformat(v) if v else None

    def window_start(self, frequency: str, overlap_hours: int) -> datetime:
        default = now() - timedelta(days=FREQ_DAYS[frequency])
        last = self.last_run(frequency)
        if last is None:
            return default
        # never look back further than 2 periods even if a run was skipped for a long time
        return max(last - timedelta(hours=overlap_hours), now() - timedelta(days=2 * FREQ_DAYS[frequency]))

    def is_due(self, frequency: str) -> bool:
        last = self.last_run(frequency)
        return last is None or now() - last >= timedelta(days=FREQ_DAYS[frequency], hours=-2)

    def was_published(self, item: Item) -> bool:
        return any(canonical_url(r.url) in self.data["published"] for r in item.refs) or \
            canonical_url(item.url) in self.data["published"]

    def published_titles(self) -> list[tuple[str, str]]:
        return [(v["title"], v["date"]) for v in self.data["published"].values()]

    def previous_trends(self) -> list[str]:
        return sorted(self.data.get("trends", {}), key=lambda k: self.data["trends"][k]["last_seen"], reverse=True)[:10]

    def record(self, frequency: str, items: list[Item], stars: dict, model_ids: list[str], report_path: str,
               trends: list[str] = (), topic_counts: dict | None = None):
        ts = now()
        day = ts.date().isoformat()
        tr = self.data.setdefault("trends", {})
        for name in trends:
            tr.setdefault(name, {"first_seen": day, "editions": 0})
            tr[name]["last_seen"] = day
            tr[name]["editions"] += 1
        if topic_counts is not None:
            self.data.setdefault("topic_counts", {})[frequency] = topic_counts
        self.data["last_run"][frequency] = ts.isoformat()
        for it in items:
            for u in {it.url, *(r.url for r in it.refs)}:
                self.data["published"][canonical_url(u)] = {"title": it.title, "date": ts.date().isoformat()}
        self.data["stars"] = {"at": ts.isoformat(), "values": stars}
        for m in model_ids:
            self.data["models_seen"].setdefault(m, ts.date().isoformat())
        self.data["history"].append({"date": ts.isoformat(), "frequency": frequency, "items": len(items), "report": report_path})
        # keep the published map bounded (~90 days)
        cutoff = (ts - timedelta(days=90)).date().isoformat()
        self.data["published"] = {k: v for k, v in self.data["published"].items() if v["date"] >= cutoff}
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.data, indent=1))
