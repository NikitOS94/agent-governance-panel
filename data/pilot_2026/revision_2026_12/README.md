# December 2026 revision of the pilot data

This folder accompanies version 2 of the working paper *Seats and interfaces: a typology of AI agent roles and how digital platforms govern them. Evidence from a pilot of 20 platforms* (SSRN 7767958, revised December 2026). Codes describe the state on the coding date, 18 October 2026.

| File or folder | Content |
|---|---|
| `consensus_revised_2026-12.csv` | Revised data, 20 platforms × 4 roles. Sixteen cells are recoded relative to `../consensus.csv` (nine after source checks and the blind passes, seven after the persona panel); reasons are in `note` (marked `REVISED`). `archive_url` gives an Internet Archive copy for 36 of the 66 cells with a determinate code. |
| `consensus_revised_2026-12.before_blind.csv`, `...before_round2.csv`, `...before_panel.csv` | The data as they stood before each blind pass and before the persona panel, used as the reference for the agreement statistics. |
| `archive_snapshots_2026-12.csv` | Archived snapshots of the main primary documents. |
| `REVISION_LOG_2026-12.md` | Every change made in the revision, by iteration. |
| `blind_agent_pass/` | Codebook version 2.1, its clarifications and the open points for version 2.2; two blind coding passes by LLM agents (24 cells each, codebook versions 2 and 2.1) with their logs and reliability results; the proposals from the targeted search of unclear cells. The passes were made by AI agents, not human coders. |
| `persona_panel/` | A panel of five blind LLM persona coders (one model, five professional stances) on the 32 cells the blind passes had not covered: kit, completed sheets and logs, analysis script and results, the reference codes released after coding. LLM personas, not human coders. |
| `alpha_bootstrap.py`, `alpha_bootstrap_results.csv` | Bootstrap 95% intervals for Krippendorff's alpha of the two version 1 passes. |
| `blind_agent_reliability.py` | Agreement and alpha for a blind sheet against the reference data. |
| `sensitivity.py`, `sensitivity_results.csv` | The three sensitivity checks of Section 5.7 (attribution-blind roles, general clauses tolerated, primary-sourced cells only). |
| `evidence_check.py`, `evidence_check_results.txt` | Classifies each cell's source as primary or secondary. |
| `audit_2026-12-11/` | Link and claim audits (all reference URLs and cited factual sentences) and the final reviews of language, references and platform-level claims. |
| `figures/` | Figures 1 and 2 and the script that draws them. |

Reproduce, from this folder, with the package installed (`pip install -e .` at the repository root):

```bash
python sensitivity.py consensus_revised_2026-12.csv
python evidence_check.py consensus_revised_2026-12.csv
python alpha_bootstrap.py ../coder1.csv ../coder2.csv
python blind_agent_reliability.py blind_agent_pass/round2/coder4_sheet_completed.csv consensus_revised_2026-12.before_round2.csv consensus_revised_2026-12.csv
cd persona_panel && python analyse_panel.py && cd ..
cd figures && python make_figs.py ../consensus_revised_2026-12.csv
```

Independent human coding of the full table is still needed; the blind passes and the persona panel test how well the codebook transfers, not inter-human reliability.
