# Codebook v2.1: clarifications prompted by the blind agent pass (10 Dec 2026)

Four permission disagreements between the blind agent pass and the pilot data came from rules that admit two readings. Proposed wording for version 2.1:

1. **P2, open versus admit_on_terms.** An affirmative invitation (protocol, connector, published endpoint) that attaches conditions specific to agents (identification, buyer authorisation, registration, eligibility) is `admit_on_terms`. Code `open` only when the invitation carries no conditions beyond the platform's general terms. (Shopify proxy.)
2. **U3 versus P4/P5, devolved programmes.** When the platform runs a list or application route through which third parties can be admitted, but admission in each case depends on a participant's opt-in (creator, merchant, writer), code the platform default (U3) and record the programme as `devolved=programme` in the note; check A of the paper treats such cells as admitted. (YouTube substitute.)
3. **P3 reach for synthetic participants.** A general automation clause supports `block` for the synthetic-participant role only if its text covers the automated operation of an account or the automated posting of content (e.g. "LLM-driven bots", "automated accounts"). Clauses on auto-responders or background processes do not reach AI-written content posted by a human. (Substack synthetic participant; eBay synthetic participant recoded to block under this reading.)
4. **R4 versus purpose-built connectors, overlay.** Where both general developer display terms and a purpose-built connector for AI assistants exist, code the cell on the connector (the more specific arrangement) and record the display terms in the note. (TikTok overlay.)

Also flagged by the agent: I1 versus I2 for approval-based API access. Approval or quota inside click-through terms is `terms_clause`; approval through a bilateral or listed programme is `contract_protocol`.
