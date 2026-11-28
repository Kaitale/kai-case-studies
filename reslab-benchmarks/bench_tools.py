"""Small, independent re-implementations of the exact answers the KAI Reservoir Lab benchmarks use, so the notebook
can check the engine's file without the engine (MIT, © 2026 KAI Water & Energy). NumPy and SciPy only."""
from __future__ import annotations

import math

import numpy as np
from scipy import special

YEAR = 365.25 * 86400.0


def lauwerier(x, t, u, h, rho_c_aquifer, rho_c_water, lam_rock, rho_c_rock):
    """Lauwerier (1955): θ = erfc(β / 2√(t − a)) for t > a; a = x(ρc)_a/((ρc)_w u), β = 2x√(λ_r(ρc)_r)/(h(ρc)_w u)."""
    t = np.asarray(t, float)
    a = x * rho_c_aquifer / (rho_c_water * u)
    beta = 2 * x * math.sqrt(lam_rock * rho_c_rock) / (h * rho_c_water * u)
    dt = np.where(t > a, t - a, np.nan)
    return np.where(t > a, special.erfc(beta / (2 * np.sqrt(dt))), 0.0)


def lauwerier_time(theta, x, u, h, rho_c_aquifer, rho_c_water, lam_rock, rho_c_rock):
    a = x * rho_c_aquifer / (rho_c_water * u)
    beta = 2 * x * math.sqrt(lam_rock * rho_c_rock) / (h * rho_c_water * u)
    return a + (beta / (2 * special.erfcinv(theta))) ** 2


def stehfest_weights(n=14):
    h = n // 2
    v = []
    for k in range(1, n + 1):
        s = sum(j**h * math.factorial(2 * j) / (math.factorial(h - j) * math.factorial(j) * math.factorial(j - 1)
                                               * math.factorial(k - j) * math.factorial(2 * j - k))
                for j in range((k + 1) // 2, min(k, h) + 1))
        v.append((-1) ** (k + h) * s)
    return np.array(v)


def parallel_fractures(x, t, v, b, spacing, lam_rock, rho_c_rock, rho_c_water, n=14):
    """Gringarten, Witherspoon and Ohnishi (1975), with the water's travel time x/v kept as an exact delay:
    θ̄(x, s) = exp(−xs/v) / s · exp(−(x/v)(2λ/(b(ρc)_w)) √(s/κ) tanh(L√(s/κ))), L = spacing/2; Stehfest inversion."""
    t = np.atleast_1d(np.asarray(t, float))
    kappa, L, a = lam_rock / rho_c_rock, spacing / 2, x / v
    c = (x / v) * 2 * lam_rock / (b * rho_c_water)
    w, ln2 = stehfest_weights(n), math.log(2.0)
    out = np.zeros_like(t)
    for i, ti in enumerate(t):
        if ti <= a:
            continue
        s = np.arange(1, n + 1) * ln2 / (ti - a)
        r = np.sqrt(s / kappa)
        out[i] = min(1.0, max(0.0, ln2 / (ti - a) * np.sum(w * np.exp(-c * r * np.tanh(L * r)) / s)))
    return out


def theis(r, t, Q, T, S):
    return Q / (4 * math.pi * T) * special.exp1(np.asarray(r, float) ** 2 * S / (4 * T * t))


def doublet_first_arrival(spacing, h, q, rho_c_aquifer, rho_c_water):
    """Gringarten and Sauty (1975): t = π h L² (ρc)_a / (3 q (ρc)_w)."""
    return math.pi * h * spacing**2 * rho_c_aquifer / (3 * q * rho_c_water)


def doublet_streamline_time(alpha, spacing, h, q, rho_c_aquifer, rho_c_water):
    """Isolated doublet, streamline leaving at angle α: t = π h L² R / q · (1 − α cot α) / sin² α."""
    R = rho_c_aquifer / rho_c_water
    return math.pi * h * spacing**2 * R / q * (1 - alpha / math.tan(alpha)) / math.sin(alpha) ** 2


def richardson(values, ratio, safety=1.25):
    """Richardson extrapolation of the three finest values (coarse → fine) and the grid convergence index."""
    f1, f2, f3 = (float(x) for x in values[-3:])
    e21, e32 = f2 - f1, f3 - f2
    p = math.log(abs(e21 / e32)) / math.log(ratio)
    ext = f3 + e32 / (ratio**p - 1)
    gci = safety * abs(e32 / f3) / (ratio**p - 1)
    return {"order": p, "converged": ext, "error_abs": gci * abs(f3)}
