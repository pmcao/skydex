---
parent: gaia-dr4-white-dwarfs-round-orbits
id: campbell-tess-self-lensing-audit
title: "Folding TESS on Gaia DR4 Campbell angles recovers SLB5 and TOI-5761 among the 180 candidates and finds no other circular self-lensing pulse"
kind: follow-up
author: "Phuong M. Cao (@pmcao), Ayan Mitra"
date: '2026-12-28'
summary: "Both edge-on benchmark white dwarfs in the 180-star list scored zero flags in the parent TESS eclipse count (+866 ppm lensing; 0.24% dips). Folding 102 circular edge-on Gaia DR4 dark WDs on Campbell angles recovers 3/3 benchmarks and 0 new >6 sigma pulses."
images:
  figure: findings/followups/gaia-dr4-white-dwarfs-round-orbits/assets/campbell-tess-self-lensing-audit/figure.webp
  figure_caption: "(a) Superior- versus inferior-conjunction SNR across 102 TESS-covered circular edge-on Gaia DR4 dark white dwarf candidates. (b) Folded TESS SPOC conjunction light curves of SLB6 (TIC 382044802). (c) Folded TESS SPOC profiles of parent-list overlaps SLB5 (CPD-76 472, +866 ppm self-lensing pulse) and TOI-5761 (scaled by 0.35x, -2380 ppm hot-WD occultation), both unflagged in eclipse_count_tess.csv."
evidence:
  - label: "All-sky edge-on circular sample"
    value: "147 Gaia DR4 dark WD candidates (87 < i < 93 deg, e < 0.08, 8 < P < 350 d, M2_lo > 0.50 Msun, fluxratio < 0.03, G < 13.8); 102 have TESS SPOC, TESS-SPOC, or QLP conjunction data"
  - label: "Overlap with parent tables"
    value: "16 in orbits_round.csv, 15 in eclipse_count_tess.csv, and 9 in white_dwarf_partners.csv (8 with TESS coverage)"
  - label: "SLB5 (Gaia DR4 5213080743808714112 / CPD-76 472)"
    value: "In white_dwarf_partners.csv (P = 79.57 d, i = 89.92 deg), flagged = 0 in eclipse_count_tess.csv; Campbell fold recovers +8.7 sigma (+866 ppm) pulse and -2.8 sigma (-279 ppm) occultation within 2 h"
  - label: "TOI-5761 (Gaia DR4 548058859427458688)"
    value: "In white_dwarf_partners.csv (P = 19.55 d, i = 89.73 deg), flagged = 0 in eclipse_count_tess.csv; Campbell fold recovers -10.3 sigma (-2436 ppm) transit and -13.5 sigma (-2380 ppm) hot-WD occultation"
  - label: "SLB6 positive control (Gaia DR4 4763604543604790272)"
    value: "P = 21.71 d, i = 90.91 deg, M2 = 1.01 Msun (above parent 0.8 Msun ceiling): +8.8 sigma (+192 ppm, 9 cycles) pulse and -5.5 sigma (-127 ppm) occultation"
  - label: "Remaining 99 TESS-covered systems (incl. 6 other WD180 stars)"
    value: "0 additional >6 sigma clean circular self-lensing pulses (TIC 441408749 at +12.1 sigma is a spotted rotator failing out-of-conjunction checks)"
reproduce:
  command: python3 -B findings/followups/gaia-dr4-white-dwarfs-round-orbits/code/campbell-tess-self-lensing-audit/verify_audit.py
  data_inputs: Bundled 102-star TESS conjunction audit CSV, 9-star WD180 cross-match CSV, and binned SPOC conjunction profiles (standard library only). Full catalog archived at Zenodo doi:10.5281/zenodo.25721960.
  files:
    - path: findings/followups/gaia-dr4-white-dwarfs-round-orbits/code/campbell-tess-self-lensing-audit/README.md
      label: Data provenance and column descriptions
    - path: findings/followups/gaia-dr4-white-dwarfs-round-orbits/code/campbell-tess-self-lensing-audit/verify_audit.py
      label: Reproducibility script verifying all reported counts and SNRs
    - path: findings/followups/gaia-dr4-white-dwarfs-round-orbits/code/campbell-tess-self-lensing-audit/circular_102_tess_audit.csv
      label: TESS conjunction audit of 102 circular edge-on Gaia DR4 dark WD candidates
    - path: findings/followups/gaia-dr4-white-dwarfs-round-orbits/code/campbell-tess-self-lensing-audit/wd180_edgeon_9_crossmatch.csv
      label: Cross-match of the 9 edge-on stars in white_dwarf_partners.csv
    - path: findings/followups/gaia-dr4-white-dwarfs-round-orbits/code/campbell-tess-self-lensing-audit/folded_conjunction_curves.csv
      label: Folded TESS SPOC conjunction profiles for SLB6, SLB5, and TOI-5761
---

## Why the Blind Eclipse Count Missed Round-Orbit White Dwarfs

The parent entry found that roughly half of unseen $0.45$ to $0.80\,M_\odot$ companions on round ($e < 0.05$, $16$ to $100$\,d) orbits emit no detectable optical light, yet its automated TESS eclipse count returned a round-to-stretched ratio of $0.97 \pm 0.17$. White dwarf companions escape deep stellar-eclipse detectors for two physical reasons: at short periods a compact white dwarf ($R pprox 0.01\,R_\odot$) blocks at most $0.1\%$ to $0.25\%$ of a solar-type star, and beyond $P pprox 20$\,d gravitational lensing reverses the inferior-conjunction transit into a $150$ to $1000$\,ppm brightening ([Agol 2002](https://doi.org/10.1086/342822)).

## Campbell-Angle TESS Conjunction Audit

Gaia DR4 `nss_two_body_orbit` gives Campbell inclination $i$, argument of periastron $\omega$, and periastron time $T_p$ at epoch J2017.5 (`BTJD = 936.875`), fixing inferior-conjunction (white dwarf in front) and superior-conjunction (white dwarf behind) times without a blind period search. Across all 147 circular ($e < 0.08$), edge-on ($87^\circ < i < 93^\circ$) Gaia DR4 dark white dwarf candidates ($8 < P < 350$\,d, $M_{2,\mathrm{lo}} > 0.50\,M_\odot$, `fluxratio < 0.03`, $G < 13.8$), public TESS `SPOC`, `TESS-SPOC`, and `QLP` light curves cover conjunctions for 102 binaries ([Cao & Mitra 2026](https://doi.org/10.5281/zenodo.25721960)).

Cross-matching against the parent tables yields 16 stars in `orbits_round.csv`, 15 in `eclipse_count_tess.csv`, and nine in `white_dwarf_partners.csv` (`WD180`, eight with TESS coverage). Both known edge-on white dwarf conjunction systems inside `WD180` recorded `flagged = 0` and `eclipse_by_eye = 0` in `eclipse_count_tess.csv`, and both are recovered within $2$\,h of the Gaia DR4 Campbell prediction:

1. **SLB5 (`Gaia DR4 5213080743808714112` / `CPD-76 472` / `TIC 272090787`, $P = 79.57$\,d, $i = 89.92^\circ$):** $+8.7\sigma$ ($+866$\,ppm across two cycles) self-lensing pulse at inferior conjunction and $-2.8\sigma$ ($-279$\,ppm) occultation at superior conjunction.
2. **TOI-5761 (`Gaia DR4 548058859427458688` / `TIC 428703516`, $P = 19.55$\,d, $i = 89.73^\circ$):** $-10.3\sigma$ ($-2436$\,ppm across four cycles) inferior-conjunction transit and $-13.5\sigma$ ($-2380$\,ppm) superior-conjunction hot-white-dwarf occultation, where geometric blocking across the $0.79\,R_\odot$ K dwarf exceeds lensing magnification at $19.55$\,d.

Together with positive control **SLB6** (`Gaia DR4 4763604543604790272` / `TIC 382044802`, $P = 21.71$\,d, $M_2 = 1.01\,M_\odot$: $+8.8\sigma$, $+192$\,ppm pulse; $-5.5\sigma$, $-127$\,ppm occultation), Campbell folding recovers $3/3$ benchmark white dwarf conjunction binaries. Across the remaining five null `WD180` overlaps ($-4.0\sigma$ to $+3.0\sigma$), spotted rotator `TIC 441408749` (rejected by out-of-conjunction wave checks), and all 99 non-benchmark TESS-covered edge-on circular systems, we find zero additional $> 6\sigma$ clean circular self-lensing pulses.
