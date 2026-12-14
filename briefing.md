# Morning briefing (OpenClaw cron job)

A scheduled OpenClaw job that sends a short news briefing on **AI agents and open-source LLMs**
to the EE471 Discord server every weekday morning.

## Job settings

| Setting | Value |
|---|---|
| Name | `Morning briefing` |
| Job ID | `4563baca-b6d8-4945-b34a-5b9eea45d38f` |
| Schedule | `0 8 * * 1-5` (Monday to Friday at 08:00), exact (no stagger) |
| Time zone | `Europe/Istanbul` |
| Session | `isolated`: every run starts a fresh session with no memory of earlier chats |
| Delivery | `announce` to Discord, `channel:1582001419555311648` (#genel of the EE471 server) |
| Tools | `web_fetch` only (the job cannot run shell commands or write files) |
| Timeout | 300 seconds |
| Model | the agent's default: `openrouter/nvidia/nemotron-3-ultra-550b-a55b:free`, fallback `openrouter/meta/muse-ember-1.1:free` |

Run it once by hand:

```bash
docker exec openclaw-gateway node dist/index.js cron run 4563baca-b6d8-4945-b34a-5b9eea45d38f
```

## Prompt

The prompt is self-contained, because a cron job runs in a fresh session:

```text
You are writing the morning briefing for one reader. Work only from this request; do not rely on earlier chats.

Topic: news about AI agents and open-source LLMs.
Source: fetch this Google News RSS feed with web_fetch:
https://news.google.com/rss/search?q=%22AI+agents%22+OR+%22open-source+LLM%22+when:1d&hl=en-US&gl=US&ceid=US:en
If it gives fewer than 3 relevant stories, fetch it again with when:3d instead of when:1d. Do not use web_search.

Pick exactly 3 stories from the last 24 hours, the most important first. Skip duplicates (the same story from several outlets), press releases, product ads, opinion pieces with no news, and how-to guides or tutorials.

Format (Discord markdown):
**Morning briefing: AI agents & open-source LLMs** (<weekday>, <day> <month> <year>)

**1. <title>**
One or two sentences: what happened and why it matters.
[Read on <outlet>](<link>)

(the same for stories 2 and 3)

Never paste a bare URL; always use the [Read on <outlet>](<link>) form. No introduction or sign-off.
Tone: neutral and concise, in English, under 200 words in total.
If the feed cannot be fetched, reply with one line saying so. Never invent stories.
```

## How the prompt was tuned

1. First manual test in Discord: the agent found 3 relevant stories, but pasted the very long
   Google News links in full, used a generic heading, and picked a how-to guide as one "story".
2. Changes: links are written as `[Read on <outlet>](<link>)`, the heading has a fixed form with
   the date, and how-to guides and tutorials are skipped.

## Why Google News RSS instead of web search

The key-free DuckDuckGo search provider returned a bot-detection page from this network, so the
briefing reads the Google News RSS search feed with `web_fetch`, which needs no API key. The same
instructions are also in `AGENTS.md` under "Morning Briefing".
