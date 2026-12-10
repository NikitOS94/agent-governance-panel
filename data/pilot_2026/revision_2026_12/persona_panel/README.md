# Persona panel (11 December 2026)

Five blind coders, each an instance of the same large language model instructed to code from a different professional stance (see `personas.md`), coded the 32 platform x role cells that the two earlier blind passes had not covered. They are LLM persona coders, not human coders.

- `kit/`: what each coder received (instructions, codebook v2.1 and clarifications, empty sheet).
- `out/P1` to `out/P5`: completed sheets and search logs (round 1 and round 2; a shared search budget cut round 1 short, so incomplete cells were finished one coder at a time in round 2).
- `analyse_panel.py`, `panel_results.csv`: Krippendorff's alpha among the personas, each persona and the majority code against the data as they stood before the panel, with bootstrap intervals.
- `reference_before_panel_E.csv`: the reference codes for the 32 cells before the panel (released after coding).
- `panel_disagreements.csv`: per-cell permission codes of each persona, the majority and the reference.

Seven cells were recoded after the documents behind the majority's codes were checked; see `../REVISION_LOG_2026-12.md`, section 13.
