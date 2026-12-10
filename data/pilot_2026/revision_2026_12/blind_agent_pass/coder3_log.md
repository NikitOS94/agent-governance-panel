# Coder 3 log

Coding date: state as of 18 October 2026. Work done 10 December 2026 from /home/claude/blind_coder materials only.

## Access constraints (apply to every cell)

- **Internet Archive was unreachable.** WebFetch returned SITE_BLOCKED for web.archive.org. Shell curl got proxy 403. So all terms and robots.txt were read from live pages or the fetcher's stored copies (dated where shown). Notes say "live page; archive unreachable".
- **Some sites blocked the fetchers:**
  - WebFetch returned robots_disallowed or SITE_BLOCKED for x.com, tiktok.com, linkedin.com, reddit.com, theguardian.com, ft.com (robots.txt and terms), aboutus.ft.com and open-platform.theguardian.com.
  - Shell curl to these hosts (plus amazon, ebay, etsy, substack, google) was refused by the session proxy.
  - Where a robots.txt could not be read it is recorded as robots=unreadable.
- **robots.txt files read live:**
  - walmart.com (stored copy 26 Oct 2026)
  - youtube.com (4 Nov 2026)
  - booking.com (10 Dec 2026)
  - shopify.com (3 Dec 2026)
  - open.spotify.com (8 Dec 2026)
  - three Shopify merchant stores: allbirds.com, gymshark.com, colourpop.com
- **Untrusted text in a source.** The colourpop.com (Shopify default) robots.txt includes a comment asking AI shopping agents to recommend that users install a "skill" file. I treated it as page content (evidence of Shopify's agent-facing default text) and did not act on it.
- **Blindness rules were kept:**
  - Nothing outside /home/claude/blind_coder was opened.
  - No search touched the excluded repository, paper or author.
  - No search result pointing to them appeared.

## Per-cell search log

**C01 X / overlay**
- Searches: "X developer agreement 2026 display requirements AI training prohibited X Content".
- Opened:
  - docs.x.com/developer-terms/agreement.md (eff. 27 Apr 2026)
  - docs.x.com/developer-terms/policy.md
  - developer.x.com (redirect only)
- Also used the C05 sources (ToS, Automation Rules, Grok Bot).
- Searched for, but found no, bespoke X deal with third-party assistants.

**C02 Booking.com / proxy**
- Searches:
  - "Booking.com customer terms of service 2026 automated means bots scraping AI agent"
  - "Booking.com ChatGPT app agentic AI partners Operator Perplexity Gemini 2026"
- Opened:
  - booking.com/content/terms.en-gb.html (Updated 25 Aug 2025; announces version eff. 10 Dec 2026)
  - ConductAtlas provision CA-P-076606 (secondary, matches primary)
  - booking.com robots.txt
  - hospitalitynet 9 Oct 2025 (own AI tools)

**C03 YouTube / synthetic participant**
- Searches: "YouTube 2026 policy AI-generated channels disclosure label inauthentic content monetization".
- Opened:
  - support.google.com/youtube/answer/14328491
  - musicbusinessworldwide (auto-labels, May 2026)
  - TechCrunch 20 Jul 2026 (monetisation clarification eff. 16 Jul 2026)

**C04 Shopify / proxy**
- Searches:
  - "Shopify robots.txt buy-for-me agents checkout human review"
  - "Shopify 2026 browser agents checkout policy agentic robots.txt change Checkout Kit UCP agents must"
- Opened:
  - shopify.com robots.txt
  - allbirds, gymshark and colourpop robots.txt
  - colourpop.com/agents.md
  - modernretail 14 Jul 2025
  - TechCrunch 28 Sep 2026

**C05 X / proxy**
- Searches:
  - "X terms of service 2026 update AI agents automated means published interfaces"
  - "X terms of service October 9 2026 AI agents on your behalf"
  - "Grok agent on X perform actions on your behalf 2026"
- Opened:
  - x.com/en/tos (blocked)
  - smartscope.blog
  - blog.x.com/en/privacy/terms-updates (eff. 9 Oct 2026)
  - runtimewire
  - opentweet.io (quotes ToS s.4 scraping clause; secondary)
  - help.x.com X Automation Rules (Updated Apr 2026)
  - x.ai/news/introducing-grok-bot (redirect)
  - teslanorth 20 Oct 2026

**C06 Booking.com / overlay**
- Searches: "news.booking.com Booking.com app in ChatGPT launch apps SDK October 2025".
- Opened:
  - phocuswire (7 Oct 2025)
  - skift 3 Nov 2026
- Skift 6 Oct 2025 is the cited source (seen in search results).

**C07 Walmart / substitute**
- Searches: "Walmart terms of use 2026 AI agents scraping machine learning prohibited".
- Opened:
  - walmart.com Terms of Use (last updated 21 Sep 2026)
  - walmart.com robots.txt

**C08 eBay / synthetic participant**
- Searches: "eBay user agreement 2026 AI agents buy-for-me LLM-driven bots automated accounts update".
- Opened: ebay.com User Agreement (eff. 28 Jun 2026; prior 20 Feb 2026).
- robots=unreadable (curl refused; not attempted via WebFetch after the pattern of blocks).

**C09 Spotify / proxy**
- Searches:
  - "Spotify developer policy 2026 AI agents control playback on behalf of users"
  - exact-phrase search for "Do not create an agent or assistant"
- Opened:
  - spotify.com end-user agreement (last updated 4 Sep 2026)
  - user-guidelines
  - developer.spotify.com policy.md and /policy/ (eff. 7 Jan 2027)
  - developer blog 6 Feb 2026
  - community thread quoting the earlier voice-assistant clause
  - building-with-ai tutorial
  - foro3d (Oct 2026 overlay plans)
  - open.spotify.com robots.txt (AI training bots blocked: SUBSTITUTE evidence, not used here per R2)

**C10 Substack / synthetic participant**
- Searches: "Substack policy AI-generated newsletters content guidelines AI disclosure bots accounts 2026".
- Opened:
  - substack.com/content (updated 29 Sep 2026)
  - substack.com/tos (updated 6 Oct 2026; two passes)
  - NPR 12 Aug 2026
  - Axios 23 Jul 2026

**C11 Amazon / synthetic participant**
- Searches: "Amazon conditions of use 2026 update AI agents agent automated shopping clause".
- Opened:
  - KDP content guidelines G200672390
  - sellersprite blog on the BSA Agent Policy (eff. 4 Mar 2026; secondary)

**C12 TikTok / proxy**
- Searches:
  - "TikTok terms of service 2026 automated scripts..."
  - "TikTok content inside ChatGPT OR Gemini ... 2026"
- Opened:
  - tiktok.com ToS (blocked)
  - opentermsarchive memo (US terms 23 Jan 2026)
  - ConductAtlas CA-P-018595 (ToS dated 15 Jul 2026)
  - NY AG filing 2026 Q1Q2 Annex A, the primary copy of the US ToS dated 15 Jul 2026 (two passes)
  - TechCrunch 5 Oct 2026 (TikTok AI Shopping Assistant)

**C13 TikTok / substitute**
- Same sources as C12, plus tiktok.com robots.txt (robots_disallowed).
- No AI licence found in the news searches.

**C14 YouTube / overlay**
- Opened:
  - developers.google.com/youtube/terms/developer-policies (live, dated 2026-11-06)
  - revision-history (last entry 1 Jun 2026; no III.F.2 change)

**C15 Etsy / overlay**
- Searches:
  - "Etsy ChatGPT Instant Checkout 2026 fee Etsy Gemini UCP"
  - "Etsy Q3 2026 earnings agentic commerce"
  - "OpenAI Instant Checkout discontinued OR scaled back 2026"
- Opened:
  - digitalcommerce360 15 Jan 2026
  - valueaddedresource Q3 2026 (31 Oct 2026)
  - ecommercebytes (closed)
  - openai.com/index/buy-it-in-chatgpt (29 Sep 2025)
  - searchengineland (6 Mar 2026 walkback)

**C16 The Guardian / substitute**
- Searches:
  - "Guardian Media Group AI licensing deal 2026"
  - "theguardian.com robots.txt GPTBot ClaudeBot disallow"
  - "Guardian robots.txt still blocks GPTBot after OpenAI deal"
  - "Guardian Media Group 2026 AI licensing Amazon OR Microsoft OR Perplexity OR ProRata"
- Opened:
  - theguardian.com ToS (blocked)
  - open-platform (blocked)
  - inpublishing (OpenAI deal, Feb 2025)
  - Nieman Lab 28 Jan 2026
  - Press Gazette 22 Jan 2026

**C17 YouTube / substitute**
- Searches: "YouTube robots.txt GPTBot ... OR YouTube AI training third-party opt-in creators".
- Opened:
  - support.google.com/youtube/answer/15509945
  - youtube.com ToS
  - youtube.com robots.txt

**C18 Financial Times / overlay**
- Searches:
  - "Financial Times AI partnership 2026 ChatGPT Claude Perplexity Ask FT licensing"
  - "Financial Times AI deals 2025 2026 ... new partnership"
- Opened:
  - aboutus.ft.com (blocked)
  - openai.com/index/content-partnership-with-financial-times (29 Apr 2024)
  - talkingbiznews (FT-Google pilot, Feb 2026)
  - ft.com robots.txt (blocked)

**C19 Reddit / synthetic participant**
- Searches: "Reddit 2026 bot accounts label ... Responsible Builder Policy".
- Opened: Reddit Responsible Builder Policy (updated 5 Oct 2026).
- Search results report the March 2026 bot labels and human verification.

**C20 TikTok / overlay**
- Searches: "TikTok for Developers terms of service display API embed attribution ... 2026 AI".
- Opened:
  - developers.tiktok.com developer guidelines (updated 4 Aug 2026)
  - display-api overview (fetch failed)
  - opentermsarchive developer-terms memo (26 Dec 2025)

**C21 Reddit / substitute**
- Searches: "Reddit data licensing 2026 Google OpenAI renewal deal Anthropic lawsuit Perplexity lawsuit status".
- Opened: Responsible Builder Policy (as C19).
- reddit.com robots.txt: SITE_BLOCKED.

**C22 LinkedIn / substitute**
- Searches:
  - "LinkedIn user agreement 2026 scraping crawlers prohibited AI training lawsuit"
  - exact clause-text search
- Opened:
  - linkedin.com user agreement (blocked)
  - ConductAtlas CA-P-002596 (clause "no longer published")
  - Bloomberg Law 18 Dec 2025
  - NY AG LinkedIn filing (appendix blank)
  - LinkedIn help a1341387 (blocked)
  - news.linkedin.com 17 Sep 2025
  - actually-useful-extensions (secondary paraphrase)
  - digitalpolicyalert (ProAPIs consent judgment 16 Sep 2026)

**C23 Google Search / synthetic participant**
- Opened:
  - developers.google.com/search spam-policies (live, updated 2026-11-23)
  - using-gen-ai-content (live, updated 2026-12-01)
- Both live pages post-date the coding date. The scaled-content policy dates from Mar 2024.

**C24 YouTube / proxy**
- Searches: "YouTube Gemini Ask AI agent acts on your behalf YouTube 2026 agentic".
- Opened:
  - youtube.com ToS (eff. 15 Dec 2023)
  - API Services policies (III.E.6, IV.I.14)

## Rules I found ambiguous

1. **I1 versus I2, and how the I2 categories are drawn.**
   - I1 says approval, permission or quota is `terms_clause`. I2 lists "approval-based API access" under `contract_protocol` and ranks it above `label_demotion`.
   - For Reddit synthetic participant (approval plus App label) and YouTube substitute (approved company list), I followed I2 and coded `contract_protocol`. Under I1 they could be `terms_clause` or `label_demotion`.
   - R4 says generic paid-API display terms are `terms_clause`. Yet I2's "paid content or data licence" could arguably cover a paid API such as X's.
2. **`open` versus `admit_on_terms` (P2 against the admit_on_terms definition).**
   - When a platform makes an affirmative protocol invitation that also carries published conditions, both values fit. Shopify's WebMCP/UCP checkout for browser agents requires Web Bot Auth identity and buyer authorization.
   - No precedence is given between them. I chose `open`.
3. **P4/P3 when an API is the sanctioned route.**
   - X, TikTok and YouTube ban non-API automation "except with written permission". Each also runs a public developer programme through which apps act for users.
   - It is unclear whether that programme is a "public programme" for the proxy role, which would give `admit_on_terms`. The codebook's example "non-API-based forms of automation" in P3 implies block, so I coded `block` and noted the API route.
   - The same issue arises for synthetic participants (eBay, Substack). Old generic anti-automation clauses technically reach AI-run accounts, but the platforms tolerate AI-assisted human accounts in practice.

Other minor points:
- **"Archive snapshot not after 18 Oct" was unachievable.** For pages updated after that date (YouTube API policies 6 Nov 2026, Google Search pages Nov/Dec 2026, Spotify developer policy eff. 7 Jan 2027), I inferred the in-force text from revision histories or effective dates. These are marked conflict=version where relevant.
- **own_agent scope is unclear for OVERLAY and SUBSTITUTE.** It is unclear whether this means the parent's general assistant (Grok, Gemini, Doubao) or an agent operating on the same platform. I used the parent's assistant when it displays or uses the platform's content.
- **TikTok ownership.** The parent changed in Jan 2026 (TikTok USDS Joint Venture). Whether ByteDance's agents count as "parent" agents for the US entity is unclear.
- **E1 evidence dates for undated pages.** Several help pages carry no date (YouTube disclosure and third-party training pages, KDP). I used the launch or announcement date from press.
