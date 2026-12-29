"""Coupled dual-heater TCLab nonlinear ODE digital twin + PI controller."""
from __future__ import annotations

import numpy as np


def simulate_tclab_pi(t_end_s: float = 360.0, sp_c: float = 50.0, kc: float = 8.0, ti_s: float = 90.0) -> dict[str, object]:
    dt = 1.0
    n = int(t_end_s / dt) + 1
    t = np.linspace(0.0, t_end_s, n)
    t1, t2, ta = 23.0, 23.0, 23.0
    t1_h, t2_h, q1_h = [t1], [t2], [0.0]
    e_int = 0.0
    for _ in range(n - 1):
        err = sp_c - t1
        e_int += err * dt
        q1 = float(np.clip(kc * (err + e_int / ti_s), 0.0, 100.0))
        q2 = 0.0
        # Energy balance (m*Cp ~ 4 J/K)
        d1 = (0.04 * (ta - t1) + 0.015 * (t2 - t1) + 0.025 * q1) / 4.0
        d2 = (0.04 * (ta - t2) + 0.015 * (t1 - t2) + 0.025 * q2) / 4.0
        t1 += dt * d1
        t2 += dt * d2
        t1_h.append(t1)
        t2_h.append(t2)
        q1_h.append(q1)
    return {"t_s": t, "T1_C": t1_h, "T2_C": t2_h, "Q1_pct": q1_h, "final_err_C": float(abs(t1 - sp_c)), "IAE": float(np.trapezoid(np.abs(sp_c - np.array(t1_h)), t))}
