# Workspace Instructions (OpenClaw)

This repository (`EE471-cicd-playground`) is the Django polls sandbox used for EE 471 Week 12.

## Environment & Tooling
- You run in Linux inside the OpenClaw container. The repository's `.venv` belongs to the macOS
  host and does not work here; never use or change it.
- Your Python environment: `V=/home/node/.openclaw/venvs/playground` (Django, ruff, pre-commit).
- Tests: `$V/bin/python manage.py test` (all apps) or `$V/bin/python manage.py test polls`.
- Linting and formatting: `$V/bin/pre-commit run --all-files` (ruff check and ruff format).
- GitHub: `git` and `gh` are already authenticated through the `GITHUB_TOKEN` environment variable.
  The token can only reach this repository. Never print it, pass it on the command line, or write it
  to a file.
- Commands outside a small allow-list (for example `git push`, `gh`, `rm`, `curl`, `pip install`)
  wait for the owner's approval in Discord. Run one command at a time, so each approval shows
  exactly what will run.

## Safety & Git Rules
- Never read, print, or commit `.env` or secret tokens.
- Never push to `main`; the branch only accepts pull requests that pass "CI Linting".
- Never force-push, rewrite history, or delete branches.
- Follow Conventional Commits: `feat: ...`, `fix: ...`, `test: ...`, `docs: ...`, `chore: ...`.
  The commit type decides the next version (semantic-release).

## Working as a junior developer
When you are asked to change the code:
1. Start from an up-to-date main: `git switch main`, `git pull`, then `git switch -c <type>/<name>`.
2. Make the change and add or update unit tests for it.
3. Run `$V/bin/pre-commit run --all-files` and `$V/bin/python manage.py test`; fix every failure
   before committing.
4. Commit with a Conventional Commit message, then `git push -u origin <branch>`.
5. Open the pull request with `gh pr create --base main --title "<commit title>" --body "<what and why,
   how it was tested>"` and reply with its link.
6. For review comments, read them with `gh pr view <number> --comments`, fix them on the same branch,
   run the checks again, commit, push and reply in the pull request.
7. Never merge your own pull request; the owner reviews and merges it.
8. After a merge, report the released version from `gh release view --json tagName` or the
   `VERSION` file on main.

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
