"""CLI:  python -m bulletin run [--frequency daily|weekly] [--top-k N] [--no-llm] [--force] [--dry-run]"""
from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

from . import curate as cur
from .core import ROOT, State, drop_unsafe_links, load_config, now
from .rank import dedupe, diversify, score, sync_with_history, topic_heat, verify_links
from .render import render
from .sources import collect

log = logging.getLogger("bulletin")


def run(args) -> int:
    cfg = load_config(args.config, llm_overrides={"model": args.model, "effort": args.effort},
                      frequency=args.frequency, top_k=args.top_k)
    b = cfg["bulletin"]
    freq, k = b["frequency"], b["top_k"]
    state = State(ROOT / b["state_file"])

    if not args.force and not state.is_due(freq):
        log.info("Not due: last %s bulletin was %s. Use --force to run anyway.", freq, state.last_run(freq))
        return 0

    since, until = state.window_start(freq, b["overlap_hours"]), now()
    log.info("Building %s bulletin, top_k=%d, model=%s (effort %s), window %s → %s",
             freq, k, cfg["llm"]["model"], cfg["llm"]["effort"], since, until)

    data = collect(cfg, since)
    raw = drop_unsafe_links(data["items"])
    stories = dedupe(raw)
    fresh = sync_with_history(stories, state)
    ranked = score(fresh, cfg)
    log.info("fetched %d items → %d stories → %d not yet published", len(raw), len(stories), len(fresh))

    # star deltas vs the previous bulletin keep the comparison "in sync" with last time
    prev_stars = (state.data.get("stars") or {}).get("values", {})
    # if GitHub failed for a repo (e.g. rate limit), show the last known row, clearly marked as cached
    cache = state.data.setdefault("frameworks_cache", {})
    for i, row in enumerate(data["frameworks"]):
        if "error" in row and row["repo"] in cache:
            data["frameworks"][i] = {**cache[row["repo"]], "stale": cache[row["repo"]].get("fetched", "earlier")}
        elif "stars" in row:
            cache[row["repo"]] = {**row, "fetched": until.date().isoformat()}
    for row in data["frameworks"]:
        if row.get("stale"):
            row["stars_delta"] = None
            continue
        if "stars" in row and row["repo"] in prev_stars:
            row["stars_delta"] = row["stars"] - prev_stars[row["repo"]]
        else:
            row["stars_delta"] = None
    star_deltas = {r["repo"]: r["stars_delta"] for r in data["frameworks"]}
    for m in data["openrouter"]:
        m["is_new"] = bool(state.data["models_seen"]) and m["id"] not in state.data["models_seen"]

    use_llm = {"auto": cur.has_credentials(), True: True, False: False}[cfg["llm"]["enabled"]] and not args.no_llm
    candidates = diversify(ranked, cfg["llm"]["max_candidates"], max_per_source=25) if use_llm else ranked
    broken: list[str] = []
    if b["verify_links"]:
        # verify before curation so Claude only sees candidates whose links work
        pool = candidates[: cfg["llm"]["max_candidates"]] if use_llm else diversify(candidates, k * 2)
        broken = verify_links(pool)
        candidates = [c for c in pool if c.refs]

    extras = {"tldr": [], "landscape_notes": [], "trends": [], "buzz": [], "quiz": [], "usage": None}
    mode = "heuristic ranking (no LLM)"
    if use_llm:
        try:
            items, extras = cur.curate(cfg, candidates, data, star_deltas, state.previous_trends())
            mode = f"Claude ({extras['usage']['model']})"
        except Exception as e:  # noqa: BLE001 — never lose the bulletin because the LLM step failed
            log.error("Claude curation failed, falling back to heuristic: %s", e)
            data["errors"].append(f"Claude curation: {e}"[:200])
            items = diversify(candidates, k, max_per_source=3)
    else:
        items = diversify(candidates, k, max_per_source=3)
    cur.fill_defaults(items)   # every story gets "why it matters", impact and a next step
    if not extras["buzz"]:
        extras["buzz"] = cur.fallback_buzz(candidates, cfg["llm"].get("startup_buzz", 8))
    if not extras["quiz"]:
        extras["quiz"] = data_quiz(data, until.date().isoformat())

    # trends: Claude's narrative trends, each resolved to real fetched evidence, tagged new vs continuing
    by_id = {c.id: c for c in candidates}
    rank_of = {it.id: i + 1 for i, it in enumerate(items)}
    seen_trends = state.data.get("trends", {})
    trends = [{
        "name": t.name, "explanation": t.explanation, "why": t.why_engineers_care, "maturity": t.maturity,
        "since": seen_trends.get(t.name, {}).get("first_seen"),
        "evidence": [{"id": i, "title": by_id[i].headline or by_id[i].title, "url": by_id[i].url, "source": by_id[i].source,
                      "rank": rank_of.get(i)} for i in t.evidence_ids],
    } for t in extras["trends"]]
    # topic heat: countable share of this period's stories per topic, vs the previous edition
    prev_heat = state.data.get("topic_counts", {}).get(freq) or {}
    heat = topic_heat(stories, cfg.get("trend_topics", {}))
    for name, h in heat.items():
        h["delta"] = round(h["share"] - prev_heat[name], 1) if name in prev_heat else None

    stem = f"{until.date().isoformat()}-{freq}"
    prev = state.last_run(freq)
    ctx = dict(
        title=b["title"], frequency=freq, date=until.date().isoformat(),
        window_start=since.strftime("%Y-%m-%d %H:%M"), window_end=until.strftime("%Y-%m-%d %H:%M"),
        previous_run=prev.date().isoformat() if prev else None,
        items=items, rank_of=rank_of, trends_list=trends, heat=heat,
        frameworks=data["frameworks"], openrouter=data["openrouter"], hf=data["hf"], aa=data["aa"],
        errors=data["errors"], fetched_at=data["fetched_at"], mode=mode, verify_links=b["verify_links"],
        stats={"raw": len(raw), "candidates": len(candidates), "already_published": len(stories) - len(fresh),
               "broken_links": len(broken)},
        **{k: v for k, v in extras.items() if k != "trends"},
    )
    out_dir = ROOT / b["output_dir"]
    paths = render(ctx, out_dir, stem)
    (out_dir / f"{stem}.json").write_text(json.dumps(
        {"meta": {k: v for k, v in ctx.items() if k in ("title", "frequency", "date", "window_start", "window_end", "mode", "stats", "errors")},
         "items": [i.to_json() for i in items], "frameworks": data["frameworks"], "models": data["openrouter"],
         "hf": data["hf"], "aa": data["aa"], "trends": trends, "topic_heat": heat,
         "startup_buzz": extras["buzz"], "quiz": extras["quiz"]}, indent=1, default=str))

    if args.dry_run:
        log.info("Dry run: state not updated")
    else:
        state.record(freq, items, {r["repo"]: r["stars"] for r in data["frameworks"] if "stars" in r},
                     [m["id"] for m in data["openrouter"]], str(paths["html"].relative_to(ROOT)),
                     trends=[t["name"] for t in trends], topic_counts={n: h["share"] for n, h in heat.items()})
    print(paths["html"])
    print(paths["md"])
    return 0


def data_quiz(data: dict, seed: str) -> list[dict]:
    """Quiz built from the comparison data, used when Claude is off. Every answer is a fetched number."""
    import random
    rnd, out = random.Random(seed), []

    def ask(pool, key, label, fmt, url_key="url", largest=True):
        pool = [p for p in pool if p.get(key) is not None]
        if len(pool) < 4:
            return
        for _ in range(30):   # the right answer must be unique: no ties
            opts = rnd.sample(pool, 4)
            vals = sorted((o[key] for o in opts), reverse=largest)
            if vals[0] != vals[1]:
                break
        else:
            return
        best = (max if largest else min)(opts, key=lambda p: p[key])
        out.append({"q": label, "options": [o["name"] for o in opts], "answer": opts.index(best),
                    "explain": "; ".join(f"{o['name']}: {fmt(o[key])}" for o in opts), "url": best.get(url_key), "id": None})

    fw = [f for f in data["frameworks"] if "stars" in f]
    ask(data["openrouter"], "context", "Which of these models has the largest context window?", lambda v: f"{v:,} tokens")
    ask(data["openrouter"], "output_per_m", "Which of these models is cheapest per 1M output tokens?", lambda v: f"${v:g}", largest=False)
    ask(fw, "stars", "Which of these projects has the most GitHub stars?", lambda v: f"{v:,} stars")
    ask(data["openrouter"], "input_per_m", "Which of these models costs the most per 1M input tokens?", lambda v: f"${v:g}")
    hf = [dict(m, name=m["id"].split("/")[-1]) for m in (data["hf"] or {}).get("vlm", [])]
    ask(hf, "params_b", "Which of these trending vision-language models is the largest?", lambda v: f"{v}B params")
    ask(fw, "releases_in_window", "Which of these projects shipped the most releases this period?", lambda v: f"{v} releases")
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="bulletin", description="Daily/weekly news bulletin for agentic-AI developers")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="build a bulletin")
    r.add_argument("--config", default=str(ROOT / "config.yaml"))
    r.add_argument("--frequency", choices=["daily", "weekly"])
    r.add_argument("--top-k", type=int, help="number of stories, 1..50")
    r.add_argument("--model", help="Claude model id, e.g. claude-sonnet-5-5 (default: env BULLETIN_MODEL or config.yaml)")
    r.add_argument("--effort", choices=["low", "medium", "high", "xhigh", "max"], help="Claude effort level")
    r.add_argument("--no-llm", action="store_true", help="skip Claude; heuristic ranking + source excerpts")
    r.add_argument("--force", action="store_true", help="run even if the period hasn't elapsed")
    r.add_argument("--dry-run", action="store_true", help="don't update state (next run sees the same window)")
    r.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO, format="%(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
