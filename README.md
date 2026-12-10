# agent-governance-panel

Tools for building a panel dataset on **how digital platforms govern AI agents**.
They collect public policy documents over time, extract machine-readable crawler
rules, surface passages for human coding, and measure inter-coder reliability.

## Research context

AI agents now read, buy, post and answer questions on users' behalf, and they
reach platforms through many routes: browser automation, APIs, crawlers,
in-chat apps and licensing deals. Platforms respond in different ways. Some
block agents, some admit them on conditions, some partner with them, and some
deploy their own. This repository holds the data-collection and coding
infrastructure for a study that records those responses as a panel of
platform × owner × role × half-year, using public, dated documents. The aim is
to describe variation and change over time, not to rank or judge individual
platforms.

## Typology (2×2)

Agents are classified by two questions: on whose behalf the agent acts, and
whose interface holds the user relationship.

|                        | Platform interface        | Agent interface |
|------------------------|---------------------------|-----------------|
| **For a participant**  | **PROXY**: agent operates the platform for a user (browser/computer-use agents, buy-for-me) | **OVERLAY**: the platform's product, checkout or attributed content delivered inside an assistant (in-chat apps, agentic-commerce protocols) |
| **In its own name**    | **SYNTHETIC PARTICIPANT**: AI-driven account, seller, creator or bot on the platform | **SUBSTITUTE**: platform content used to produce output presented as the assistant's own (training/retrieval crawling, AI answers) |

Each cell is coded on:

| Variable | Values |
|---|---|
| `permission` | `block`, `tolerate`, `admit_on_terms`, `open`, `unclear`, `na` |
| `monetisation` | `free`, `paid`, `undisclosed`, `na` (codebook v2) |
| `instrument` | `terms_clause`, `technical_block`, `contract_protocol`, `licence`, `label_demotion`, `litigation`, `none` |
| `own_agent` | `no` or `yes (name)` |
| evidence | `evidence` (one line), `evidence_date`, `source_url` |

The full definitions and decision rules (e.g. overlay versus substitute) are in
the codebook. `agp/schema.py` implements them as a validator.

## Data sources

| Source | Module | What it gives |
|---|---|---|
| **Internet Archive Wayback Machine**: CDX API `https://web.archive.org/cdx/search/cdx` and raw captures `https://web.archive.org/web/<ts>id_/<url>` | `agp/wayback.py` | Dated snapshots of terms, developer terms, AI-policy pages and robots.txt, sampled monthly, quarterly, half-yearly or yearly |
| **Open Terms Archive**: public GitHub repositories `OpenTermsArchive/<collection>-versions` and `-declarations` (via `api.github.com` and `raw.githubusercontent.com`), plus a collection's own API if it has one | `agp/ota.py` | Every recorded version of a service's terms as cleaned Markdown, with the date OTA recorded it |
| **robots.txt** (from Wayback snapshots, or any local file) | `agp/robots.py` | Per-agent Allow/Disallow rules for ~30 AI crawlers and agents (GPTBot, ChatGPT-User, OAI-SearchBot, ClaudeBot, Claude-User, anthropic-ai, PerplexityBot, Perplexity-User, Google-Extended, Googlebot, Applebot-Extended, Meta-ExternalAgent, CCBot, Bytespider, Amazonbot, …), plus `Content-Signal` lines |

The platforms and URLs tracked are listed in [`platforms.yaml`](platforms.yaml):
20 pilot platforms (marketplaces, social, media and two context cases).
URLs marked `verify: true` have not been checked yet. Confirm them before a
collection run.

## Ethics and politeness

- **Public documents only.** The tools fetch published terms, policies and
  robots.txt files. They do not log in, collect user content or process
  personal data.
- **Archive first.** Historical documents come from the Internet Archive and
  Open Terms Archive, not from repeated crawling of the platforms themselves.
- **Polite crawling.** All requests go through one client (`agp/http.py`). It
  sends an identifying User-Agent with a project URL, waits a minimum interval
  per host (2 s by default for the archive), backs off exponentially on errors
  and honours `Retry-After`. It caches every successful response on disk, so a
  re-run does not download the same data again.
- **The archive's robots.txt is respected.** Before requesting from
  `web.archive.org`, the client reads that host's robots.txt and refuses any
  disallowed path.
- **Rate limits.** The GitHub API allows 60 unauthenticated requests per hour.
  Set `GITHUB_TOKEN` to raise this limit. The token is only sent to
  `api.github.com`.
- **Failure is graceful.** If a source is unreachable or a document is
  missing, the run records an error row and continues.

## Quickstart

```bash
git clone https://github.com/NikitOS94/agent-governance-panel
cd agent-governance-panel
python -m venv .venv && source .venv/bin/activate
pip install -e ".[test]"
pytest                      # offline: the network is mocked
```

Collect data:

```bash
# what would be fetched (no network)
python -m agp.collect --platform reddit --dry-run

# half-yearly snapshots since 2024 of every tracked document, plus OTA versions
python -m agp.collect --platform reddit --since 2024-01-01 --freq 6M

# robots.txt only, all platforms, monthly
python -m agp.collect --platform all --since 2023-01-01 --freq 1M --doc-types robots --no-ota
```

Work with single files:

```bash
python -m agp.robots path/to/robots.txt --platform amazon --date 2026-10-01
python -m agp.diff old.html new.html -o changes.csv
```

Code and check reliability:

```bash
python -m agp.schema template --since 2024H1 --until 2026H2 -o sheet.csv   # empty panel sheet
python -m agp.schema validate sheet.csv                                    # panel mode
python -m agp.schema validate pilot.csv --pilot                            # single-date pilot

python -m agp.reliability coder1.csv coder2.csv --var permission
python -m agp.reliability coder1.csv coder2.csv --var permission monetisation instrument --show-disagreements
```

## Outputs

`python -m agp.collect` writes to `data/<platform>/`:

| File | Content |
|---|---|
| `wayback/<url-slug>/<timestamp>.txt` | Raw snapshot text |
| `wayback_manifest.csv` | One row per sampled snapshot: period, timestamp, digest, Wayback URL, local path, error |
| `robots_summary.csv` | One row per platform × date × agent: operator, purpose, match (`explicit`/`wildcard`/`none`), scope (`full_block`, `block_with_exceptions`, `partial_block`, `allowed`, `no_rules`), counts, crawl-delay, content signal |
| `robots_rules.csv` | One row per platform × date × agent × rule (`allow`/`disallow`, path) |
| `ota/<Service>/<Terms type>/<date>_<sha>.md`, `ota_manifest.csv` | Open Terms Archive versions |
| `flagged_changes.csv` | Version-to-version changes (and baseline passages) that mention AI, agents, bots, automation, scraping or crawling. Includes old/new text, a word-level inline diff, the matched keywords and empty columns (`role`, `permission`, `monetisation`, `instrument`, `coder`, `coder_note`) for human coding |

`coding_template.csv` is an empty sheet for the pilot: 20 platforms × 4 roles
for 2026H2. `examples/` contains a small coded example and two synthetic coder
sheets for trying the reliability CLI.

## Reliability

`agp/reliability.py` implements Krippendorff's alpha from scratch, using the
coincidence-matrix formulation. It supports nominal, ordinal and interval
metrics and allows missing values and any number of coders. The module also
reports pairwise percent agreement and a confusion table. The test suite checks
the implementation against the worked examples in Krippendorff (2011):
α = 0.743 (nominal), 0.815 (ordinal) and 0.849 (interval) for the 4-coder,
12-unit data with missing values, and α = 0.095 for the binary 2-coder example.

The ordinal alpha for `permission` uses the order
`block < admit_on_terms < tolerate < open` and treats `unclear` and `na` as
missing. That order is an analytic choice: report it, and report nominal alpha
as well.

Sheets are aligned on `platform`, `role` and (when present) `period`. Platform
display names such as "Meta (Facebook/Instagram/WhatsApp)" or "The Guardian"
are mapped to the ids in `platforms.yaml`. Role and value spellings such as
"admit on terms" and "n.a." are normalised.

## Repository layout

```
agp/            package (http, config, wayback, ota, robots, diff, schema, reliability, collect)
tests/          offline pytest suite with fixtures
examples/       example coded sheet and synthetic coder sheets
data/pilot_2026/ pilot data: codebooks, coding passes, adjudicated, verified and revised data
platforms.yaml  platforms and URLs tracked
coding_template.csv
```

## Limitations

- Wayback coverage is uneven, and a capture may be a redirect, a login wall or
  a regional variant. `robots_summary.csv` flags robots.txt captures that
  are actually HTML (`html_not_robots`).
- robots.txt states a preference; it does not show what crawlers actually do.
  Bot blocking at the network level (e.g. CDN rules) is not visible in these
  data and needs other evidence.
- The keyword filter is a recall aid for human coders. It is not a classifier,
  and every flagged passage needs a human decision.

## Citation

Please cite the working paper and, for the code and data, this repository (`CITATION.cff` gives both):

> Zhuchkov, N. (2026). Seats and interfaces: a typology of AI agent roles and how
> digital platforms govern them. Evidence from a pilot of 20 platforms. SSRN Working
> Paper 7767958 (revised December 2026). https://doi.org/10.2139/ssrn.7767958

> Zhuchkov, N. (2026). *agent-governance-panel: data collection and coding tools
> for a panel of platform governance of AI agents* (Version 0.3.0) [Computer
> software]. https://github.com/NikitOS94/agent-governance-panel

Archived at Zenodo (all versions: https://doi.org/10.5281/zenodo.25072563; release v0.2.0: https://doi.org/10.5281/zenodo.25072564).

Krippendorff, K. (2011). *Computing Krippendorff's Alpha-Reliability*.
Annenberg School for Communication, University of Pennsylvania.
https://repository.upenn.edu/asc_papers/43

## License

MIT. See [LICENSE](LICENSE).

## Pilot data (October 2026)

`data/pilot_2026/` holds the pilot that motivates the project: 20 platforms × 4 roles.

- `codebook_v1.md` and `codebook_v2.md`: the codebook used for coding, and the revision made after adjudication (minimum search protocol, monetisation values, instrument precedence, rule for "prior written permission" clauses).
- `coder1.csv`, `coder2.csv`: two blind coding passes under codebook v1, made by two different large language models in separate sessions.
- `consensus_adjudicated.csv`: the data after adjudication; every disagreement was resolved against the cited sources (reasons in `note`).
- `consensus.csv`: the final data after a source check of every coded cell (October 2026); changes and reasons are listed in `verification_log.md`.

### Agreement between the two passes

Agreement is reported as a check on the stability of the coding procedure, not as agreement between independent coders (both passes followed the same written procedure).

| Variable | Raw agreement | Krippendorff's α |
|---|---|---|
| `permission` | 70% | 0.62 nominal; 0.91 ordinal (coded cells only, order block < admit_on_terms < tolerate < open) |
| `monetisation` | 62.5% | 0.22 nominal |
| `instrument` | 65% | 0.53 nominal |

The passes disagreed on at least one variable in 45 of the 80 cells, giving 82 variable-level disagreements. On adjudication, 59 were codebook gaps (codebook v1 did not settle the case), 16 were missed evidence (one pass had not found a source the other had) and 7 were differences of interpretation. The codebook was revised to v2 accordingly (minimum search protocol, monetisation values, instrument precedence, rule for "prior written permission" clauses). Reproduce with:

```
python -m agp.reliability data/pilot_2026/coder1.csv data/pilot_2026/coder2.csv --var permission monetisation instrument
```

### Headline counts (proxy role)

- 17 of the 20 platforms run their own agent in the proxy role (both versions).
- October 2026 (`consensus.csv`): 9 platforms block outside proxy agents, and all 9 run their own.
- December 2026 revision (`revision_2026_12/consensus_revised_2026-12.csv`): 13 platforms block outside proxy agents, and 12 of the 13 run their own.

### December 2026 revision

`revision_2026_12/` accompanies version 2 of the working paper. It holds the revised data (16 cells recoded, archived copies of the main primary documents), codebook version 2.1, two blind coding passes by LLM agents with their reliability results (permission: 66.7% and 83.3% agreement; nominal α 0.53 and 0.77), a panel of five blind LLM persona coders on the remaining 32 cells (permission: nominal α 0.53 among the personas, 75% agreement between their majority and the data), bootstrap intervals for the version 1 passes, three sensitivity checks, the link and claim audits, the figures and a log of every change. See its README.

The main study will add an independent human second coder, and full coding of the larger panel will begin only once Krippendorff's α reaches at least 0.70.
