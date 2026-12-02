from datetime import timedelta
from pathlib import Path

from bulletin.core import Item, Reference, State, canonical_url, now
from bulletin.curate import (BuzzItem, Curation, CuratedItem, QuizQuestion, TldrPoint, Trend, apply_curation,
                             fill_defaults, validate_buzz, validate_quiz)
from bulletin.rank import topic_heat
from bulletin.rank import dedupe, sync_with_history


def mk(title, url, source="S", text=""):
    return Item(title=title, url=url, source=source, category="news", published=now() - timedelta(hours=3),
                text=text, refs=[Reference(source, url)])


def test_canonical_url_strips_tracking():
    assert canonical_url("https://www.Example.com/a/?utm_source=x&id=2") == "https://example.com/a?id=2"


def test_dedupe_merges_same_story_and_keeps_all_references():
    a = mk("OpenAI releases GPT-7 with 2M context window", "https://openai.com/gpt7", "OpenAI")
    b = mk("OpenAI releases GPT-7: 2M context window, cheaper pricing", "https://news.site/gpt7", "News")
    out = dedupe([a, b])
    assert len(out) == 1 and len(out[0].refs) == 2


def test_dedupe_keeps_releases_of_different_repos_apart():
    a = mk("CrewAI 1.15.47 released (3 releases this period)", "https://github.com/c/r/1", "GitHub releases · c/r")
    b = mk("Pydantic AI v2.77.0 released (4 releases this period)", "https://github.com/p/r/2", "GitHub releases · p/r")
    assert len(dedupe([a, b])) == 2


def test_sync_drops_published_and_flags_follow_ups(tmp_path: Path):
    st = State(tmp_path / "s.json")
    old = mk("LangGraph 2.0 adds durable agent memory store", "https://x.dev/lg2")
    st.record("weekly", [old], {}, [], "r.html")
    again = mk("LangGraph 2.0 adds durable agent memory store", "https://x.dev/lg2?utm_source=rss")
    follow = mk("LangGraph 2.0 durable agent memory store gets Postgres backend", "https://y.dev/lg-pg")
    out = sync_with_history([again, follow], State(tmp_path / "s.json"))
    assert [i.url for i in out] == ["https://y.dev/lg-pg"] and out[0].follow_up_of


def test_curation_rejects_unknown_ids_and_ungrounded_numbers():
    a = mk("Qwen4 released", "https://q.ai/4", text="Qwen4 has 32B parameters and a 256K context.")
    b = mk("Tool news", "https://t.ai/1", text="A new tool.")
    cur = Curation(
        startup_buzz=[], quiz=[], trends=[Trend(name="t", explanation="e", why_engineers_care="w", maturity="growing",
                                                evidence_ids=[a.id, "bogus"]), Trend(name="t2", explanation="e", why_engineers_care="w",
                                                maturity="emerging", evidence_ids=[a.id, b.id])],
        tldr=[TldrPoint(text="x", item_ids=[a.id, "bogus"]),
              TldrPoint(text="Qwen4 hit 9,000 users", item_ids=[a.id])], landscape_notes=[],
        items=[CuratedItem(id=a.id, headline="Qwen4: 32B model, 256K context", category="open-models",
                           summary="Qwen4 has 32B parameters.", why_it_matters="w", impact="high", action="evaluate",
                           affects=[], quick_example="", tags=[]),
               CuratedItem(id="bogus", headline="h", category="models", summary="s", why_it_matters="w",
                           impact="low", action="read", affects=[], quick_example="", tags=[]),
               CuratedItem(id=b.id, headline="Tool hits 10M users", category="industry", summary="Big.",
                           why_it_matters="Saves 40% of costs", impact="low", action="read", affects=[],
                           quick_example="", tags=[])])
    out = apply_curation(cur, [a, b], k=10)
    assert [i.id for i in out] == [a.id, b.id]
    assert out[0].headline.startswith("Qwen4:")            # numbers grounded in source → kept
    assert out[1].headline == "Tool news"                   # "10M" not in source → replaced by source title
    assert len(cur.tldr) == 1 and cur.tldr[0].item_ids == [a.id]         # "9,000" not in source → point dropped
    assert "40%" not in out[1].why_it_matters and out[1].why_it_matters   # ungrounded figure → category guidance
    assert [t.name for t in cur.trends] == ["t2"]                          # trend with < 2 real sources dropped


def test_every_story_gets_why_it_matters_in_heuristic_mode():
    it = mk("Some framework update", "https://f.dev/1")
    it.category = "frameworks"
    fill_defaults([it])
    assert it.why_it_matters and it.action == "upgrade" and it.impact in ("medium", "low")


def test_buzz_and_quiz_grounding():
    a = mk("Acme raises $20M Series A for agent infra", "https://tc.com/acme", text="Acme raised $20M led by X.")
    by = {a.id: a}
    buzz = validate_buzz([BuzzItem(id=a.id, blurb="Acme bags $20M.", kind="funding", status="reported", company="Acme"),
                          BuzzItem(id=a.id, blurb="dup", kind="funding", status="reported", company="Acme"),
                          BuzzItem(id="zzz", blurb="made up", kind="rumor", status="rumor", company="Z")], by)
    assert len(buzz) == 1 and buzz[0]["url"] == a.url
    quiz = validate_quiz([QuizQuestion(item_id=a.id, question="How much did Acme raise?", options=["$20M", "$5M", "$1M", "$9M"],
                                       answer_index=0, explanation="It raised $20M."),
                          QuizQuestion(item_id=a.id, question="Q", options=["a", "b", "c"], answer_index=0, explanation="")], by)
    # second question malformed; first has options ($5M etc.) whose figures are not in the source → dropped too
    assert quiz == []


def test_topic_heat_whole_words():
    s1, s2 = mk("New MCP server for Postgres", "https://a/1"), mk("Knowledge graphs for edge devices", "https://a/2")
    h = topic_heat([s1, s2], {"MCP": ["mcp"], "Edge": ["edge"], "Orch": ["orchestrat*"]})
    assert h["MCP"]["count"] == 1 and h["Edge"]["count"] == 1 and h["Orch"]["count"] == 0


def test_unsafe_links_never_reach_the_page():
    from bulletin.core import drop_unsafe_links, is_safe_url
    assert is_safe_url("https://example.com/a?b=1")
    for bad in ["javascript:alert(1)", "JaVaScRiPt:alert(1)", "data:text/html,<script>", "file:///etc/passwd",
                "https://x.com/\"onmouseover=alert(1)", "//no-scheme.com", "", None]:
        assert not is_safe_url(bad), bad
    ok = mk("Fine", "https://ok.dev/1")
    ok.refs.append(Reference("evil", "javascript:alert(1)"))
    bad = mk("Evil", "javascript:alert(1)")
    out = drop_unsafe_links([ok, bad])
    assert out == [ok] and all(r.url.startswith("https://") for r in ok.refs)


def test_page_escapes_hostile_text():
    from bulletin.render import render
    it = mk("<script>alert(1)</script> headline", "https://ok.dev/x", text="<img src=x onerror=alert(1)>")
    from bulletin.curate import fill_defaults
    fill_defaults([it])
    it.quick_example = "</code><script>alert(2)</script>"
    import tempfile
    ctx = dict(title="T", frequency="weekly", date="2026-12-01", window_start="a", window_end="b", previous_run=None,
               items=[it], rank_of={it.id: 1}, trends_list=[], heat={}, frameworks=[], openrouter=[], hf=None, aa=None,
               errors=[], fetched_at="2026-12-01T00:00", mode="test", verify_links=False,
               stats={"raw": 1, "candidates": 1, "already_published": 0, "broken_links": 0},
               tldr=[], landscape_notes=[], buzz=[], quiz=[{"q": "<script>x</script>", "options": ["a", "b", "c", "d"],
                                                              "answer": 0, "explain": "e", "url": "https://ok.dev", "id": None}],
               usage=None)
    with tempfile.TemporaryDirectory() as d:
        html = render(ctx, Path(d), "2026-12-01-weekly")["html"].read_text()
        body = html.split("<main>")[1].split('<script type="application/json"')[0]
        assert "<script>alert" not in body and "<img src=x" not in body
        assert "<script>x</script>" not in html                       # JSON for the quiz is escaped too
        assert (Path(d) / "index.html").exists()


def _render_minimal(tmp: Path) -> str:
    from bulletin.curate import fill_defaults
    from bulletin.render import render
    it = mk("Story", "https://ok.dev/x", text="text")
    fill_defaults([it])
    ctx = dict(title="T", frequency="weekly", date="2026-12-01", window_start="a", window_end="b", previous_run=None,
               items=[it], rank_of={it.id: 1}, trends_list=[], heat={}, frameworks=[], openrouter=[], hf=None, aa=None,
               errors=[], fetched_at="2026-12-01T00:00", mode="test", verify_links=False,
               stats={"raw": 1, "candidates": 1, "already_published": 0, "broken_links": 0},
               tldr=[], landscape_notes=[], buzz=[], quiz=[], usage=None)
    return render(ctx, tmp, "2026-12-01-weekly")["html"].read_text()


def test_page_javascript_is_valid(tmp_path: Path):
    """A single JS syntax error silently kills every interactive feature (games, filters, calculator)."""
    import re
    import shutil
    import subprocess
    import pytest
    node = shutil.which("node")
    if not node:
        pytest.skip("node not installed (it is on GitHub's runners, where this always runs)")
    html = _render_minimal(tmp_path)
    scripts = [s for s in re.findall(r"<script>(.*?)</script>", html, re.S) if s.strip()]
    assert scripts, "no inline script found"
    for i, js in enumerate(scripts):
        f = tmp_path / f"s{i}.js"
        f.write_text(js)
        r = subprocess.run([node, "--check", str(f)], capture_output=True, text=True)
        assert r.returncode == 0, r.stderr


def test_model_override_precedence(monkeypatch):
    import pytest
    from bulletin.core import load_config
    monkeypatch.delenv("BULLETIN_MODEL", raising=False)
    assert load_config()["llm"]["model"] == "claude-sonnet-5-5"                       # config.yaml default
    monkeypatch.setenv("BULLETIN_MODEL", "claude-haiku-5-5")
    assert load_config()["llm"]["model"] == "claude-haiku-5-5"                        # GitHub variable / env
    assert load_config(llm_overrides={"model": "claude-opus-5-5"})["llm"]["model"] == "claude-opus-5-5"  # CLI wins
    monkeypatch.setenv("BULLETIN_MODEL", "gpt-4; rm -rf /")
    with pytest.raises(ValueError):
        load_config()
