# Coder 4 log (blind second coding, codebook v2.1, state as of 18 Oct 2026)

Coded 10 Dec 2026. Tools: WebSearch, WebFetch. Every fetched page was a live page or the fetcher's stored copy.

## Access limits that affected every cell
- **Internet Archive:** unreachable. web.archive.org was blocked for WebFetch and archive.org was refused by the network proxy. No snapshots were used. When the live text post-dated 18 Oct 2026, I identified the version in force from the document's own dates and from change trackers (ConductAtlas diffs), and I flagged the tracker text as secondary (E2).
- **Direct fetch blocked or robots-disallowed:** linkedin.com, bbc.co.uk/bbc.com, ft.com (including help.ft.com), reddit.com/redditinc.com, facebook.com, amazon.com, etsy.com/legal/creativity. For these sites robots.txt is recorded as `robots=unreadable`. Curl from the sandbox was refused for every platform host.

## Per cell: searches and sources

**D01 LinkedIn proxy**
- Searches: "LinkedIn User Agreement bots or other unauthorized automated methods 2026"; "LinkedIn AI agents browser automation policy 2026 prohibited software extensions"; "LinkedIn User Agreement Effective 2026"; "LinkedIn Hiring Assistant agent launch globally".
- Opened: linkedin.com User Agreement, help a1341387 and robots.txt (all robots-disallowed); NY AG 2026 Q1-Q2 LinkedIn filing (appendix blank); ConductAtlas dos-and-don'ts and history pages; contentin.io (2026-07-28); news.linkedin.com terms update (2025-09-17).
- The 2025-11-03 effective date is the announced date. I could not confirm it on a primary page.

**D02 Booking.com synthetic participant**
- Searches: Booking.com AI reviews/bots content standards; Booking.com AI-generated reviews 2026; Booking agentic AI 2026; Demand API terms/fake review enforcement.
- Opened: booking.com/content/terms (in force: 25 Aug 2025; next version effective 10 Dec 2026); content guidelines; guest review standards; robots.txt (no AI groups).
- Result: unclear after P1.

**D03 Deezer synthetic participant**
- Searches: Deezer AI music tagging policy 2026; Deezer newsroom Sep/Oct 2026.
- Opened: newsroom-deezer.com 2026/07 post (redirect loop, not read); newsroom-deezer.com/2026/10 archive; MBW article of 2026-10-13.

**D04 Spotify overlay**
- Searches: Spotify app in ChatGPT 2026.
- Opened: newsroom.spotify.com/tag/oai/ (posts of 2025-10-06, 2025-12-17 and 2026-03-23).

**D05 LinkedIn synthetic participant**
- Same sources as D01, plus the LinkedIn API Terms quoted by contentin.io.

**D06 BBC substitute**
- Searches: BBC AI licensing 2026; BBC robots.txt AI crawlers; BBC Perplexity legal action 2026; the quoted phrase "disallowing two of Perplexity's crawlers".
- Opened: bbc.co.uk and bbc.com robots.txt (blocked); Press Gazette deals tracker; the-decoder; ibc.org; newssniffer mirror of the BBC News article.

**D07 The Guardian overlay**
- Searches: GMG OpenAI partnership; Google AI pilot with publishers (Dec 2025).
- Opened: openai.com GMG post (2025-02-14); blog.google partnerships post (2025-12-10); Press Gazette tracker (lists ProRata, Google and Apple deals; the Apple deal of 2026-11-30 post-dates the coding date).

**D08 Etsy synthetic participant**
- Searches: Etsy creativity standards AI disclosure 2026.
- Opened: etsy.com/legal/creativity (client error); TechCrunch (2024-07-09); valueaddedresource (change of 2026-10-22, after the coding date); etsy.com/legal/api, checked twice for automated-listing clauses.

**D09 Walmart proxy**
- Searches: Walmart terms of use and AI agents 2026; the exact clause phrase "robot, spider, site search/retrieval application".
- Opened: walmart.com robots.txt (no agent groups; /account disallowed); corporate.walmart.com agent post (2026-10-21, after the coding date); TechCrunch of 2026-10-21; ConductAtlas prohibited-conduct page, version diff (the 2026-10-16 capture with Last Updated 2026-09-09, against 2026-10-26) and scraping provision.

**D10 Shopify overlay**
- Searches: Shopify Agentic Storefronts supplemental terms fee.
- Opened: shopify.com/legal/terms-agentic-storefronts (last updated 2026-10-06) and the upcoming-update page (effective 2026-05-25).

**D11 Spotify substitute**
- Searches: Spotify Developer Policy, May 2025 AI clause.
- Opened: developer.spotify.com/policy (live version effective 2027-01-07, so not the version in force); open.spotify.com robots.txt; Hypebot (2025-09) for the in-force 2025-05-15 version.

**D12 TikTok synthetic participant**
- Searches: TikTok community guidelines 2026, AIGC labels and automated accounts.
- Opened: tiktok.com community guidelines integrity page (2024 version); NY AG 2026 Q1-Q2 TikTok filing, three parts (Community Guidelines effective 2026-09-24; ToS 3.4 and 3.10).

**D13 X synthetic participant**
- Searches: X automation rules and AI bots 2026; X API pay-per-use 2026.
- Opened: help.x.com automation rules ("Updated April 2026"); docs.x.com restricted use cases; opentweet.io (cites ToS effective 2026-10-09); docs.x.com pricing.

**D14 Cloudflare substitute**
- Searches: Cloudflare 2026 AI crawler defaults and pay per crawl.
- Opened: blog.cloudflare.com content-independence-day-ai-options (2026-07-01; defaults effective 2026-09-15).

**D15 Financial Times proxy**
- Searches: FT terms on automated access and AI agents; FT terms clause via trackers; help.ft.com terms on AI.
- Opened: ft.com robots.txt and help.ft.com terms (both blocked); gov.uk FT response to the CMA; Digiday Q&A with FT policy head; UCSD FT licence (2024); LUT libguide.
- Result: unclear after P1.

**D16 eBay proxy**
- Searches: eBay User Agreement 2026 "buy-for-me agents"; eBay third-party agent partnerships 2026.
- Opened: valueaddedresource (Jan 2026); Modern Retail (Dec 2025 robots/agent policy); eBay Connect 2026 deck ("selected external agents"); ebay.com User Agreement (effective 2026-06-28).

**D17 Meta substitute**
- Searches: Meta scraping lawsuits 2026; the Facebook ToS "automated means" clause.
- Opened: facebook.com robots.txt (robots-disallowed); Meta Automated Data Collection developer page; ConductAtlas ToS provision (Jan 1, 2025 text, captured 2026-09-12); Meta Platform Terms.

**D18 Reddit overlay**
- Searches: Reddit content in AI assistants 2026; Reddit new AI deal 2026; Responsible Builder Policy.
- Opened: redditinc.com Data API terms and reddit.com robots.txt (both blocked); CJR (2025-10-02); TechRepublic (2026-07-23); Responsible Builder Policy via a mirror; NY AG 2025 Q4 Reddit filing (User Agreement effective 2025-06-28).
- Result: unclear after P1.

**D19 Google Search overlay**
- Opened: ai.google.dev Gemini API terms (Grounding section; effective 2026-03-23); Gemini API pricing.

**D20 Walmart overlay**
- Searches: Walmart and OpenAI Instant Checkout; Walmart, Meta Muse and Gemini UCP 2026.
- Opened: corporate.walmart.com Google/Gemini post (2026-01-11); Digiday on Muse (2026-11-24, after the coding date).

**D21 Amazon proxy**
- Searches: Amazon v. Perplexity injunction 2026; Amazon blocks AI agents Sept 2026; the Amazon Conditions of Use agent clause.
- Opened: mixed-news (2026-09-22); Engadget (Ninth Circuit, 2026-08-04); SEJ on robots.txt (fetched 2026-09-22); amazon.com Conditions of Use (robots-disallowed); ConductAtlas agent provision; digprjsurvey.amazon.com copy of the Conditions of Use (last updated 2026-08-14), read twice.

**D22 Etsy substitute**
- Opened: etsy.com robots.txt (stored copy of 2026-10-22: llms.txt link, no AI groups); etsy.com/legal/api (last updated 2026-08-18).

**D23 Google Search substitute**
- Searches: Google v. SerpApi status 2026; Google blog on SerpApi.
- Opened: policies.google.com/terms (effective 2026-07-30); seroundtable (2026-11-10); blog.google SerpApi post (2025-12-19).

**D24 Cloudflare proxy**
- Searches: Cloudflare signed agents and Web Bot Auth.
- Opened: developers.cloudflare.com signed-agents policy (page last updated 2026-11-12, after the coding date); blog.cloudflare.com signed-agents (2025-08-28); the 2026-07-01 blog from D14.

## Rules I found ambiguous, and why

1. **P1 "pending" against the allowed value set.** P1 says a cell with a skipped step is coded `pending`, but neither INSTRUCTIONS.md nor the permission value list includes `pending`. I completed P1 for all three unclear cells. Where robots.txt could not be read and the archive was unreachable, I recorded `robots=unreadable` as P1.3 allows, and did not code `pending`.
2. **P3 for data-gathering clauses applied to proxies (D09 Walmart).** The Walmart clause in force bars devices that "retrieve, index, scrape, data mine or otherwise gather Materials". P3a narrows reach for synthetic participants only, and there is no matching rule for proxies. I read "retrieve" as covering a browser agent and coded `block`. Walmart's own statement of 2026-10-21 that agents "may shop through a web browser" points towards `tolerate`. A rule like P3a for proxies would settle this.
3. **P4 "sole discretion" combined with a published eligibility standard (D21 Amazon).** Amazon's Agent Terms say "may limit ... at our sole discretion", which P4 treats as `block`, but they also publish conditions (identify as Agent/[name], no human mimicry). P4 counts a published eligibility standard as a public programme, which gives `admit_on_terms`. This is despite named robots.txt blocks on some agents and the Muse cut-off. A coder who reads the eligibility standard as only conditions of a block would code `block` with `technical_block`.
4. **P3a and a single AI account against bulk automation (D12 TikTok, D02 Booking).** It is unclear whether "using automation to run many accounts" reaches one AI-run account. It is also unclear whether "automated assistants (including AI-powered assistants) to access the Platform" counts as an "LLM-driven bot" under P3a. Both readings change the code.
5. **Default rule against admission programme for infrastructure (D14, D24 Cloudflare).** U3 asks for the platform default, P5 asks for `admit_on_terms` with a default block noted, and U3a excludes participant opt-in programmes. Pay-per-crawl is devolved, but the Verified Bots/Signed Agents list is run by Cloudflare, so I treated it as a public programme. The default block of 2026-09-15 covers only ad-displaying pages of new domains, which makes "the default" itself partial.
6. **OWN_AGENT for the overlay role.** It is unclear what "the platform's own agent in this role" means for an overlay. I coded `yes` only where the parent runs an assistant that shows the platform's content inside the assistant's interface (Google: Gemini). Walmart's Sparky, Spotify's DJ and Reddit Answers run in the platform's own interface, so I coded them `no`.
7. **X: which sub-rule decides (D13).** Automated posting through the API is admitted on terms, while AI reply bots need prior written approval, which is `block` under P4 unless there is a programme. The codebook has no rule for choosing between sub-rules inside one role on a single service, since U2 covers only divergent services. I coded the general rule and recorded the reply-bot restriction in the note.
8. **E1 dates without a day (D13), and robots.txt with no date (D11, D06).** E1 asks for the operative document's date, but robots.txt files carry none and the X rules state only "April 2026". I used the first of the month and dated D11 from the policy terms, and said so in the notes.
9. **"Most recent dated evidence wins" with several concurrent deals (D07).** The OpenAI, ProRata and Google pilot deals all give the same codes. I cited the most specific primary source (OpenAI, 2025-02-14) rather than the newest one (Google pilot, 2025-12-10). The rule could say whether "most recent" also governs the choice of source_url when the codes agree.
