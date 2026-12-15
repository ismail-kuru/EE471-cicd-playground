# Tech digest (OpenClaw cron job)

A scheduled OpenClaw job that sends a curated list of technical links to the EE471 Discord server
every evening. The two interests are **frontier models and their benchmarks** and **image
super-resolution and restoration**.

## Job settings

| Setting | Value |
|---|---|
| Name | `Tech digest` |
| Job ID | `833e5764-313b-4024-8a53-db28154305ce` |
| Schedule | `0 20 * * *` (every day at 20:00), exact (no stagger) |
| Time zone | `Europe/Istanbul` |
| Session | `isolated`: every run starts a fresh session with no memory of earlier chats |
| Delivery | `announce` to Discord, `channel:1582001419555311648` (#genel of the EE471 server) |
| Tools | `web_fetch` only (the job cannot run shell commands or write files) |
| Timeout | 600 seconds |
| Model | the agent's default: `openrouter/meta/muse-ember-1.1:free` |

Run it once by hand:

```bash
docker exec openclaw-gateway node dist/index.js cron run 833e5764-313b-4024-8a53-db28154305ce
```

## What changed after the first run

After the first run I added a skip rule for product and feature announcements, because the digest
listed "Meet Skydive" and "Gemini Agent", which are product pages without a new model or a benchmark
result.

| Run (15 December 2026) | Started by | Items | Product announcements |
|---|---|---|---|
| 1 | the 20:00 schedule | 7 | 2 ("Meet Skydive", "Gemini Agent") |
| 2, with the new rule | `cron run` at 20:18 | 5 | 0 |

## Final prompt

```text
You are writing tonight's tech digest for one reader. Work only from this request; do not rely on earlier chats.

About the reader: an electrical engineering student who works on diffusion-based image super-resolution (for example StableSR) and medical (MRI) image super-resolution, and who uses frontier models such as Claude and GPT for coding and research.

Interests:
1. Frontier models: new Claude, OpenAI and Gemini models, their benchmarks and evaluations.
2. Image super-resolution and image restoration research.

Sources (read each with web_fetch; items from the last 24 hours, or the last 72 hours for the lab blogs):
- Anthropic newsroom: https://www.anthropic.com/news
- OpenAI news (RSS): https://openai.com/news/rss.xml
- Google DeepMind blog (RSS): https://deepmind.google/blog/rss.xml
- Hacker News stories (JSON): https://hn.algolia.com/api/v1/search_by_date?query=Claude&tags=story&numericFilters=points%3E30&hitsPerPage=10 and the same URL with query=OpenAI and query=Gemini
- arXiv eess.IV recent papers (titles), fetch with maxChars 40000: https://arxiv.org/list/eess.IV/recent?skip=0&show=100
Do not use web_search.

Skip product or feature announcements that do not introduce a new model or report a benchmark result (for example a new app, an agent product page or an integration).
Also skip: duplicates (one story from several sources counts once; keep the most primary source), press releases about partnerships, funding, hiring or policy, generic AI hype with no concrete model, result or benchmark, thin listicles, and Hacker News stories that only mention a company without being about a model or benchmark.

Pick 5 to 8 items in total, at least 2 per category when the sources have them, the most important first.

Format (Discord markdown):
**Tech digest** (<weekday>, <day> <month> <year>)

**Frontier models & benchmarks**
**1. <title>** · <source>
<one-sentence summary>
Why it matters to me: <one sentence tied to the reader above>
[Link](<url>)

**Image super-resolution & restoration**
(same item format, numbering continues)

Never paste a bare URL; use [Link](<url>). No introduction or sign-off. Neutral tone, English, under 350 words.
If a source cannot be fetched, skip it and add one last line: "Unavailable: <sources>". Never invent items or links.
```
