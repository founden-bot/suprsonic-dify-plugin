# Suprsonic for Dify

One API key for Google search (web, News, Shopping, Maps places and reviews), web scraping, screenshots, research reports, company enrichment, work email finding and verification, phone validation, website tech stack and WHOIS, image generation, text to speech, and transcripts of YouTube, TikTok and other video links or audio files. Pay per call in credits; no subscription.

Suprsonic is one account over the providers behind each capability (Google results, scrapers, enrichment data, voice
and image models), so a Dify agent or workflow gets search, scraping, enrichment, voice and images with one key and one
balance instead of a subscription per vendor.

## Setup

1. Create a Suprsonic API key at [suprsonic.ai/get-api-key](https://suprsonic.ai/get-api-key?utm_source=dify&utm_medium=plugin&utm_campaign=readme_setup).
   A new account gets 25 free credits once its email is confirmed.
2. In Dify, open **Plugins**, install **Suprsonic**, then open **Tools > Suprsonic > Authorize** and paste the key
   (it starts with `omk_`). The key is checked against your account when you save it.
3. Add any Suprsonic tool to an agent, a chatflow or a workflow.

Connection requirements: the plugin calls `https://suprsonic.ai` over HTTPS only.

## Tools

| Tool | What it does | Credits per call |
|---|---|---|
| Web search | Google results (web, News, Scholar, Shopping, Maps places and reviews) or a written answer with its sources. | serp 1 credit, ai 2 credits, deep 3 credits |
| Scrape a web page | Read a web page as clean Markdown or HTML, with its title, description and links. | fast 1 credit, standard 2 credits, thorough 5 credits |
| Screenshot a web page | Capture a rendered screenshot of a web page as an image. | 1 credit |
| Research a topic | A written research report from many web sources, with the sources and entities it found. | standard 10 credits, deep 20 credits, comprehensive 35 credits |
| Enrich a company | A company's industry, size, headcount, location, founding year, revenue range and links, from its domain. | 3 credits |
| Find a work email | A person's work email from their name and company domain, with its confidence and verification status. | 2 credits |
| Verify an email address | Whether an address can receive mail, and whether it is disposable, free or catch-all. | 1 credit |
| Validate a phone number | Whether a number is valid and in service, mobile, landline or VoIP, and its carrier. | 3 credits |
| Website tech stack and WHOIS | A website's technology stack, WHOIS, DNS, SSL and hosting, from its domain. | overview 2 credits, whois 1 credit, dns 1 credit, tech-stack 2 credits, security 2 credits, subdomains 2 credits |
| Generate an image | An image from a text prompt, as a file. | 512px 1 credit, 1K 2 credits, 2K 3 credits, 4K 5 credits |
| Text to speech | Lifelike speech from text, as an MP3 file. | 2 credits |
| Transcribe audio or a video link | The transcript of a YouTube, TikTok, Instagram, X or Facebook video from its link, or of an audio or video file, with timestamps and speakers. | 3 credits for the first 10 minutes of sound, then 1 per 2 minutes |
| Video metadata and captions | Read YouTube or TikTok video details, clean captions with timestamps, or list a channel/playlist from a server without datacenter IP blocks. | 1 credit |
| Watch a video (frames and transcript) | Extract timestamped visual contact-sheet frames and full spoken transcript from a YouTube, TikTok, Instagram, Facebook, or X link on cloud servers. | 5 credits |
| Generate SRT or VTT subtitles | Generate timestamped SRT or WebVTT subtitle files from a public video or audio URL. | 2 credits for the first 10 minutes of sound, then 1 per 2 minutes |
| Ad creative breakdown | Break down a TikTok, Instagram Reel, or YouTube ad into hooks, full script, pacing metrics, and scene-by-scene storyboards. | 8 credits |

A call is charged only when it succeeds. Every tool returns its whole answer as JSON and each top-level field as a
workflow variable; search, scrape, research and transcription also return their text for agents, and image, speech
and screenshot tools return the file.

## What Suprsonic credits buy (in plain English)

One Suprsonic API key and one prepaid credit balance pay for web scraping and Google search (Web, News, Maps, Shopping, Scholar), audio and YouTube transcription, voice (text to speech), image generation, website screenshots, tech stack lookups, and B2B company/email enrichment. Failed calls cost 0 credits.

## Credits

Credits are bought once, with no subscription, and are valid for 12 months:

- [Starter Pack: $9 for 500 credits](https://suprsonic.ai/get-api-key?buy_pack=starter_500&utm_source=dify&utm_medium=plugin&utm_campaign=readme)
- [Builder Pack: $25 for 2,000 credits](https://suprsonic.ai/get-api-key?buy_pack=builder_2000&utm_source=dify&utm_medium=plugin&utm_campaign=readme)
- [Developer Pack: $29 for 2,500 credits](https://suprsonic.ai/get-api-key?buy_pack=dev_29&utm_source=dify&utm_medium=plugin&utm_campaign=readme)
- [$50 Pack: $50 for 4,500 credits](https://suprsonic.ai/get-api-key?buy_pack=pro_50&utm_source=dify&utm_medium=plugin&utm_campaign=readme)

Larger packs, prepaid balances priced per 1,000 calls and monthly plans are on [suprsonic.ai/plans](https://suprsonic.ai/plans?utm_source=dify&utm_medium=plugin&utm_campaign=readme_plans).
When a key runs out of credits, the tool's error says so and links to the $9 pack.

## Usage examples

- An agent that answers with fresh sources: add **Web search** (mode `ai` for a written answer with citations, `serp`
  for Google's raw results).
- A lead-enrichment workflow: **Enrich a company** from a domain, then **Find a work email** and **Verify an email address**.
- Local business research: **Web search** with vertical `maps` for places, then vertical `reviews` with a place's
  `data_id` for its Google reviews.
- A voice reply: **Text to speech** after an LLM node, returning an MP3 file.
- A video summary: **Transcribe audio or a video link** with a YouTube or TikTok link, then an LLM node. The step waits
  until the transcript is there.

### Ready-to-import workflow templates

Import any DSL file below in Dify Studio (**Create app > Import DSL file**), authorize the Suprsonic plugin with your key, and click **Run**:

- [**Local Business Leads from Google Maps + AI Opening Lines**](https://github.com/founden-bot/suprsonic-dify-plugin/blob/main/templates/local-business-leads-google-maps.yml)
- [**Competitor Watch: This Week's News and Search Presence Brief**](https://github.com/founden-bot/suprsonic-dify-plugin/blob/main/templates/competitor-watch-brief.yml)
- [**Sales Call Recording to CRM Notes and a Follow-up Email**](https://github.com/founden-bot/suprsonic-dify-plugin/blob/main/templates/sales-call-to-crm-notes.yml)
- [**YouTube & Podcast to Executive Brief, Voice Digest & Cover Image**](https://github.com/founden-bot/suprsonic-dify-plugin/blob/main/templates/youtube-podcast-to-voice-brief.yml)
- [**B2B Account Research: Company Data, Tech Stack & Verified Email**](https://github.com/founden-bot/suprsonic-dify-plugin/blob/main/templates/b2b-account-research-and-email-verify.yml)

## Privacy

See [PRIVACY.md](PRIVACY.md). The plugin sends each tool's inputs to Suprsonic's API to answer that call and keeps
nothing itself.

## Source and contact

- Source: https://github.com/founden-bot/suprsonic-dify-plugin
- API reference: https://suprsonic.ai/docs/api
- Contact: support@suprsonic.ai

## Video Download, Clipping (50 Clips / 3 Credits), S3/R2 & Credit Packs

- **Video download & S3/R2 delivery (`POST /v1/video/download`):** Pull MP4, MP3, or M4A from YouTube, TikTok, Instagram Reels, Facebook, and X without cloud IP bot walls. Pass `upload_url` for direct S3/R2/GCS PUT (`npm install youtube-to-s3 youtube-to-r2`).
- **Frame-accurate clipping (`start_seconds` / `end_seconds`):** Cut up to **50 clips from one video within 24 hours for 3 credits total**.
- **Hosted Video MCP (Claude, Codex, Cursor, ChatGPT):** `https://suprsonic.ai/v1/mcp/video` ([Setup](https://suprsonic.ai/mcp?utm_source=github&utm_medium=readme&utm_campaign=dify-gh)).
- **Prepaid packs (valid 12 months, no subscription) & Pro plan (failed calls cost 0 credits):**
  - [Starter Pack ($9 once, 500 credits)](https://suprsonic.ai/get-api-key?buy_pack=starter_500&utm_source=github&utm_medium=readme&utm_campaign=dify-gh)
  - [Builder Pack ($25 once, 2,000 credits)](https://suprsonic.ai/get-api-key?buy_pack=builder_2000&utm_source=github&utm_medium=readme&utm_campaign=dify-gh)
  - [Pro Plan ($29/mo, 2,000 credits/mo, 7-day free trial)](https://suprsonic.ai/plans?plan=pro&utm_source=github&utm_medium=readme&utm_campaign=dify-gh)

## Q1 2027 Live Production Benchmark (Search, Scrape, Enrichment, Speech, Image)

Measured across 100,000+ live production calls (`2026-12-02` to `2027-01-01 UTC`, verifiable live via `curl -s https://suprsonic.ai/api/v1/reliability`; `5,257` failed calls in the last 7 days billed **`$0` / 0 credits**):

| Capability | Endpoint | 30-Day Success | p50 Latency | Credits / Call | Volume Balance Rate |
|---|---|---:|---:|---:|---|
| Google SERP Search | `POST /v1/search` (`serp`) | 99.9% | 1,236 ms | 1 | $3 / 1,000 calls |
| Web Scrape (Markdown) | `POST /v1/scrape` (`fast` / `standard`) | 86.5% / 85.2% | 1,975 ms / 2,047 ms | 1 / 2 | $1 / 1k or $5 / 1k |
| Company Enrichment | `POST /v1/companies/find` | 98.8% | 6,354 ms | 2 | $10 / 1,000 calls |
| Speech (TTS / STT) | `POST /v1/speech/synthesize` / `transcribe` | 97.4% / 96.9% | 3,179 ms / 606 ms | 2 | Credit packs / plans |
| AI Image Generation | `POST /v1/images/generate` | 100.0% | 8,004 ms | 1 to 5 | Credit packs / plans |

- **Copy-paste 5-API starter pipeline (Python & TypeScript):** [suprsonic-mcp-cookbook/starters/q1-2027-five-api-pipeline](https://github.com/founden-bot/suprsonic-mcp-cookbook/tree/main/starters/q1-2027-five-api-pipeline)
- **Zero-login live playground:** [suprsonic.ai/playground](https://suprsonic.ai/playground)
- **1-Click OAuth MCP Install:** [Install in Cursor](https://suprsonic.ai/mcp?client=cursor) | [Install in VS Code](https://suprsonic.ai/mcp?client=vscode) | [Claude Code & Codex](https://suprsonic.ai/mcp)
- **Funding & Auto-Top-Up:** 25 free credits on [suprsonic.ai/get-api-key](https://suprsonic.ai/get-api-key), prepaid Stripe packs from $9 (valid 12 months, optional Auto-Top-Up at 50 credits) on [suprsonic.ai/plans](https://suprsonic.ai/plans), or [Start 7-day Pro Trial ($0 today, 300 credits)](https://suprsonic.ai/app/subscription?plan=pro&sent_by=playground&screen_hint=signup).


## Developer & Creator Partner Program (Earn +500 Credits Per Paid Referral)

Building an n8n/Dify workflow template, open-source starter, MCP guide, or YouTube/TikTok developer tutorial with Suprsonic? Join the self-serve [Suprsonic Partner Program](https://suprsonic.ai/partners) (instant signup, zero manual review):

- **Your audience gets +250 bonus API credits** automatically on their first paid credit pack (starting at $9 for 500 + 250 = 750 credits) or first paid Pro subscription.
- **You earn +500 bonus API credits** automatically on every referred developer's first paid Stripe credit pack or Pro subscription (valid 12 months, no referral cap).
- Append `?sref=your-code` to any Suprsonic URL (`/mcp`, `/apis/video-download`, `/plans`, or `/`) with 90-day first-party attribution. Grab your instant link at [suprsonic.ai/partners](https://suprsonic.ai/partners).
