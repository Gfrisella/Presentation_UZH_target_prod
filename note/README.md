# Internal note: the Nov-4 muon source

`Nov4_target_production_note.tex` — SHiP internal-note layout (as "Optimized Muon Shield with Tuned Return Yoke"), 26 pages.
Written version of the deck in the repository root (`../main.tex`) plus everything needed to reproduce it: settings, seeds,
Slurm jobs, bugs fixed, pool format, comparison methods, and Appendix A (locations, build, commands, script per figure).

Build: `lualatex Nov4_target_production_note.tex` (twice), from this folder. Figures come from `../plots/` (shared with the
deck) and `figs/` (SHiP logo, pT-at-production plot from Zurich_Target_Production/pt_production). In Overleaf, choose this
file as the main document (graphicspath also covers `plots/` and `note/figs/` when compiled from the root).

## Log
- 2026-12-04: note created from the deck (34 pages), the pool README, docs/STATUS excerpt 3-4 Nov, the validation commands,
  Muon_flux_gsimple2026 and Neutrino_flux_gsimple2026 READMEs and the scripts. Pythia 8 settings and seeds checked against
  cpp/tailgen/pythia_mesons.cc. The production commands in A.4 are a reconstruction (validation commands + production
  slice ranges): the exact Eiger cmds/ are only on CSCS.
