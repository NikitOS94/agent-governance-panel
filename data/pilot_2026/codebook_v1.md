# Codebook: platform governance of AI agents (pilot, v1, 18 Oct 2026)

Unit (pilot): platform × role, coded on the state as of 18 October 2026 (most recent dated evidence wins; note the date).

## Roles (2×2)

Dimension A, on whose behalf the agent acts:
- FOR A PARTICIPANT: the agent acts for an existing buyer, user or seller.
- OWN NAME: the agent acts in its own name; no platform participant is its principal.

Dimension B, whose interface holds the user relationship:
- PLATFORM: the user stays in the platform's interface (the agent operates the platform's site/app/API on the user's behalf, or holds an account on it).
- AGENT: the user stays in the agent's interface (assistant, answer engine, chat app); the platform is reached only as a supplier.

| | Platform interface | Agent interface |
|---|---|---|
| For a participant | PROXY | OVERLAY |
| Own name | SYNTHETIC PARTICIPANT | SUBSTITUTE |

- PROXY: browser/computer-use agents and assistants that browse, buy, post or book on the platform for a user (Perplexity Comet, Meta Muse, ChatGPT agent, Google agentic browsing, platform-owned shopping assistants used on the platform).
- OVERLAY: the platform's product, checkout, playback or attributed content is delivered inside an agent's interface (apps inside ChatGPT/Gemini/Claude, in-chat checkout, agentic commerce protocols such as ACP/UCP, news content shown with attribution and link back under a deal).
- SYNTHETIC PARTICIPANT: an AI-driven account, creator, seller, character or bot acting in its own name on the platform (AI-generated tracks/channels/listings, AI characters, labelled bots).
- SUBSTITUTE: an AI system uses the platform's content to produce output presented as its own, so the user need not visit (training and retrieval crawling, AI answers/Overviews, scraping).

### Decision rule: overlay versus substitute
- OVERLAY if the platform remains identifiable to the user as the provider inside the agent's interface (branded app, checkout, playback, or content shown with attribution and a link back).
- SUBSTITUTE if the output is presented as the assistant's own (model training, unattributed synthesis, answers without link back), or the arrangement concerns crawling/training access.
- A single contract is coded ONCE, in the cell matching its publicly described primary use. If an announcement explicitly covers both training access and attributed display, code SUBSTITUTE for the training/crawl terms and OVERLAY for the display terms only when the display terms are separately described; otherwise code by primary use and note the overlap.

## Variables per cell

1. PERMISSION: block | tolerate (no specific rule; allowed in practice) | admit_on_terms (allowed subject to rules: labels, verification, approval, limits) | open (protocol, partnership, explicit invitation) | unclear (evidence insufficient) | na (no agent of this role present or plausible)
2. MONETISATION: free | paid | na
3. INSTRUMENT (main one): terms_clause | technical_block (robots.txt, bot blocking, detection) | contract_protocol | licence | label_demotion (labels, demotion, demonetisation) | litigation | none
4. OWN_AGENT: yes (name) | no — does the platform (or its parent) deploy its own agent in this role?
5. EVIDENCE: one line, source, date, URL. Prefer primary sources (terms, policies, official posts, court documents) over press.

## Rules
- Code the platform's own stance towards third-party agents; record the platform's own agents only in OWN_AGENT.
- If evidence conflicts, take the most recent dated primary source and note the conflict.
- Do not code from inference. When in doubt between two values, choose the less permissive one only if a written rule supports it; otherwise code unclear.
- na is for empty cells (no such agent exists or is relevant); unclear is for missing evidence.
