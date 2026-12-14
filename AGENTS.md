# Workspace Instructions (OpenClaw)

This repository (`EE471-cicd-playground`) is the Django polls sandbox used for EE 471 Week 12.

## Environment & Tooling
- Python 3.12 virtual environment (on host): `.venv/bin/python`
- Django test command: `python manage.py test polls` (or `.venv/bin/python manage.py test polls`)
- Linting & formatting: `ruff check .`, `ruff format --check .`, and `pre-commit run --all-files`

## Safety & Git Rules
- Never read, print, or commit `.env` or secret tokens.
- Never push directly to `main`; always work on feature branches (e.g. `feat/...`) and open a pull request.
- Follow conventional commits (`feat: ...`, `fix: ...`, `chore: ...`).

## Morning Briefing
When asked for the morning briefing (by a person or by the "Morning briefing" cron job):
- **Topic:** news about AI agents and open-source LLMs.
- **Source:** fetch the Google News RSS feed with `web_fetch` (no API key needed):
  `https://news.google.com/rss/search?q=%22AI+agents%22+OR+%22open-source+LLM%22+when:1d&hl=en-US&gl=US&ceid=US:en`
  If it returns fewer than 3 relevant stories, widen the window to `when:3d`. Do not use `web_search`
  for the briefing (the key-free search provider is often blocked by bot checks).
- **Pick 3 stories** from the last 24 hours, the most important first. Skip duplicates (the same story
  from several outlets), press releases, product ads, opinion pieces with no news, and how-to guides
  or tutorials (news only).
- **Format (Discord markdown):**
  - First line, exactly: `**Morning briefing: AI agents & open-source LLMs** (<weekday>, <day> <month> <year>)`
  - For each story: `**1. <title>**`, then one or two sentences on what happened and why it matters,
    then on its own line `[Read on <outlet>](<link>)`. Never paste a bare URL: the Google News links
    are very long.
  - No introduction or sign-off.
- **Tone:** neutral and concise, in English, under 200 words in total.
- If the feed cannot be fetched, reply with one line saying so; do not invent stories.
