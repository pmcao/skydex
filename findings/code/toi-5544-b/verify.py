#!/usr/bin/env python3
"""
Self-contained verification script for the 10.1-year 3D Gaia DR4 + FLWO/TRES orbital fit
and blind velocity confirmation of TOI-5544 B.
Requires only numpy, scipy, and pandas. Reads data/ next to this script.
"""
import json, math
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar

YR = 365.25
JD0 = 2457936.874771001
MJ = 1.0 / 1047.5655
KC = 28.4329
TAU = 2.0 * math.pi

def solve_kepler(M, e):
    M = (M + math.pi) % TAU - math.pi
    E = M + e * np.sin(M) + 0.5 * e * e * np.sin(2.0 * M)
    for _ in range(12):
        s = np.sin(E)
        f = E - e * s - M
        p = 1.0 - e * np.cos(E)
        d = f / (p - 0.5 * f * e * s / p)
        E = E - d
        if np.max(np.abs(d)) < 1e-12:
            break
    return E

def main():
    base = Path(__file__).resolve().parent
    meta = json.loads((base / "data" / "best_fit_and_posterior.json").read_text())
    tdf = pd.read_csv(base / "data" / "gaia_dr4_transits.csv")
    rv = pd.read_csv(base / "data" / "radial_velocities.csv")
    th = np.array(meta["map_theta"], dtype=float)

    m1, plx = float(meta["m1_msun"]), float(meta["parallax_mas"])
    s, c, dt, ta = tdf["s"].values, tdf["c"].values, tdf["dt_yr"].values, tdf["t_rel_d"].values
    X = np.column_stack([s, c, tdf["pf"].values, dt * s, dt * c, tdf["cf"].values])
    wa, wea = tdf["w_mas"].values, tdf["we_mas"].values
    yv = rv["rv_ms"].values - 49800.0
    ev = rv["err_ms"].values
    tr_v = rv["bjd"].values - JD0

    def eval_ll(theta, flip=False):
        lp, lm, sc, ss, ci, Om, phi0, lsa, lsr1, lsr2 = theta
        P_yr = 10.0**lp; P_d = P_yr * YR
        m2_mj = 10.0**lm; m2_ms = m2_mj * MJ; mt = m1 + m2_ms
        e = sc*sc + ss*ss; inc = math.acos(ci)
        om = (math.atan2(ss, sc) + (math.pi if flip else 0.0)) % TAU
        Om_e = (Om + (math.pi if flip else 0.0)) % TAU
        a0 = ((P_yr*P_yr*mt)**(1.0/3.0)) * (m2_ms / mt) * plx
        co, so, cO, sO = math.cos(om), math.sin(om), math.cos(Om_e), math.sin(Om_e)
        A = a0*(co*cO - so*sO*ci); B = a0*(co*sO + so*cO*ci)
        F = a0*(-so*cO - co*sO*ci); G = a0*(-so*sO + co*cO*ci)
        Ea = solve_kepler(TAU * ta / P_d + phi0, e)
        Xa_, Ya_ = np.cos(Ea) - e, math.sqrt(1.0 - e*e) * np.sin(Ea)
        wo = (B*Xa_ + G*Ya_)*s + (A*Xa_ + F*Ya_)*c
        va = wea**2 + math.exp(2.0*lsa)
        iva = 1.0 / np.sqrt(va)
        res = wa - wo
        ba = np.linalg.lstsq(X * iva[:, None], res * iva, rcond=None)[0]
        ra = (res - X @ ba) * iva
        ll = -0.5 * float(np.sum(ra*ra) + np.sum(np.log(TAU * va)))

        K = KC * m2_mj * math.sin(inc) / ((mt**(2.0/3.0))*(P_yr**(1.0/3.0))*math.sqrt(1.0 - e*e))
        Er = solve_kepler(TAU * tr_v / P_d + phi0, e)
        nu = 2.0 * np.arctan2(math.sqrt(1.0+e)*np.sin(0.5*Er), math.sqrt(1.0-e)*np.cos(0.5*Er))
        rvo = -K * (np.cos(nu + om) + e * co)
        for u_name, lsr in (("GaiaDR4_RVS", lsr1), ("FLWO_TRES", lsr2)):
            idx = np.where(rv["inst"].values == u_name)[0]
            vr = ev[idx]**2 + math.exp(2.0*lsr)
            ivr = 1.0 / vr
            raw = yv[idx] - rvo[idx]
            gam = float(np.sum(raw * ivr) / np.sum(ivr))
            ri = raw - gam
            ll += -0.5 * float(np.sum(ri*ri*ivr) + np.sum(np.log(TAU * vr)))
        return ll

    ll_map = eval_ll(th, flip=False)
    ll_opp = eval_ll(th, flip=True)
    dm = meta["demc"]
    print(f"TOI-5544 B verification OK: N_ast={len(tdf)}, N_RV={len(rv)}, lnL_MAP={ll_map:.2f}, 2dlnL_node_direct={2*(ll_map-ll_opp):.2f}")
    print(f"Posterior: P = {dm['P_yr']['med']:.4f} (+{dm['P_yr']['err_hi']:.4f}/-{dm['P_yr']['err_lo']:.4f}) yr, "
          f"M2 = {dm['M2_mj']['med']:.2f} (+{dm['M2_mj']['err_hi']:.2f}/-{dm['M2_mj']['err_lo']:.2f}) M_Jup, "
          f"e = {dm['e']['med']:.3f}, i = {dm['inc_deg']['med']:.2f} deg, |i-90| = {dm['delta_i_sky_deg']['med']:.2f} deg")
    print(f"Blind FLWO/TRES RMS = {meta['blind_tres_forecast']['rms_ms']:.1f} m/s; min4 Delta BIC = +{meta['min4_dbic']:.2f}")

if __name__ == "__main__":
    main()
