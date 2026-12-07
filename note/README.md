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
- 2026-12-04: introduction: Fig. 1 = BDF/SHiP Annual Report 2026 Fig. 2 (facility, proton target; figs/AR2026_fig2_BDF_SHiP_integration.png, extracted from ~/work_dir/SHiP_Annual_Report_2026.pdf p. 9 — the report has no dedicated target drawing), Fig. 2 = TikZ sketch (layout + muon sources inside the target). Repository github.com/Gfrisella/Zurich_Target_Production quoted under the authors and in "Authorship of the work". 27 pages.
- 2026-12-04: \clearpage before every section; 2.1 components as itemize with sub-items (backup .bak_itemize). 32 pages.
- 2026-12-04: whole note rewritten in itemize form (intro, conventions, authorship, 2.1–2.3, settings, bugs, Geant4, importance sampling, pool, products, validation, FairShip 2026, neutrinos); backups .bak_itemize22, .bak_itemize_all. 34 pages.
- 2026-12-04: whole-note itemize reverted on request ("too much"): back to .bak_itemize_all = prose, with \clearpage per section and lists only in 2.1 (components) and 2.2 (seeds, Slurm jobs). Reverted version saved as .bak_itemize_too_much. 32 pages.
- 2026-12-04: note: beam bullet (Sec. 3) rewritten in plain words and flagged: production used sigma 0.8 cm, expected beam 1.6 cm; new first Limitation (post-hoc fix = extra 1.39 cm Gaussian shift); footnote explaining the 34 GeV charm-cascade threshold (FairShip makeCascade.py pbeaml); A.4 comment updated. Backup .bak_beam. 32 pages.
- 2026-12-04: Section 3.5 "Bugs found and fixed before the final sample" removed on request; its three cross-references (seeds, pool-build jobs, Check:event row) reworded without it. Backup .bak_sec35. 32 pages.
- 2026-12-04: all personal directories removed from the note (farm /disk/..., CSCS scratch, user EOS dirs): code and small files now point to Gfrisella/Zurich_Target_Production (new: production_code/weight_windows/ + bin/make_weight_window.py, fairship2026_comparison/, neutrino_comparison/), large data sets = "UZH farm, available from the authors", commands use <placeholders>. Weight-window paragraph now gives the rule (w_min = F sum w^2/sum w, >= 1000 muons). Backup .bak_paths. 32 pages.
- 2026-12-07: note Appendix B "The minimum-bias nu_e difference: a hypothesis to be checked" (Zurich parents: K_S 22/27 %, hyperons 2/7 % of nu_e/nubar_e; Geant4 lacks K_S and hyperon semileptonic channels -> predicts 0.75/0.66 vs measured 0.78/0.69; list of checks). Pointer from Sec. 8 and a new open point. Backup .bak_nue. 34 pages.
- 2026-12-07: sample renamed Zurich Target Production Sample (ZTPS) everywhere (title, abstract, text, tables, sketch); kept "Nov-4" only for the deck title (citation + intro) and one "called Nov-4 in earlier presentations"; Nov-9 neutrinos unchanged; file names unchanged (Overleaf main file). Added: pool bullets "Threshold" (10 GeV at production, 45 % of weight below 10 GeV at exit vs 0.6 % in 2018 -> compare with p>10 at exit) and "Use in place of the 2018 sample" (same plane/frame/columns, x1.25 for 5e13); Limitations: per-muon-only smearing correction (no event id) and the missing beam angle (~0.4 mrad dilution sweep, can be added per muon with the exit position as proxy). No shield-transport results (kept general). Backup .bak_ztps. 34 pages.
- 2026-12-07: Appendix B renamed 'decay channels missing in Geant4': Geant4 sources read at tags 10.1.3/11.2.0/11.3.0/11.4.0 (G4KaonZeroShort, G4Lambda, G4SigmaMinus, G4XiMinus: no semileptonic channels; G4KaonZeroLong complete), Pythia 8.317 ParticleData has them all; FairShip keeps ctau>1 mm stable in Pythia and sends only J/psi to the external decayer (gconfig/g4config.in). Hypothesis -> established mechanism; remaining: GSimple parents + recount. Fix suggested (setExtDecayerSelection). Sec. 8 and open point updated. Backup .bak_g4check. 34 pages.
