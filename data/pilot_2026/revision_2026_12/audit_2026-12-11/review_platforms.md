# Review of platform-level claims (Tasks A and B)

Scope: body_final.tex (all of it for internal consistency; Sections 5.4, 5.5, 6, 7.1, 7.3, 7.4 and 8 for external accuracy), main.tex (abstract and revision note), tables.tex, appendix.tex (table and notes a to m), against consensus_revised_2026-12.csv and the cited sources. Coding date: 18 Oct 2026. No files were edited.

Counts I recomputed from the CSV, all of which match the text and tables: permission across the 80 cells (block 30, admit on terms 21, unclear 14, open 8, tolerate 2, n.a. 5); every row of Table 2; the October 2026 rows in the Table 2 note (55 cells); the Table 3 baseline, A, B and C rows (C = 51 cells); the instrument, monetisation and own-agent totals in Appendix A; unclear cells by role (6/5/3/0); 16 of 20 substitute blocks (6 technical, 9 terms, 1 litigation); 9 of 12 proxy blocks resting on general clauses; the 7 + 5 split of the twelve social/media proxy cells; 6 label/demotion cells among the 10 admitted synthetic participants; 8 open + 6 admitted overlays; 5 paid overlays; the 9 recoded cells (Walmart proxy, TikTok proxy, Guardian proxy, X overlay, Meta overlay, eBay synthetic participant, and the Etsy, Substack and TikTok substitute cells).

Web access: direct WebFetch of URLs taken from evidence.tex was refused for lack of provenance. Every source below was therefore reached through a URL that a web search returned. Several of those pages are stored copies retrieved after the coding date, and the item says so where that matters.

---

## A. Errors

1. **body_final.tex line 198 (Section 5.3): overlay arrangements contradict the codes**
   - Current: "No overlay arrangement was found for Reddit, LinkedIn, Meta or X."
   - Proposed: "No overlay arrangement was found for Amazon, Reddit, LinkedIn, Deezer or the BBC."
   - Evidence: in the CSV, Meta overlay = admit_on_terms/free/contract_protocol (ads MCP server, revised 10 Dec 2026), and X overlay = admit_on_terms/paid/terms_clause (Developer Agreement display licence, revised 10 Dec 2026). The same paragraph says "The exception is X, whose display terms come with paid API access", and line 174 describes both cells as admitted. The five unclear overlay cells are Amazon, Reddit, LinkedIn, Deezer and the BBC (Appendix A, line 86: overlay 5). The sentence is left over from the October version. A related point in the same paragraph: TikTok's and Substack's overlays are an ads connector and a read-only MCP server, not "overlays on attribution terms", and Meta's free advertiser-side overlay is missing from that list. Suggested rewording: "Among media and social platforms the admitted overlays are mostly free (TikTok, YouTube, Spotify, Substack and Meta)".
   - Severity: ERROR

2. **body_final.tex line 269 (Section 5.7, check A): wrong count**
   - Current: "and none of the eight is blocked"
   - Proposed: "and none of the nine is blocked"
   - Evidence: Table 3, check A, overlay row = 0, 0, 3, 6 (9 coded cells): admit on terms for eBay, Substack and Meta, and open for Etsy, Walmart, Shopify, Booking.com, TikTok and Spotify. "Eight" is the October figure, from before Meta's overlay was recoded. Also, eBay's API route, Substack's read-only MCP server and Meta's ads MCP server are not cases where "the platform's own app, checkout or playback runs inside the agent". Suggested rewording: "...holds only arrangements in which the platform's own app, checkout, playback or API service runs inside the agent".
   - Severity: ERROR

3. **main.tex line 59 (revision note): misdescribes the recodes**
   - Current: "This revision recodes nine cells after source checks, two blind coding passes by LLM agents and a targeted search of unclear cells (among them Booking.com’s and Walmart’s proxy cells, read in the wrong versions of their terms)"
   - Proposed: "This revision recodes nine cells after two blind coding passes by LLM agents and a targeted search of unclear cells, and re-sources others after source checks (among them Booking.com’s proxy cell, read in a superseded version of its terms; its code is unchanged)"
   - Evidence: Appendix note e says that for Booking.com "The code (block, terms clause) is unchanged", so the cell is not one of the nine. Note f says the pilot read Walmart's terms "in the version of 9 September 2026", which is the version in force on the coding date. Only a *draft* of the revision misdated section 16.L. Walmart's cell went from tolerate to block because of the second blind pass and rules P3/P4 (body line 137), not because the wrong version had been read. A related fix in tables.tex line 45 ("Appendix A, notes e, f, l and m"): the nine recodes are documented in notes f (1), l (4) and m (4). Note e covers a re-sourced cell, so either drop "e" or write "notes f, l and m; note e records a re-sourced cell".
   - Severity: ERROR

4. **main.tex line 64 (abstract), body_final.tex lines 244 and 250 (Section 5.6), and body_final.tex line 319 (conclusion): regulators named as a source of proxy rules**
   - Current (abstract): "Rules written for agents that act for users come mainly from a few commerce platforms, infrastructure providers, courts and regulators."
   - Current (5.6): "The working rules for proxies appear to be emerging elsewhere, in three places." … "The third is regulators, who now set terms directly for substitutes and for chatbots acting in their own name."
   - Current (conclusion): "Rules written for agents that act for users remain rare outside commerce and are being supplied by infrastructure providers, courts and regulators as much as by platforms."
   - Proposed (abstract): "Rules written for agents that act for users come mainly from a few commerce platforms, infrastructure providers and courts, while regulators have so far set terms for other roles."
   - Proposed (5.6): "The working rules for agents appear to be emerging elsewhere: for proxies in infrastructure and the courts, and for other roles in regulation." Alternatively, keep "three places" and add to the regulators paragraph: "No regulatory rule on proxies was found."
   - Proposed (conclusion): "Rules written for agents that act for users remain rare outside commerce, and infrastructure providers and courts are shaping them alongside platforms; regulators have so far acted on substitutes and synthetic participants."
   - Evidence: Section 5.6 itself says regulators set terms "for substitutes and for chatbots acting in their own name" (the CMA's Google Search conduct requirement concerns the substitute role, and the EC's WhatsApp interim measures concern synthetic participants). No regulatory rule on proxies is cited anywhere, and the CSV has none. "As much as by platforms" is a quantitative claim the pilot does not support. Three commerce platforms and two infrastructure providers have agent-specific proxy rules. The only court ruling (Ninth Circuit, Amazon v. Perplexity) vacated an injunction rather than setting a rule.
   - Severity: ERROR

5. **body_final.tex line 319 (conclusion): visibility claim extended to all roles**
   - Current: "Platforms admit agents that keep them visible as the provider, and where visibility is lost they explicitly admit only paid or attributed uses of their content."
   - Proposed: "Among agents that hold the user in their own interface, the pilot's platforms admit those that keep them visible as the provider, and every explicit admission of a third party's use of their content is paid, attributed or both."
   - Evidence: as written, the claim covers proxies, which act inside the platform's own interface and so keep it visible, yet 12 of the 14 coded proxy cells are blocked (Table 2). The visibility pattern in Sections 5.2 and 5.7 is drawn only from the overlay and substitute roles. "Where visibility is lost … attributed" is also self-contradictory, because attribution is visibility. The proposed wording matches the abstract and check A (line 269). The same scope problem appears in P2 (item 22).
   - Severity: ERROR

6. **body_final.tex line 196 (Section 5.3): transaction-fee platforms selected without eBay and Amazon**
   - Current: "The four platforms paid mainly through transactions or transaction-linked fees (Etsy, Walmart, Shopify and Booking.com) all have open overlay cells"
   - Proposed: "Four of the platforms paid mainly through transactions or transaction-linked fees (Etsy, Walmart, Shopify and Booking.com) have open overlay cells, eBay's is admitted on terms and Amazon's is unclear" (or state the criterion that excludes eBay and Amazon).
   - Evidence: Appendix A gives Etsy, eBay and Amazon the same business model, "marketplace; commission + ads". eBay's overlay is admit_on_terms and Amazon's is unclear (CSV rows eBay/overlay and Amazon/overlay). "All" holds only if eBay is left out, and the text gives no reason for leaving it out. Line 200 treats Amazon as a separate case, but eBay is never mentioned.
   - Severity: ERROR

## B. Minor issues: internal consistency

7. **body_final.tex line 311 (Section 7.3): correction history mis-stated**
   - Current: "one cell had to be corrected because a superseded version of terms had been read and one because a later version had been misdated, and eight more after two blind passes and a targeted search found primary documents the pilot had missed"
   - Proposed: "one cell (Booking.com's proxy) had to be re-sourced, its code unchanged, because a superseded version of terms had been read, and nine cells were recoded after two blind passes and a targeted search found primary documents or rule applications the pilot had missed; a draft of the revision also misdated a later version of Walmart's terms"
   - Evidence: notes e and f, and body line 137. Walmart's recode came from the second blind pass. The misdating affected only a draft, never a posted version. The current text adds up to 1 + 1 + 8 = 10 corrections, which a reader will compare with "nine".
   - Severity: MINOR

8. **appendix.tex line 42 and consensus_revised_2026-12.csv line 36: Meta synthetic-participant cell (dagger and stale CSV note)**
   - Current (CSV): "rate cards as of 12 May 2026" and "EEA/Italy charges stopped 13 May 2026"; the note says nothing about Türkiye and has no "REVISED 10 Dec 2026" entry.
   - Current (appendix): "barred elsewhere)\textsuperscript{g}\,$\dagger$"
   - Proposed: update the CSV note to "rate cards updated 15 Oct 2026; Italy (from 16 Feb 2026) and 29 other EEA countries (from 11 Mar 2026) free since 13 May 2026; Brazil per-message; Türkiye free from 15 Oct 2026 (read 19 Oct and 10 Dec 2026). REVISED 10 Dec 2026 (re-sourced, code unchanged)". This brings it in line with body line 170, note g, evidence.tex line 79 and the dagger.
   - Evidence: the WhatsApp AI Providers pricing page (stored copy retrieved 27 Oct 2026, https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/ai-providers) lists Italy (+39, charged 16 Feb to 12 May 2026), 29 European countries (charged 11 Mar to 12 May 2026), Brazil (charged) and Türkiye (+90, from 15 Oct 2026, no charge), and says "updated Oct. 15, 2026". The text is correct and the CSV is out of date. The appendix has 15 daggered cells but the CSV has only 14 December-revised rows, and Meta's synthetic-participant cell is the one without a matching revision note.
   - Severity: MINOR

9. **tables.tex line 78 and body_final.tex line 271 (check B): Booking.com substitute does not fit B's own definition**
   - Current: "substitute: Booking.com, Meta, TikTok, Etsy, Substack" / "five substitute cells (Booking.com, Meta, TikTok, Etsy and Substack)"
   - Proposed: either remove Booking.com from check B (substitute row becomes 12, 5, 3, 0, and "Substitutes remain mostly blocked (12 of 20)"), or add a sentence explaining why the scraping limb of A15.2 counts as naming neither AI nor agents.
   - Evidence: check B covers only clauses "naming neither AI nor agents". Booking.com's substitute cell rests on A15.2 and A15.3 (CSV Booking.com/substitute). A15.2 names "automated assistants", including AI-powered assistants, and A15.3 names "AI-powered assistants" (Booking.com terms, current version read via https://www.booking.com/content/terms.en-gb.html). For the same reason, Booking.com's proxy cell is excluded from B as agent-specific. Etsy's API Terms also bar AI training (CSV Etsy/substitute), but the cell rests on the ToS clause, so Etsy is defensible.
   - Severity: MINOR

10. **body_final.tex line 176 (Section 5.2): "crawler-specific" technical blocks**
    - Current: "an agent- or crawler-specific technical block in six cases"
    - Proposed: "a technical block in six cases, four of them naming AI crawlers or agents (Amazon, eBay, Deezer, the BBC) and two resting on general bot detection (the Guardian, alongside a GPTBot block, and Google's SearchGuard)"
    - Evidence: the CSV notes for Google Search/substitute ("SearchGuard anti-bot barrier") and the Guardian/substitute ("bot detection and blocking ('Operation Leaky Bucket') and GPTBot robots.txt block … current robots.txt unverifiable").
    - Severity: MINOR

11. **appendix.tex line 83 (note m): prior codes not stated**
    - Current: "Etsy’s Terms of Use in effect until 15 December 2026 (section 6.C) and Substack’s Terms of Use of 6 October 2026 bar crawling, scraping and spidering without permission"
    - Proposed: add "(both cells were coded tolerate in the October version)". Also adjust the note's heading: the Etsy cell came from the second blind pass, the Guardian and Meta cells from the unclear-cell search, and Substack (not an unclear cell) was recoded for consistency.
    - Evidence: the October counts in the Table 2 note (substitute tolerate 3, now 1) and the CSV notes for Etsy/substitute and Substack/substitute.
    - Severity: MINOR

12. **consensus_revised_2026-12.csv line 3 (Amazon overlay): evidence date does not match the source**
    - Current: "Amazon,overlay,unclear,na,none,yes (Buy for Me),2026-02-27"
    - Proposed: "2026-03-17" (or record 2026-02-27 explicitly as the date of the Amazon–OpenAI deal)
    - Evidence: the Forrester blog by Emily Pfeiffer is dated 17 March 2026 (https://www.forrester.com/blogs/power-couple-openai-amazon-may-have-just-won-consumer-agentic-commerce). Body line 234 and evidence.tex line 55 also give 17 Mar 2026.
    - Severity: MINOR

## C. Minor issues: external accuracy (Sections 5.4, 5.5, 6, 7, 8 and the notes)

13. **body_final.tex line 210 (5.4): Cloudflare "signed agent" in the present tense**
    - Current: "Cloudflare treats OpenAI’s crawler and its ChatGPT agent as separate verified identities, the agent as a user-directed “signed agent”"
    - Proposed: "Cloudflare classed OpenAI's ChatGPT agent as a user-directed “signed agent”, separate from its crawler (Cloudflare blog, 28 Aug 2025); since 1 July 2026 signed agents have been verified bots marked as intermediary agents (Cloudflare Developers, read 18 Oct 2026)"
    - Evidence: the verified-bots page says "Signed agents are now Verified" and "As of July 1, 2026, the distinction between a Verified bot and a signed agent is expressed by a new metadata field" (Direct vs Intermediary) (https://developers.cloudflare.com/bots/concepts/bot/verified-bots/index.md; stored copy, page modified 12 Nov 2026). The blog of 28 Aug 2025 (https://blog.cloudflare.com/signed-agents/) names ChatGPT agent in the first cohort. It does not explicitly say the crawler and the agent are "separate identities", although that is implied.
    - Severity: MINOR

14. **body_final.tex line 210 (5.4): eBay "testing" OpenAI's agents**
    - Current: "eBay was reported as testing OpenAI’s agents under a permission-based arrangement while blocking others (Shopifreaks, 26 Jan 2026)"
    - Proposed: "eBay's new User Agreement was reported to allow agents such as OpenAI's with its prior permission while blocking others (Shopifreaks, 26 Jan 2026); eBay had earlier been reported as testing third-party agents including OpenAI's (Digital Commerce 360, 31 Oct 2025)"
    - Evidence: Shopifreaks (https://www.shopifreaks.com/ebay-bans-unapproved-agentic-shopping-bots-from-its-platform-set-stage-for-more-partnerships/) says "eBay does allow for bots with prior permission such as OpenAI" and does not mention testing. The testing claim matches the Digital Commerce 360 entry in evidence.tex line 41. The CSV note (eBay/proxy) cites MediaPost, 23 Jan 2026.
    - Severity: MINOR

15. **body_final.tex line 216 (5.4): "only exception" not in the source**
    - Current: "eBay’s cart subdomain was reported in December 2025 to name Google’s shopping bot as its only exception"
    - Proposed: "eBay's cart subdomain was reported in December 2025 to block automated agents but allow Google's shopping bot"
    - Evidence: Modern Retail, 8 Dec 2025 (https://www.modernretail.co/?p=145741) says the cart robots.txt "now explicitly blocks all automated agents" and names Google's shopping bot as allowed. It does not say this is the only exception.
    - Severity: MINOR

16. **body_final.tex line 218 (5.4): timing of the Walmart–Muse announcement is ambiguous**
    - Current: "was named days later among the retailers joining Muse as connectors"
    - Proposed: "was named four days later (24 Sep 2026, before the coding date) among the retailers joining Muse as connectors"
    - Evidence: the sentence puts "on the coding date" (18 Oct) next to "days later", so it can be read as days after 18 Oct. Meta's Connect announcement was on 24 Sep 2026 (CSV Walmart/overlay; evidence.tex line 82), four days after Amazon cut off Muse on 20 Sep.
    - Severity: MINOR

17. **body_final.tex lines 230 and 234 (5.5): ownership claims**
    - (a) Current: "is trained on it (CO/AI, 5 Jun 2025)". This sentence also asserts that xAI "became part of SpaceX in February 2026", and a June 2025 source cannot support that. Proposed: add a 2026 source. The fact is correct: SpaceX acquired xAI in early February 2026 (e.g. https://builtin.com/articles/elon-musk-consolidates-xai-spacex-20260203). The X training ban can now be cited to the primary text, X Developer Agreement s.III.A(k) of 27 Apr 2026 ("use the X API or X Content to fine-tune or train a foundation or frontier model"; https://docs.x.com/developer-terms/agreement.md).
    - (b) Current: "From November 2025 LinkedIn trains generative models on member data". Proposed: "From November 2025 LinkedIn extended training of generative models to member data in the EU, EEA, Switzerland and the UK (it already trained on US members' data)". The CSV note (LinkedIn/substitute) itself gives the EEA/CH/UK scope.
    - (c) Current: "and is reported to surface its data through Microsoft’s Copilot (Everything-PR, Jun 2026)". The source (published 15 Jun 2026, updated 22 Oct 2026) says "LinkedIn data is now routinely available to Copilot in Outlook, Word, PowerPoint". The CSV, however, codes LinkedIn's overlay unclear with "Microsoft Copilot integration with parent not verified". Proposed: either add "(an affiliate arrangement not coded in the overlay cell, which concerns third parties)" or reconcile the CSV note.
    - (d) Current: "Meta re-admitted such chatbots in Europe for a per-message fee in March 2026 (Thurrott, 5 Mar 2026)" and, in appendix.tex line 77, "re-admitted in Europe for a per-message fee (March 2026)". Proposed: "in Italy from 16 February and in 29 other European countries from 11 March 2026". The WhatsApp pricing page lists Italy as charged from 16 Feb 2026 and the other 29 countries from 11 Mar 2026. Thurrott (5 Mar 2026, https://www.thurrott.com/?p=333392) mentions Italy's earlier fee. The rest of the WhatsApp sequence checks out: ban effective 15 Jan 2026 (Business Standard, 22 Oct 2025, "main service" wording confirmed); Meta AI the only chatbot left (Thurrott); fees stopped 13 May 2026; EC IP/26/1276 of 9 Jun 2026 restoring "the same terms and conditions that were in place before 15 October 2025", "notably free of charge", until a final decision (https://europa.eu/newsroom/ecpc-failover/pdf/ip-26-1276_en.pdf); Meta's appeal (AP; an annulment action at the General Court was later filed, so "which Meta is appealing" in note g is also correct).
    - Severity: MINOR

18. **body_final.tex line 234 and appendix.tex line 71 (note a): Buy for Me's role**
    - Current: "making Amazon an overlay on others" … "Both deploy elsewhere the kind of agent they restrict at home." Note a: "Amazon’s Buy for Me lists products from other retailers’ sites, so Amazon is an overlay on others rather than the host of one."
    - Proposed: "Buy for Me displays other brands' products in Amazon's app and then buys them on the brands' own sites, so it acts both as an overlay host for others' products and as a proxy on their sites (rule R1); in the second capacity, Amazon, like Meta with Muse, deploys elsewhere the kind of agent it blocks at home."
    - Evidence: SiliconANGLE, 6 Jan 2026 (https://siliconangle.com/2026/01/06/amazons-ai-agents-spark-backlash-retailers-listing-products-without-knowledge/): the agent "will purchase the products on their behalf" and Amazon "pulls product details and pricing information from brands' public websites". At home Amazon blocks proxies (block) but its overlay cell is unclear, not restricted. So "restrict at home" holds only if Buy for Me is treated as a proxy, which is how rule R1 (line 156) treats an agent that drives another site.
    - Severity: MINOR

19. **appendix.tex line 80 (note j) and body_final.tex line 170: X label requirement cited to the wrong source**
    - Current (note j): "and require automated accounts to display an “automated” label and remain connected to a human-run account". Current (body): "and automated accounts must display an “automated” label and remain connected to a human-run account (X Help Center, automated account labels)"
    - Proposed: cite "X Developer Guidelines (docs.x.com/developer-guidelines)" for the requirement, and attribute only the AI reply bot approval to the automation rules.
    - Evidence: the automation rules page (https://help.x.com/en/rules-and-policies/x-automation, "Updated April 2026") contains the AI reply bot approval ("prior written and explicit approval") and the ban on "non-API-based forms of automation", but has no label requirement. The labels help page (https://help.x.com/en/using-x/automated-account-labels) says only that X is "launching a labeling feature that allows automated accounts to identify themselves", which reads as voluntary. The requirement does appear in the Developer Guidelines (https://docs.x.com/developer-guidelines.md; stored copy of 28 Oct 2026): "Enable the 'Automated' profile label" and "your bot must be associated with a human-managed account". The December correction is therefore supported, but by a different document, and its state on 18 Oct 2026 could not be confirmed. The code is unaffected.
    - Severity: MINOR

20. **appendix.tex line 74 (note d) and body_final.tex line 182: FT's licensee is an FT-backed company**
    - Current: "(Bigdata.com, 1 Dec 2025; Digiday, 12 Jan 2026)"
    - Proposed: add "Bigdata.com's operator RavenPack received a strategic investment from FT Ventures in the same announcement (1 Dec 2025)", and consider recording this as an affiliate tie in the own-agent or counterparty note.
    - Evidence: the RavenPack press release of 1 Dec 2025 (https://tools.prnewswire.com/en-us/live/20813/release/20251201EN35550) announces an FT Ventures investment together with the content integration. This bears on Section 5.5, where ownership and counterparty are treated as rival explanations, and on P4. The Digiday statement about FT API access for private LLMs is Digiday's editorial text, not a quote from the FT (https://digiday.com/media/the-net-is-tightening-on-ai-scraping-annotated-qa-with-financial-times-head-of-global-public-policy-and-platform-strategy).
    - Severity: MINOR

21. **body_final.tex line 287 (P5): Instant Checkout "ended"**
    - Current: "after checkout inside the assistant ended"
    - Proposed: "after OpenAI moved Instant Checkout into merchants' apps in March 2026"
    - Evidence: OpenAI spokesperson, 6 Mar 2026: "Instant Checkout is moving to Apps, where purchases can happen more seamlessly" (https://www.digitalcommerce360.com/2026/03/06/openai-shifts-checkout-plans-agentic-commerce-strategy/). Line 172 already says "scaled back", and Walmart's app keeps cart-building inside the conversation.
    - Severity: MINOR

## D. Minor issues: claims beyond what the pilot supports

22. **body_final.tex line 281 (P2) and line 164 (5.2): visibility statements not limited by role**
    - Current: "Platforms admit agents that keep them identifiable as the provider and refuse those that erase them." / "Platforms, on this evidence, admit agents that keep them identifiable as the provider and refuse agents that erase them"
    - Proposed: "Among agents that hold the user in their own interface (overlays and substitutes), platforms admit those that keep them identifiable as the provider and refuse those that erase them."
    - Evidence: proxies keep the platform visible yet are mostly blocked (Table 2, 12 of 14). Same issue as item 5.
    - Severity: MINOR

23. **body_final.tex line 319 (conclusion): ownership**
    - Current: "And ownership, although it matters, does not explain why the same counterparty is admitted in one role and refused in another."
    - Proposed: "And ownership, which varies little across the pilot's platforms, does not by itself account for the cases in which the same counterparty is admitted in one role and refused in another."
    - Evidence: Section 5.5 (line 232) says own agents are "nearly universal" and "Ownership therefore varies little at platform level". Section 5.4 (line 224) says clean contrasts "remain few" and that role "appears to carry information". "Although it matters" asserts an effect the pilot cannot show.
    - Severity: MINOR

24. **body_final.tex line 295 (7.1): causal wording**
    - Current: "the role decides which resource is tuned"; "drawing the line at visibility or, where visibility is lost, at payment (Section 5.7)"
    - Proposed: "the role appears to be associated with which resource is tuned"; "in the pilot, the line appears to fall at visibility or, where visibility is lost, at payment (Section 5.7)"
    - Evidence: Section 4.5 (iii) says no inference is attempted from 20 platforms, and line 311 says "I make no causal claims".
    - Severity: MINOR

25. **body_final.tex line 285 (P4): firm comparison from two cases**
    - Current: "matter more than size as such"
    - Proposed: "may matter more than size as such"
    - Evidence: the refinement rests on two cases (Reddit and Cloudflare). Line 236 says conduct and size "are hard to separate".
    - Severity: MINOR

---

## E. Checked and found accurate (no change needed)

- Amazon's $50bn OpenAI investment: $15bn first and $35bn on conditions (27 Feb 2026). The Form 10-Q filed 31 Jul 2026 shows it fully paid, and OpenAI had not gone public (PYMNTS, https://www.pymnts.com/?p=4026479; MediaPost).
- Forrester blog of 17 Mar 2026 by E. Pfeiffer. It does not describe an Amazon app in ChatGPT.
- Meta Muse launched 8–9 Sep 2026 (TechRepublic; Axios). Amazon's block of Muse on 20 Sep 2026 is as coded.
- Reddit's suits against Perplexity, SerpApi, Oxylabs and AWMProxy, and against Anthropic (June 2025); its licences with Google and OpenAI (eWeek, 24 Oct 2025).
- The Guardian's statement that scraping is "contrary to our terms of service" (InPublishing, 4 Sep 2023). The Guardian's terms s.3 ("data gathering, mining, collection, reading, scraping …", "approved in writing", variation log 17 Oct 2023).
- Booking Holdings names OpenAI, Anthropic, Google and Amazon as partners, and the CFO's "protect customers that are coming direct to us" (PhocusWire, 28 Apr 2026).
- CMA conduct requirement of 3 Jun 2026: opt-out from AI Overviews and fine-tuning, attribution with clear links, nine months to implement. Google began a UK test rollout on 3 Jun 2026, so "phased in from June 2026" is fair.
- Note f, Walmart: the 9 Sep 2026 version captured 16 Oct 2026 has no 16.L; the 26 Oct 2026 version adds 16.L "Authorized Agents" and the Agentic Access Terms (ConductAtlas diff). The Walmart release of 21 Oct 2026 announces the Agent Gateway, spending limits and agent terms.
- Note l: X Developer Agreement of 27 Apr 2026, s.II.A(2) display licence, s.II.C(4) Display Requirements, s.III.A(k) training ban. TikTok US ToS of 15 Jul 2026, s.3.4 ("automated 'bots,' except as approved in writing"), from the NY AG filing. eBay User Agreement clause (wide press coverage, Jan 2026).
- Note m: Meta ads MCP server overview, updated 14 Jul 2026 ("lets you manage Meta ads directly from an AI agent", permission-scoped, no fee stated). Substack's crawl/scrape clause was in force before the coding date (ConductAtlas: first captured 19 Apr 2026, document dated 6 Oct 2026). Etsy's new terms were published 26 Oct 2026, take effect 16 Dec 2026, and add Automated Agents rules (section 6.C "Using Automated Tools").
- Note i: Cloudflare changelog of 1 Jul 2026. From 15 Sep 2026, new domains block Training and Agent bots on pages with ads while Search stays allowed.
- Note j: Reddit Responsible Builder Policy wording ("bots, AI agents, or non-human operated accounts"; "request access and get explicit approval"; "App profile label"). The page carries no date, so the "updated 5 Oct 2026" date could not be confirmed.
- Note k: YouTube help 15509945 ("By default, the third-party training setting is turned off"; the ToS "prohibits … unauthorized downloads and scraping").

## F. Could not verify the state as of 18 Oct 2026

- Booking.com terms "Updated August 25, 2025" (note e). Only the current version (10 Dec 2026, which also contains A15.2/A15.3) and ConductAtlas captures (clause first captured 1 Apr 2026, recaptured 19 Jul 2026) were reachable. They are consistent with the claim but are not the dated text itself.
- The X label requirement on 18 Oct 2026 (item 19). The Developer Guidelines copy is from 28 Oct 2026.
- Cloudflare's verified-bots page as of 18 Oct 2026. The copy I read was modified 12 Nov 2026, but the 1 Jul 2026 change is stated as dated.
- Pages reached only as stored copies dated after the coding date: the WhatsApp pricing page (27 Oct 2026), Everything-PR (updated 22 Oct 2026), and several Help Center pages read in December 2026. Where these pages give their own dates they agree with the claims, but intervening edits cannot be ruled out.
