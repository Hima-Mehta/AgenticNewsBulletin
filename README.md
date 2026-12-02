# Agentic Dev Bulletin

A daily or weekly news bulletin for developers getting hands-on with agentic frameworks and language models. Each edition contains:

1. **TL;DR and stat tiles**, each takeaway linked to its stories.
2. **Trends every AI engineer should know.** Claude identifies 3–6 trends, each citing at least two fetched stories, labelled emerging, growing or mainstream, and tracked as *new* or *continuing since <date>* across editions. A **topic heat map** next to them counts how often each topic appeared this period compared with the last edition.
3. **Language models and agentic platforms:**
   - the newest API models, with prices and context windows (sortable and filterable)
   - an interactive **monthly cost calculator**
   - benchmark scores from Artificial Analysis (optional key)
   - trending open-weight **SLMs**, **LLMs** and **VLMs**
   - agentic frameworks, MCP and inference stacks, with stars, change since the last edition and releases
4. **Top K stories (K ≤ 50).** Each story has:
   - a summary
   - **why it matters to you** as a developer
   - an impact level (high, medium or low) and a suggested next step (try it, upgrade, check breaking changes, review security, evaluate, watch or read)
   - who it affects
   - a quick code example where the source shows one
   - every source reporting it

   You can filter stories by text, category, impact, next step and whether they have code, mark them as read (remembered per browser), and use keyboard shortcuts (`j`/`k`, `x`, `/`).
5. **Startup buzz:** funding, acquisitions, launches and people moves, each labelled **confirmed**, **reported** or **rumor**, with its source.
6. **Two games:**
   - a **weekly quiz** written from this edition's stories. Every question links to its story, and questions with unsupported figures are discarded.
   - **Which is bigger?**: guess which model costs more, which has the bigger context window, which project has more stars, and so on, using real data.

Output is a self-contained HTML page (`output/<date>-<freq>.html`, plus `output/latest.html`) with light and dark modes, a Markdown copy for Slack, email or GitHub, and a JSON copy for anything you build on top.

## Quick start

```bash
cd agentic-news-bulletin
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env        # add your keys (all optional)
./run.sh --force            # build now
open output/latest.html
```

| Env var | Effect |
|---|---|
| `ANTHROPIC_API_KEY` | Claude picks the top K, writes the summaries, TL;DR and "what changed" notes. Without it the bulletin falls back to heuristic ranking and uses each source's own text. |
| `BULLETIN_MODEL` / `BULLETIN_EFFORT` | Which Claude model and effort level curate the bulletin (default `claude-sonnet-5-5`, `medium`). Set as GitHub Actions variables, in `.env`, or per run with `--model` / `--effort`. Precedence: CLI, then env/variable, then `config.yaml`. |
| `ANTHROPIC_WORKSPACE_ID` | Only needed if your API key isn't scoped to a workspace (the API returns a 400 asking for `anthropic-workspace-id`). Find the ID under Console → Settings → Workspaces. |
| `GITHUB_TOKEN` | Raises the GitHub limit from 60 to 5,000 requests an hour. Each run uses about 36 requests, so you need this if you run it more than once an hour. |
| `ARTIFICIAL_ANALYSIS_API_KEY` | Adds the performance chart and table: intelligence index, coding index, tokens/s and time to first token. The key is free at artificialanalysis.ai. |

## Configuration (`config.yaml`)

```yaml
bulletin:
  frequency: weekly   # daily | weekly
  top_k: 25           # 1..50
```

You can override these per run with `./run.sh --frequency daily --top-k 15`. Other things you can change in the config:
- feeds and their weights
- Hacker News queries and minimum points
- the framework list
- the model providers shown
- the size threshold that counts as an SLM
- the Claude model and effort level
- link verification on or off

### CLI

```
python -m bulletin run [--frequency daily|weekly] [--top-k N] [--no-llm] [--force] [--dry-run] [-v]
```

- `--force` runs even if the period hasn't passed since the last bulletin.
- `--dry-run` builds the bulletin without updating state, so the next run sees the same window again.

## How it stays current and in sync with earlier editions

`state/state.json` is the bulletin's memory between runs:

- **Window.** Each run covers everything since the previous run of the same frequency, plus a 6-hour overlap. The first run covers the last 1 or 7 days.
- **No repeats.** The URL of every story published in the last 90 days is remembered, and those stories are skipped.
- **Follow-ups.** A new story that closely matches an earlier headline is kept and marked *follow-up, first covered <date>*.
- **Deltas.** Star counts and the list of seen models are stored, so the next edition shows Δ stars and a **NEW** badge on models that weren't there before.
- **Due check.** Scheduling the job daily is safe even when `frequency: weekly`. It exits early until the week is up.

## How references are kept correct

- **Claude never writes URLs.** It only picks candidate IDs. Every link in the bulletin is attached from data that was actually fetched.
- **Every source is kept.** Coverage of the same story from several sources is merged into one item, and each source appears as a reference.
- **Links are checked.** With `verify_links: true`, every link is requested before publishing. Broken references are removed, and stories with no working link left are dropped.
- **Summaries are grounded.** Claude is told to use only the text of the source. As a mechanical check, any figure in a headline or summary that doesn't appear in the source text causes that summary to be replaced with the source's own words.
- **Every other section is checked the same way.** TL;DR points, trends, startup buzz and quiz questions may only use figures that appear in the stories they cite. Any that don't are dropped or replaced.
- **Unknown IDs are rejected.** IDs Claude returns that aren't candidates, and duplicates, are dropped. TL;DR points can only cite stories that are in the bulletin.
- **Failures are shown.** Sources that fail are listed in the bulletin's footer instead of being silently missing. If GitHub fails for a project, its last known numbers are shown and marked *cached*.

## Running it on GitHub Actions

1. Push the repo, then add the **secrets** under Settings → Secrets and variables → Actions: `ANTHROPIC_API_KEY` (required), plus `ANTHROPIC_WORKSPACE_ID` and `ARTIFICIAL_ANALYSIS_API_KEY` if you use them.
2. Optionally add these **variables** on the same page:
   - `BULLETIN_FREQUENCY` (`daily` or `weekly`)
   - `BULLETIN_TOP_K` (1–50)
   - `PUBLISH_PAGES=true` to publish to GitHub Pages; also set Settings → Pages → Source to "GitHub Actions"

   Changing a variable takes effect on the next run, with no code change.
3. To test, go to Actions → **Agentic Dev Bulletin** → **Run workflow** and pick a frequency, number of stories and whether to force a run.

**Safety measures in the workflow:**
- **Least privilege:** the workflow gets read-only permissions by default. Only the build job can write to the repo, and only the deploy job can publish Pages.
- **Secrets:** they're exposed to the one step that needs them, and GitHub masks them in logs.
- **Validated inputs:** run inputs are passed through environment variables and checked (daily or weekly; 1–50), so they can't inject shell commands.
- **Pinned actions:** actions are pinned to commit SHAs and kept current by Dependabot.
- **Limits:** there's a timeout on each job, and only one run at a time.
- **Untrusted content:** feed text is treated as untrusted. Claude is told never to follow instructions found in it, and its output is limited to a fixed schema that is validated afterwards.
- **Safe links and text:** only plain `http(s)` links can reach the page, and all text is HTML-escaped.

**Steps for you:**
- Set a monthly spend limit in the Anthropic Console, and use a dedicated API key for CI.
- Make sure `.env` is never committed. It's already in `.gitignore`.

## Scheduling

- **GitHub Actions** (`.github/workflows/bulletin.yml`) runs daily at 07:00 UTC and commits `output/` and `state/` back to the repo. Add `ANTHROPIC_API_KEY` (and optionally `ARTIFICIAL_ANALYSIS_API_KEY`) as repository secrets. You can also trigger it manually with your own frequency, top_k or force.
- **Local cron or launchd:** `0 7 * * * /path/to/agentic-news-bulletin/run.sh >> /tmp/bulletin.log 2>&1`

## Layout

```
bulletin/sources.py   fetchers: RSS/Atom, Hacker News, GitHub, OpenRouter, Hugging Face, Artificial Analysis
bulletin/rank.py      dedupe across sources, sync with history, relevance scoring, link checks
bulletin/curate.py    Claude curation (structured output) + id/number grounding checks
bulletin/render.py    HTML/Markdown rendering; templates/ holds the page
bulletin/core.py      config, types, state
```

Tests: `.venv/bin/python -m pytest -q tests`
