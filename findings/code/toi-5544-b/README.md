# TOI-5544 B Reproduction Package

Self-contained data and verification code for the three-dimensional Gaia DR4 + FLWO/TRES orbit and dynamical mass measurement of the misaligned dark brown dwarf companion TOI-5544 B.

## Contents
- `verify.py`: Reproduces the joint log-likelihood, ascending-node break, blind FLWO/TRES residual RMS, and posterior summary using only `numpy`, `scipy`, and `pandas`.
- `data/gaia_dr4_transits.csv`: 50 clean Gaia DR4 `EpochAstrometryGoldenSample` transit-averaged along-scan observations.
- `data/gaia_dr4_ccd.csv`: 440 individual clean CCD-level along-scan observations.
- `data/radial_velocities.csv`: 11 timestamped Gaia DR4 `RvsEpochParametersSingle` velocities (2015-2020) and 4 public ExoFOP FLWO 1.5 m TRES velocities (2017-2024).
- `data/best_fit_and_posterior.json`: Four-chain DE-MC posterior quantiles, Gelman-Rubin R-hat diagnostics, 4-null Delta BIC margins, 440-CCD MAP cross-check, and LOTO bounds.

## Usage
```bash
python findings/code/toi-5544-b/verify.py
```
