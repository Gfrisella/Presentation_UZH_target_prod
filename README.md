# Nov-4 muon source presentation

Beamer deck (bt layout, LuaLaTeX: `latexmk main.tex`) explaining how the Nov-4 target production (muon source of the veto
optimisation) and the Nov-9 neutrino production were made, with comparisons. 28 pages.

## Contents
- chain (box-and-arrow diagrams): beam -> Pythia 8.223 -> Geant4 11.2 FTFP_BERT cascade -> forced decays -> pool; Pythia 6 charm/beauty cascade; Nov-9 neutrinos vs FairShip GSimple 2026
- Pythia 8 settings, Pythia 6 PoorE791 tune, importance sampling, method potential (analog-equivalent p.o.t.)
- multiplicity: muon parents and processes, spectra, charm/beauty hadrons per proton
- validation (forced = unforced 1.003), Nov-4 vs 2018 506 M (1.06 at p > 25 GeV), fate after the shield
- neutrinos: Zurich Nov-9 vs GSimple 2026 (nu_mu 0.98-1.02, nu_e 0.76-0.85, nu_tau 0.52)

## Data (read only, nothing re-generated)
- `make_hists.py nov4`: /disk/lhcb_data/sqasim/nov4_pool/train_000..002.h5 (3 spills, averaged) -> data/nov4.npz
- `make_hists.py ref`: reference-2018-fairship-506M/reference_2018.h5 (weights x 0.8 -> per 4e13) -> data/ref2018.npz
- `make_hists.py had`: nov4_raw/tail/{charmc,beautyc}_had_*.npz -> data/had.npz
- `make_nu_plots.py`: Study_on_Veto_System/Neutrino_flux_gsimple2026/compare_hists.npz (9 Nov comparison)
- `make_plots.py`, `make_eff_plot.py` -> plots/; numbers in data/numbers.json
- production facts: /disk/lhcb_data/sqasim/nov4_pool/README.md, veto docs/STATUS.md (3-4 Nov), docs/neutrinos_2026.md, docs/target_talk

## Notes
- E > 10 GeV is applied at production: 2.56e10 of the 4.69e10 muons/spill are still above 10 GeV at the target exit (spectra show p > 10 GeV at exit).
- 2018 GSimple neutrino flux (aiuliano flux_gsimple_2018_1GeV_withcharm) not compared: not available locally.

## History
- 2026-12-02: deck created (draft in scratchpad, copied here on request).
- 2026-12-02: S. R. Qasim added as co-author (speaker underlined = G. Frisella); slide 3 rebuilt as "How the production was organised" (Eiger/slices/rows/chunks sketch + explanations + one-chunk-one-spill example box); glossary slide added then removed on request. 28 pages.
- 2026-12-02 (later): focus = the production only (user): shield/veto slide removed, veto-use wording replaced; new slide "CPU time per production type" (make_cpu_plot.py: per-slice times of the farm validation run /disk/lhcb_data/sqasim/tpc_validation/log, scaled to production size: MB 9.9 ms/p 8.2e3 core-h, onia 0.12 ms 1.6e3, charm 59 ms 490, beauty 62 ms 170; total 1.05e4 vs ~1.3e4 booked on Eiger); rows column in the normalisation table (2.62e9 rows, n_eff ~3e8). Slide-3 diagram kept as approved (still says "used to optimise the veto" in the train box).
- 2026-12-02 (later): everything after the production removed (user: stay on the production): chunks, train/hidden, one-chunk-one-spill (slide 3 diagram now ends at "the sample", example box = what a weight means, random-seed bullet added); one-proton diagram ends at "output"; n_eff plot and analog-equivalent plot relabelled for the whole sample.
- 2026-12-02 (later): new slide 3 "Production strategy: four samples instead of one" (equivalent protons: charm 6.2 hadrons per forced proton vs 6.1e-3 real -> 3e10; beauty 3.6 vs 5.3e-7 -> 7e13; onia 5e10 filtered); charm/beauty hadron cut corrected to E > 10 GeV (was written 20); Geant4 slide map replaced by the full pz vs pT map without cuts (make_pzpt.py -> data/pzpt.npz, make_pzpt_plot.py); time line on the CPU slide.
- 2026-12-02 (later): slide 9 gets the 2026 target station in x-z to scale (make_target_sketch.py, dimensions from tailtransport.cc build_fairship = FairShip target_config.yaml commit 5987c9d) next to the muon spot map.
- 2026-12-02 (later): slide 12 map without any axis limits (make_pzpt_full.py -> data/pzpt_full.npz, all rows: pz 0.004-387, pT 0-45 GeV); correlated split copies noted on slide 13 and as open point (no parent ID in the merged sample, raw files purged ~4 Dec); summary E>10 GeV wording fixed (at production).

## 2 Dec 2026 — air gap removed from slide 9
- make_target_sketch.py: dotted "air" region and the z = −0.45 cm line removed; x axis now ends at the Cu box (−0.2075 m + 5 cm); green arrow "muons recorded behind the target station".
- main.tex slide 9 bullet: no z value, "(green arrow), the input of the muon-shield simulation".
- The simulated geometry did contain 20.3 cm of air (Cu box end −0.2075 → plane −0.0045); effect ~1e-7 of the muon weight. Logged as D21 in veto ISSUES.txt (nov4-source worktree).

## 2 Dec 2026 — page 16 sum, page 17 pz–pT per component
- Page 16 process-code plot summed to 99.15 %: code 8 (0.85 %) was missing from GEN in make_plots.py. In the pool, gen 8 = min.-bias muons with parent φ only (66 % of all φ muons; the rest are gen 2). It is not set anywhere in the local tailtransport.cc, so the label "φ → μμ (min. bias)" is empirical. Added an assert that every code is labelled; the bullet now lists 3.6 % γ→μμ and 0.85 % φ→μμ.
- New make_pzpt_comp.py (train_000..002 → data/pzpt_comp.npz, pz geomspace(1e-3,400,91) × pT linspace(0,46,93) per component) and make_pzpt_comp_plot.py (rebinned 3×4 → plots/pzpt_comp.pdf: 4 component maps + dominant-component map).
- Page 17: spectra at 0.60 width with the bullets on the right, 5-panel map below. Dominance: min. bias 107 bins (99.9 % of the rate), quarkonia 17 bins (pT 2–6, pz > 5), charm 5 bins (pz 10–45, pT 2–4), beauty 0.

## 2 Dec 2026 — section 2 = settings of each production
- Section 2 renamed "Settings of each production" (outline updated): beam and target (all) → NEW overview table "The four productions side by side" (first collision, tune, what is kept, Geant4 cascade, weight, splitting, roulette, sample, muons/spill, ratio to 2018) → Pythia 8 settings (min. bias and quarkonia; added quarkonia filter row) → the three charm/beauty slides moved here from section 4 (cascade diagram, Pythia 6 settings, charm hadrons per proton as the check of those settings).
- Section 4 now = parents + spectra only. Backup before reorder: main.tex.bak_reorder. Deck 30 pages.
- "How one proton is simulated" moved from section 1 (old page 7) to just after "Beam spot and target" (now page 9, eyebrow "2 · Settings · one proton").

## 2 Dec 2026 — target zoom, flow diagram, backups
- Target sketch: geometry checked against build_fairship (plates, gaps, R, Ta 1.5 mm, steel 12.5–19.2 cm, vessel, Cu box all match); added a zoom panel on the front plates (Ta faces, He gaps were sub-pixel in the full view). Backup: make_target_sketch.py.bak.
- Page 10: the side-by-side settings table moved to the backup; replaced by a flow diagram p on target → Pythia 8.223 (min. bias / quarkonia) or Pythia 6.4.28 (charm / beauty) → kept particles → Geant4 → muons at the exit → normalised sample. Backup main.tex.bak_diagram.
- "Forced = unforced" closure slide moved to the backup (after the settings table). Deck 31 pages.

## 2 Dec 2026 — like-for-like 2018 validation
- New slide 23 "Same target, same software: the chain reproduces the 2018 sample": headline 1.016 (exact 2018 setup + 2018 weighting) and the step table 1.016 → 1.29 (our physics: Dalitz + cascade η/η′) → ≈1.26 (Geant4 11.2) → ≈1.00 expected (FairShip target ×0.795, measured vs ECN3 MoW, not the 2018 61 cm W) vs Nov-4 measured 1.06. Numbers from veto docs/STATUS.md (2018 comparison / 2018 match / farm validation entries).
- Slides 24–25 retitled "what changed since 2018" (not like for like); outline item 5 updated. Backup main.tex.bak_l4l. Deck 32 pages.

## 2 Dec 2026 — step-4 plot on the like-for-like slide
- make_target_ratio.py (→ data/target_ratio.npz, plots/target_ratio.pdf): farm validation runs tpc_validation/tail mbF (FairShip) vs mbM (ECN3 MoW), 1.28e6 Pythia 8.223 events each, p at production, 25–400 GeV.
- FOUND: the "0.795, π 0.74, K 0.67" in STATUS.md mixes cuts: 0.795 = total with p > 10 GeV at the exit; π/K 0.74/0.67 = all muons. Same definition as steps 1–3 (p_prod > 25 GeV): total 0.868 ± 0.008, π 0.737, K 0.681, η/ω 0.987, γ 1.17 ± 0.09.
- Slide 23 rebuilt: table on top (step 4 ×0.87, expected ≈1.10 vs Nov-4 1.06), plot below; backup closure table row corrected to 0.868 (p_prod > 25). STATUS.md itself not edited.

## 2 Dec 2026 — FairShip 2026 on the same target (slide 24)
- New slide 24 "Nov-4 vs FairShip Mbias2026 on the same target": plots/fs2026_vs_nov4_prod.pdf from /disk/gfs_lhcb/gfrise/Study_on_Veto_System/Muon_flux_gsimple2026 (README there): Mbias2026 ecut1GeV_dimuonboost1_2609 (no boost), 9.76e8 PoT verified from the event ids, production momentum, vs Nov-4 min. bias + onia. Total 1.07–1.09; π 1.16, K 1.09, prompt VM 1.01, γ 1.11, onia 0.91.
- Not usable and not shown: GSimple muon file and boosted samples (no boost weight stored); 26.09 post-target plane (flagged by the producers). Outline item 5 updated. Backup main.tex.bak_fs2026. Deck 33 pages.

## 2 Dec 2026 — slide 9 diagram fix
- The "prompt muons" arrow wrongly entered "EM sources". Now: final state box = "prompt mesons kept for the decay step"; arrow "prompt mesons" → prompt decays (boxes swapped: EM sources middle, prompt decays right); new arrow "muons of the Pythia event (γγ→μμ, Drell–Yan, W/Z)" → muon box along the bottom. As in pythia_mesons.cc complete mode. Backup main.tex.bak_p9.
- Slides 10 and 11 swapped: Pythia 8 settings now page 10, generator flow diagram page 11. Backup main.tex.bak_swap.
- "Why this method: CPU time and sample size" (old page 18) moved to the backup (last page). Outline item 3 text checked. Backup main.tex.bak_bk18.
- Slide 23: last bullet expanded into two (why not the boosted samples: dimuon boost ×100, weight 1 stored; why production momentum: 26.09 post-target plane flagged); plot 0.80 width.
- Slide 22 (like-for-like 2018 step table + target_ratio plot) removed on request; section 5 now starts with "Nov-4 vs FairShip Mbias2026". The 2018 slide bullet now states the factors itself (target ×0.87, Dalitz ×1.29, 2018-setup reproduction 1.016). Outline item 5 updated. Backup main.tex.bak_rm22. Deck 32 pages.
- Slide 22: the two "why" bullets removed; first bullet states the comparison uses the MCTracks; plot back to 0.92 width. Backup main.tex.bak_s22.

- 2026-12-02: "Transverse momentum and parents vs 2018" (cmp_pt_grp) moved to backup (eyebrow "Backup · 2018 comparison"). New slide 23 "Transverse momentum and parents vs FairShip 2026" (plots/fs2026_pt_grp.pdf, from Muon_flux_gsimple2026/plot_pt_grp_boost1.py): MCTracks no-boost vs Nov-4 MB+onia, p > 25, charm excluded. 33 pages. Backup main.tex.bak_pt26.
- 2026-12-03: slides 22–23 relabelled like for like (hist_parents_proc.py, all 50 FS files + Nov-4 pool): new group "inside cascade interactions" (FS procID 23 ↔ Nov-4 gen 7). p > 25: π 1.05, K 1.03, η ω ρ φ η′ (p-p) 0.97, inside-interaction 1.86 (1.5 → 3.6 with p), γ 1.11, onia 0.91, total 1.09 unchanged. Backup main.tex.bak_relabel.
- 2026-12-03: two backup slides added at the end (34–35): "The Nov-4 fast simulation: pros and cons" (two mathboxes, green/red) and "Nov-4 vs FairShip 2026: main differences" (table, FairShip column from master commit 2eca759 + Mbias2026 files). 35 pages. Backup main.tex.bak_proscons.
- 2026-12-03: Summary slide replaced by "The Nov-4 fast simulation: pros, cons and open points" (page 29): pros with CPU time (7–10 ms/proton, 1.05e4 core-h, 11 h on 95 nodes; analog same stats > 250 GeV ≳ 4e8 core-h, estimate = 2.2e13 p.o.t. × 8 × our cost per proton), cons, open-points box at the bottom (×1.86 in-interaction muons added). Backup pros/cons slide removed (moved). 34 pages. Backup main.tex.bak_summary.
- 2026-12-03: deck pushed to GitHub Gfrisella/Presentation_UZH_target_prod (main) for Overleaf; .gitignore drops backups and LaTeX build files. Overleaf: latexmkrc forces LuaLaTeX.
- 2026-12-03: slide 23 left panel = pT AT PRODUCTION on both sides (Nov-4 from the 3 Nov farm validation run, pcx/pcy; ~/work_dir/Nov4_Target_Production/pt_production/nov4val_pt.npz), pool exit pT dashed; ratio with error bars; bullets updated. Backup main.tex.bak_ptprod.
- 2026-12-04: internal note `note/Nov4_target_production_note.tex` (SHiP-INT layout as the Muon Shield note, 26 pages): everything in the deck plus the reproduction details (settings checked in the source, seeds, Slurm job ids, bugs, pool format, comparison methods, commands, script per figure). See note/README.md.
- 2026-12-04: note: annual-report facility figure + TikZ sketch in the introduction; Zurich_Target_Production repo quoted in the authorship.
- 2026-12-04: note: general itemize reverted, lists kept only in 2.1/2.2 (see note/README.md).
- 2026-12-04: note: beam smearing 0.8 vs 1.6 cm flagged, 34 GeV footnote (see note/README.md). Deck slides still say 0.8 cm without the warning.
- 2026-12-04: note: Section 3.5 (bugs) removed.
- 2026-12-04: note: personal paths removed; weight windows + comparison scripts added to the Zurich_Target_Production repo (see note/README.md).
- 2026-12-07: new slide 28 "Without the cascade: minimum bias only": neutrino comparison with GSimple Mbias part (wgt 1) vs Zurich nuMB hf==0 (make_nu_mb_hists.py -> data/nu_mb.npz; make_nu_plots.py -> plots/nu_cmp_mb.pdf). Ratios nu_mu 0.99, nubar_mu 1.01, nu_e 0.78, nubar_e 0.69. Deck 35 pages.
- 2026-12-07: note Appendix B "The minimum-bias nu_e difference: a hypothesis to be checked" (Zurich parents: K_S 22/27 %, hyperons 2/7 % of nu_e/nubar_e; Geant4 lacks K_S and hyperon semileptonic channels -> predicts 0.75/0.66 vs measured 0.78/0.69; list of checks). Pointer from Sec. 8 and a new open point. Backup .bak_nue. 34 pages.
