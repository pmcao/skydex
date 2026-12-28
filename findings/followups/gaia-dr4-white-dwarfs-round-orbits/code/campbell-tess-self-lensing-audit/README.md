# Campbell-Ephemeris TESS Conjunction Audit of Circular Edge-On Dark White Dwarf Candidates

Companion reproducibility data and verification script for the follow-up on `gaia-dr4-white-dwarfs-round-orbits` (Cao & Mitra 2026, Zenodo v2 `https://doi.org/10.5281/zenodo.25721960`).

- `circular_102_tess_audit.csv`: Matched inferior-conjunction (`SLB_SNR`, `SLB_ppm`) and superior-conjunction (`OCC_SNR`, `OCC_ppm`) TESS `SPOC`, `TESS-SPOC`, and `QLP` measurements across all 102 TESS-covered circular (`e < 0.08`), edge-on (`87 < i < 93 deg`) Gaia DR4 dark white dwarf binary candidates (`8 < P < 350 d`, `M2_lower > 0.50 Msun`, `fluxratio < 0.03`, `G < 13.8`).
- `wd180_edgeon_9_crossmatch.csv`: Cross-match of the 9 edge-on (`87 < i < 93 deg`) overlaps inside the parent entry's 180-star `white_dwarf_partners.csv` table (`8` with TESS coverage).
- `folded_conjunction_curves.csv`: Binned TESS `SPOC` conjunction profiles around Gaia DR4 J2017.5 (`BTJD = 936.875`) Campbell predictions for `SLB6` (`TIC 382044802`), `SLB5` (`CPD-76 472` / `TIC 272090787`), and `TOI-5761` (`TIC 428703516`).
- `verify_audit.py`: Deterministic check of every count and signal-to-noise value reported in the follow-up text.
