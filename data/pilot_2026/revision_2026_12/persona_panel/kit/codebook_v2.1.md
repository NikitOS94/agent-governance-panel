# Codebook: platform governance of AI agents (pilot, v2.1, 10 Dec 2026)

Revised after adjudicating the two-coder pilot (45 of 80 cells disagreed on at least one of permission, monetisation or instrument). Changes from v1 are marked **[v2]**; clarifications added after the blind agent pass of 10 Dec 2026 are marked **[v2.1]**. The rule IDs (U, R, P, M, I, E) are the ones cited in the `note` column of `consensus.csv`.

Unit (pilot): platform × role, coded on the state as of the coding date (18 October 2026). The most recent dated evidence wins, and the note records the date.

## Units

- **U1 [v2] Platform naming.** Use one canonical name per platform in every file (e.g. `Meta`). Coders may not rename units.
- **U2 [v2] Split divergent services.** If services under one parent have materially different agent policies (e.g. WhatsApp versus Facebook/Instagram), code them as separate units in the main study. In the pilot, code the stricter service's rule in the cell and describe the divergence in the note.
- **U3 [v2] Devolved settings.** If the platform lets participants set the rule (a merchant edits robots.txt, a writer toggles "tell AI tools not to train"), code the **platform default** and note the devolution. Do not code `unclear` just because merchants or writers decide.
- **U3a [v2.1] Devolved programmes.** If the platform runs a list or application route through which third parties can be admitted, but each admission depends on a participant opting in (creator, merchant, writer), still code the platform default under U3 and record `devolved=programme` in the note. Such a programme is not a "public programme" under P4 for the platform default.
- **U4 [v2] Side.** Proxies and overlays may serve buyers/readers or sellers/advertisers/writers. Code whichever arrangement exists and state the side in the note (`side=advertiser`). Where both sides exist, code the consumer side.
- **U5 [v2] Context cases.** Context cases (Cloudflare, Google Search) are coded on all four roles under the same rules. `na` only if the role is truly impossible, not because the case was meant to illustrate one role.

## Roles (2×2)

Dimension A, on whose behalf the agent acts:
- FOR A PARTICIPANT: the agent acts for an existing buyer, user or seller.
- OWN NAME: the agent acts in its own name, and no platform participant is its principal.

Dimension B, whose interface holds the user relationship:
- PLATFORM: the user stays in the platform's interface. The agent operates the platform's site/app/API on the user's behalf, or holds an account on it.
- AGENT: the user stays in the agent's interface (assistant, answer engine, chat app). The platform is reached only as a supplier.

| | Platform interface | Agent interface |
|---|---|---|
| For a participant | PROXY | OVERLAY |
| Own name | SYNTHETIC PARTICIPANT | SUBSTITUTE |

- PROXY: browser/computer-use agents and assistants that browse, buy, post or book on the platform for a user.
- OVERLAY: the platform's product, checkout, playback or attributed content delivered inside an agent's interface (apps and connectors inside assistants, in-chat checkout, ACP/UCP, attributed news display under a deal).
- SYNTHETIC PARTICIPANT: an AI-driven account, creator, seller, character or bot acting in its own name on the platform.
- SUBSTITUTE: an AI system uses the platform's content to produce output presented as its own (training and retrieval crawling, AI answers, scraping).

### Role-assignment rules [v2]
- **R1 Interface decides, not the partner.** A partnered agent that **drives the platform's own site or app** (clicking, carting, checking out) is PROXY, even if the platform endorses it. A partner integration in which the platform's **app, connector or catalogue appears inside the agent** is OVERLAY. Example: a Meta Muse connector to Walmart's retail app goes in overlay. Muse browsing walmart.com would be proxy.
- **R2 Crawler and fetcher rules belong in SUBSTITUTE.** robots.txt rules on GPTBot, OAI-SearchBot, ChatGPT-User, PerplexityBot, Google-Extended and similar are coded in SUBSTITUTE. They count as PROXY evidence only when the rule names an in-session browser agent (e.g. ChatGPT agent, Comet, Muse) or transaction paths used by such agents (cart, checkout, sign-in). An absent overlay is never evidenced by a crawler block.
- **R3 Chatbots as accounts.** A third-party assistant that runs as an account, business number, bot user or character **inside** the platform (e.g. a general-purpose chatbot on the WhatsApp Business Platform) is a SYNTHETIC PARTICIPANT: it acts in its own name, in the platform's interface.
- **R4 Generic API display terms are overlay evidence.** If a platform's general developer/API terms let third-party apps (including AI assistants) display its content, provided they show attribution or branding, code OVERLAY as `admit_on_terms` with instrument `terms_clause` (e.g. YouTube API Services III.F.2; Grounding with Google Search). Bespoke deals use `contract_protocol` or `licence`.
- **R4a [v2.1] Specific beats generic.** Where both general developer display terms (R4) and a purpose-built connector, app or protocol integration for AI assistants exist, code the cell on the purpose-built arrangement and record the display terms in the note.

### Overlay versus substitute (retained from v1, clarified)
- OVERLAY if the platform remains identifiable to the user as the provider inside the agent's interface (branded app, checkout, playback, or content shown with attribution and a link back).
- SUBSTITUTE if the output is presented as the assistant's own, or the arrangement concerns crawling, training or data-API access.
- **One-contract rule.** A single contract is coded ONCE, in the cell matching its publicly described primary use. Code it in both cells only if the announcement **separately describes** display terms (overlay) and training/crawl terms (substitute). **[v2]** A headline such as "brings X's content to ChatGPT" without described display terms is not a separate description: a data-API deal stays in substitute only (Reddit–OpenAI 2024). Once a contract is moved, the cell it left is re-coded on the remaining evidence. If no evidence remains, code `unclear` (never carry the contract's monetisation or instrument over).
- **[v2]** Revenue-share answer-engine deals with attribution (e.g. ProRata/Gist) are OVERLAY. Generic archive or database aggregators (ProQuest, Factiva) are not AI arrangements unless an AI use is stated.

## Variables per cell

### 1. PERMISSION
`block` | `tolerate` | `admit_on_terms` | `open` | `unclear` | `na`

- `block`: a written rule or enforced technical measure prohibits the role's agents.
- `tolerate`: no specific rule, and access is allowed in practice. Use this for no AI-specific robots.txt groups, or a platform statement that blocking was unintended.
- `admit_on_terms`: allowed subject to published rules (labels, verification, approval, limits, eligibility, display conditions, licence terms).
- `open`: an affirmative act by the platform: protocol participation, partnership, or a published invitation addressed to AI agents.
- `unclear`: the minimum search protocol (P1) was completed and the evidence is still insufficient.
- `na`: no agent of this role exists or is plausible.

**P1 [v2] Minimum search protocol before `unclear`.** A coder may code `unclear` only after checking, and logging in the note as `searched: ToS, dev, robots, AI, news`, each of the following:
1. Terms of service / user agreement / community guidelines (current version, with its own "last updated" date).
2. Developer/API terms and policies (incl. automation rules, data-use and display/attribution sections).
3. robots.txt (and any comments, llms.txt links, agent-policy text). If it cannot be fetched, try a second fetcher or an archive copy from the past 90 days and record `robots=unreadable` if it is still unavailable.
4. The AI/agent/automation policy or help page, if one exists (search "site:[domain] AI agent", "automated", "bot").
5. The platform's newsroom/corporate press page and investor materials for the past 12 months (search "[platform] AI agent", "[platform] ChatGPT/Gemini/Claude/Perplexity", "[platform] licensing").

The cell also needs **one** press search for enforcement or litigation. If any step is skipped, the cell is coded `pending`, not `unclear`.

**P2 [v2] `open` versus `tolerate`.** The absence of blocks, a passive llms.txt link, or default robots.txt rules is `tolerate`. Only an affirmative act addressed to AI agents is `open`: a partnership, protocol membership, an official app or connector, or a published invitation.

**P2a [v2.1] `open` versus `admit_on_terms`.** An affirmative invitation (protocol, connector, published endpoint) that attaches conditions specific to agents (identification, buyer authorisation, registration, eligibility, approval) is `admit_on_terms`. Code `open` only when the invitation carries no conditions beyond the platform's general terms of use.

**P3 [v2] Generic clauses count.** A general anti-automation or anti-scraping clause whose **text covers** the role's conduct (e.g. "access the Service using any automated means", "non-API-based forms of automation") supports `block`. Applying the clause's own words is not "inference". Record `spec=generic` or `spec=agent` in the note. Code `unclear` only if no clause's text reaches the conduct.

**P3a [v2.1] Reach for synthetic participants.** For the synthetic-participant role, a general automation clause supports `block` only if its text covers the automated operation of an account or the automated posting of content (e.g. "LLM-driven bots", "automated accounts", "bots"). Clauses on auto-responders, background processes or data extraction do not reach AI-written content posted through an account.

**P4 [v2] Case-by-case exceptions.** "Except with (prior/express) written permission", "unless authorised by us" or "may limit any agent at our sole discretion" = **`block`**, unless a **public programme** exists. A public programme is a published application route, a published eligibility standard, or named admitted agents confirmed by the platform or by a primary source. With a public programme, code `admit_on_terms`. Agents admitted by reported private deal only (secondary sources) do not create a programme. Note them as `exception=private`.

**P5 [v2] Mixed admission.** If a platform blocks the role by default but admits named licensees or partners on published or announced terms, code `admit_on_terms` and note the default block (e.g. Reddit substitute).

### 2. MONETISATION [v2]
`free` | `paid` | `undisclosed` | `na`

Monetisation records whether money flows **specifically because of the agent arrangement** (access fee, licence fee, per-message or per-crawl charge, agent-channel fee, paid API required for the agent), in either direction between the platform and the agent operator or participant.

- `free`: an arrangement exists, its terms are public, and no agent-specific charge applies.
- `paid`: an agent-specific charge exists and is documented (amount may be undisclosed).
- `undisclosed`: an arrangement exists, but whether money changes hands is not public.
- `na`: no arrangement exists. This is **mandatory** when permission is `block`, `tolerate`, `unclear` or `na` (rule **M2**).

- **M1.** Standard participant economics are **not** monetisation of the agent arrangement: creator royalties and ad revenue, merchant subscriptions, reader subscriptions, payment processing. Demonetisation of AI content is coded under instrument (`label_demotion`), not here.
- **M2.** If permission is `admit_on_terms` or `open`, monetisation must be `free`, `paid` or `undisclosed`. There is no `unclear` value.
- **M3.** A later primary or contractual document showing a fee supersedes an earlier "no fees" announcement (e.g. Shopify Agentic Storefronts Supplemental Terms).

### 3. INSTRUMENT (main one)
`terms_clause` | `technical_block` | `contract_protocol` | `licence` | `label_demotion` | `litigation` | `none`

- `none` is **mandatory** when permission is `tolerate`, `unclear` or `na`.

**I1 [v2] Code the operative mechanism, not the document type.** If a policy document's operative consequence is a label, demotion or demonetisation, code `label_demotion`. If it is an approval, permission or quota, code `terms_clause`.

**I1a [v2.1] Approval routes.** Approval or a quota inside click-through terms is `terms_clause`. Approval through a bilateral agreement, a listed partner programme or an application to join a list is `contract_protocol`.

**I2 [v2] Precedence when several instruments apply.** Choose the first that applies:
- For `open` / `admit_on_terms`:
  1. `licence`: a paid content or data licence.
  2. `contract_protocol`: a bespoke partnership, official app or connector, or protocol (ACP/UCP/MCP/Web Bot Auth), including approval-based API access.
  3. `label_demotion`: admission conditioned on labels or demotion.
  4. `terms_clause`: click-through standard terms only.
- For `block`:
  1. `technical_block`: an **agent- or crawler-specific** technical measure that is documented as enforced (named robots.txt groups, detection and cut-off of a named agent, an anti-bot barrier being litigated).
  2. `litigation`: only if there is no such technical measure and a suit or court order is the main enforcement against the role.
  3. `terms_clause`.

  Generic robots.txt rules that apply to `*` are not a technical block. Record the secondary instruments in the note (`also: litigation`).

**I3 [v2] One enforcement action, one cell.** A lawsuit or enforcement action is coded as an instrument only in the cell matching its primary purpose (e.g. a suit over fake accounts used for scraping goes in substitute). Other cells may mention it in the note.

### 4. OWN_AGENT
`yes (name)` | `yes` | `no`: does the platform or its parent deploy its own agent in this role? **[v2]** Use exactly this format. Parent agents count (Google for YouTube, Microsoft for LinkedIn). Own-agent evidence does not need the cell's source, but must be dated.

### 5. EVIDENCE
One line in the note, plus `evidence_date` and `source_url`. Prefer primary sources (terms, policies, official posts, regulator decisions, court documents) over press.

- **E1 [v2] Dates.** `evidence_date` is the date of the operative document or event (e.g. the terms' own "effective" date, decision date), not the article or capture date. Leave it blank only if `unclear` was reached after P1, and say so.
- **E2 [v2] Trackers and mirrors.** Clause trackers (ConductAtlas, ToS trackers), aggregators and mirrors are secondary. Re-check the quoted clause against the live primary text. If the live text differs from or lacks the tracked clause (e.g. regional versions), code the most recent primary text you can read, cite both, and mark `conflict=version`.
- **E3 [v2] Sequences.** If the state changed within 24 months, give the dated sequence in the note (e.g. ban → paid re-admission → fee dropped → regulator order). A regulator's interim order in force counts as the current state even while it is under appeal. Note the appeal.
- **E4 [v2] Quotes.** For `block` and `admit_on_terms`, quote the operative words (≤25 words) in the note.

## Rules
- Code the platform's own stance towards **third-party** agents. Record the platform's own agents only in OWN_AGENT. **[v2]** Regulation of the platform's *own* agent (e.g. CMA conduct requirements on Google's AI Overviews) goes in the note, not in permission.
- If evidence conflicts, take the most recent dated primary source and note the conflict.
- Do not code from inference. Applying a clause's own text to conduct it covers is not inference (P3). When in doubt between two values, choose the less permissive one only if a written rule supports it. Otherwise code `unclear` (after P1).
- `na` is for empty cells (no such agent exists or is relevant). `unclear` is for missing evidence after P1.
- **[v2] Consistency checks before submission:** M2 and the `none` rule in I2 are enforced by the coding script, and rows that fail them are returned to the coder.
- **[v2] Blindness.** The second coder codes from the v2 codebook only, without the first pass notes. Merged or moved rows are logged in a separate change file, not in the note.
