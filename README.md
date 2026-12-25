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

A call is charged only when it succeeds. Every tool returns its whole answer as JSON and each top-level field as a
workflow variable; search, scrape, research and transcription also return their text for agents, and image, speech
and screenshot tools return the file.

## What Suprsonic credits buy (in plain English)

One Suprsonic API key and one non-expiring credit balance pay for web scraping and Google search (Web, News, Maps, Shopping, Scholar), audio and YouTube transcription, voice (text to speech), image generation, website screenshots, tech stack lookups, and B2B company/email enrichment. Failed calls cost 0 credits.

## Credits

Credits are bought once, with no subscription, and never expire:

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

## 2026-2027 Open-Web API Benchmarks (Datasets & PDF Reports)

Live-measured 2026-2027 latency, pricing, and stack-consolidation benchmark packages (JSON datasets, CSV tables, reproducible Python scripts, and house-styled PDF reports):

- [**2026-2027 Audio & YouTube Transcription API Benchmark (Speaker Labels & Timestamps)**](https://github.com/founden-bot/suprsonic-dify-plugin/tree/main/benchmarks/youtube-audio-transcription-api-benchmark-2026) ([PDF Report](https://github.com/founden-bot/suprsonic-dify-plugin/blob/main/benchmarks/youtube-audio-transcription-api-benchmark-2026/youtube-audio-transcription-api-benchmark-2026.pdf) | [JSON Dataset](https://github.com/founden-bot/suprsonic-dify-plugin/blob/main/benchmarks/youtube-audio-transcription-api-benchmark-2026/benchmark-data.json))
- [**2026-2027 Text-to-Speech & Voice AI API Benchmark (Unified Multimodal Key)**](https://github.com/founden-bot/suprsonic-dify-plugin/tree/main/benchmarks/text-to-speech-voice-api-benchmark-2026) ([PDF Report](https://github.com/founden-bot/suprsonic-dify-plugin/blob/main/benchmarks/text-to-speech-voice-api-benchmark-2026/text-to-speech-voice-api-benchmark-2026.pdf) | [JSON Dataset](https://github.com/founden-bot/suprsonic-dify-plugin/blob/main/benchmarks/text-to-speech-voice-api-benchmark-2026/benchmark-data.json))
- [**2026-2027 Website Tech Stack, WHOIS & DNS Intel API Benchmark (Suprsonic vs BuiltWith)**](https://github.com/founden-bot/suprsonic-dify-plugin/tree/main/benchmarks/website-tech-stack-whois-dns-api-benchmark-2026) ([PDF Report](https://github.com/founden-bot/suprsonic-dify-plugin/blob/main/benchmarks/website-tech-stack-whois-dns-api-benchmark-2026/website-tech-stack-whois-dns-api-benchmark-2026.pdf) | [JSON Dataset](https://github.com/founden-bot/suprsonic-dify-plugin/blob/main/benchmarks/website-tech-stack-whois-dns-api-benchmark-2026/benchmark-data.json))
- [**2026-2027 Website Screenshot Rendering API Benchmark (PNG & Full-Page Capture)**](https://github.com/founden-bot/suprsonic-dify-plugin/tree/main/benchmarks/website-screenshot-rendering-api-benchmark-2026) ([PDF Report](https://github.com/founden-bot/suprsonic-dify-plugin/blob/main/benchmarks/website-screenshot-rendering-api-benchmark-2026/website-screenshot-rendering-api-benchmark-2026.pdf) | [JSON Dataset](https://github.com/founden-bot/suprsonic-dify-plugin/blob/main/benchmarks/website-screenshot-rendering-api-benchmark-2026/benchmark-data.json))

## Keyless Pay-Per-Call (x402 & Stripe MPP)

Need autonomous agents to call Suprsonic with zero signup and zero API keys? All 26 capabilities also accept per-call payments ($0.01 to $0.09/call) over HTTP 402 via x402 (Base USDC) and Stripe MPP (Tempo USDC.e): [suprsonic.ai/pay-per-call](https://suprsonic.ai/pay-per-call) | [OpenAPI](https://suprsonic.ai/openapi.json) | [.well-known/x402](https://suprsonic.ai/.well-known/x402).

### Official Integrations & Agent Protocols
- **Official n8n Verified Community Node** (approved for n8n Cloud and self-hosted): search **Suprsonic** (`n8n-nodes-suprsonic`) in n8n or download ready-to-import workflow JSON blueprints at [suprsonic.ai/integrations/n8n](https://suprsonic.ai/integrations/n8n).
- **Official Make.com App** (approved and live across all Make zones): search **Suprsonic** in Make's scenario builder ([setup guide](https://suprsonic.ai/integrations/make)).
- **Remote MCP Server**: `https://suprsonic.ai/v1/mcp` (OAuth 2.1 / API key; Official MCP Registry: `ai.suprsonic/mcp`).
- **Keyless x402 / MPP MCP Server**: `POST https://suprsonic.ai/api/pay/mcp` (no signup or API key; `initialize` & `tools/list` free, unpaid `tools/call` returns HTTP 402 Base USDC / Tempo USDC.e).
- **A2A v0.3 Agent Endpoint**: `https://suprsonic.ai/a2a` (`/.well-known/agent-card.json`, verified on A2A Registry & Agentry).
- **26 Keyless HTTP 402 Endpoints**: `$0.01-$0.09/call` via x402 (Base USDC) and Stripe MPP ([catalog](https://suprsonic.ai/pay-per-call) | [x402 v2 Bazaar](https://suprsonic.ai/discovery/resources)).

## Independent 2026 API Benchmarks (Live Production Telemetry)

First-hand latency, completion rate, and cost-per-1,000 comparisons of Suprsonic alongside specialist APIs (updated December 2026):

- [Best Video Download APIs in 2026: YouTube, TikTok, X](https://suprsonic.ai/articles/best-video-download-apis-2026) ([API page](https://suprsonic.ai/apis/video-download))
- [How to Download YouTube, TikTok, Instagram, and Facebook Videos with an API (2026 Guide)](https://suprsonic.ai/articles/how-to-download-youtube-tiktok-facebook-videos-api-2026)
- [How to Scrape JavaScript & Anti-Bot Websites to Markdown with an API (2026)](https://suprsonic.ai/articles/how-to-scrape-javascript-websites-to-markdown-api-2026)
- [How to Verify Emails in Real Time & Bulk with a Pay-As-You-Go API (2026)](https://suprsonic.ai/articles/how-to-verify-emails-with-pay-as-you-go-api-2026)
- [How to Search Google SERPs, News & Maps Places with a Pay-As-You-Go API (2026)](https://suprsonic.ai/articles/how-to-search-google-serps-and-maps-with-api-2026)
- [Best Pay-As-You-Go Email Verification APIs (2026)](https://suprsonic.ai/articles/best-pay-as-you-go-email-verification-apis-2026) (99.0% completion across 24,402 calls, $6/1K prepaid, [API page](https://suprsonic.ai/apis/email-verify))
- [Top 10 Screenshot APIs for AI Agents (2026)](https://suprsonic.ai/articles/top-10-screenshot-apis-for-ai-agents-2026) (96.8% completion, p50 4.9 s stealth failover, [API page](https://suprsonic.ai/apis/screenshot))
- [Best Unified APIs for AI Agents in 2026 (One Key)](https://suprsonic.ai/articles/best-unified-apis-for-ai-agents-in-2026-one-key) (26 APIs + Hosted MCP + keyless x402)
- [Best Web Search APIs for AI Agents (2026)](https://suprsonic.ai/articles/best-web-search-apis-for-ai-agents-2026) ($3/1K Google SERP, 99.7% completion, [API page](https://suprsonic.ai/apis/search))
- [Top 10 Scraping APIs for AI Agents (2026)](https://suprsonic.ai/articles/top-10-scraping-apis-for-ai-agents-2026) ($1/1K Fast, $5/1K Standard JS, [API page](https://suprsonic.ai/apis/scrape))

## Live Browser Tools, 17 Agent Skills & Workflow Templates (Suprsonic)

Test every capability interactively in the browser or drop straight into Claude Code, Cursor, n8n, Make.com, or keyless x402 / Stripe MPP:

- **All 28 Unified APIs & Free API Key (25 credits, no card):** [suprsonic.ai/apis](https://suprsonic.ai/apis) · [suprsonic.ai/get-api-key](https://suprsonic.ai/get-api-key)
- **Live Browser Tools (CSV/JSON export, $0 on failures):** [Deep Research](https://suprsonic.ai/deep-research) · [Structured JSON Extractor](https://suprsonic.ai/json-extractor) · [File Converter (17 formats)](https://suprsonic.ai/file-converter) · [People Enrichment](https://suprsonic.ai/people-enrichment) · [Company Enrichment](https://suprsonic.ai/company-enrichment) · [Google Maps Scraper](https://suprsonic.ai/google-maps-scraper) · [Invoice OCR](https://suprsonic.ai/invoice-parser) · [Background Remover](https://suprsonic.ai/background-remover) · [Text to Speech](https://suprsonic.ai/text-to-speech) · [AI Image Generator](https://suprsonic.ai/ai-image-generator) · [Sound Effects](https://suprsonic.ai/sound-effects-generator) · [Domain Checker](https://suprsonic.ai/domain-checker)
- **17 Ready-to-Use Agent Skills (Claude Code / Cursor / Codex):** [github.com/founden-bot/suprsonic-skills](https://github.com/founden-bot/suprsonic-skills)
- **12 Importable n8n Workflow Templates & Verified Node (`n8n-nodes-suprsonic`):** [github.com/founden-bot/n8n-suprsonic-workflows](https://github.com/founden-bot/n8n-suprsonic-workflows) · [suprsonic.ai/integrations/n8n](https://suprsonic.ai/integrations/n8n)
- **20+ Interactive Hugging Face Spaces:** [huggingface.co/suprsonic](https://huggingface.co/suprsonic)
