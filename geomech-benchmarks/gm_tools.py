"""Exact answers for the KAI-GeoEnergy geomechanics benchmarks, NumPy and SciPy only (MIT, © 2026 KAI Water & Energy).
Independent of the KAI engine: written from the cited papers to recompute what the notebook asserts."""
import math

import numpy as np
from scipy.optimize import brentq


def terzaghi_p(z, t, H, cv, terms=400):
    return sum(2 / M * math.sin(M * z / H) * math.exp(-M * M * cv * t / H ** 2)
               for M in ((2 * m + 1) * math.pi / 2 for m in range(terms)))


def terzaghi_U(t, H, cv, terms=400):
    return 1 - sum(2 / M ** 2 * math.exp(-M * M * cv * t / H ** 2) for M in ((2 * m + 1) * math.pi / 2 for m in range(terms)))


def mandel_p0(t_star, nu, nu_u=0.5, terms=200):
    """p/p0 at the centre of Mandel's sample (Cheng and Detournay 1988), t* = c t / a²."""
    k = (1 - nu) / (nu_u - nu)
    roots = [brentq(lambda a: math.sin(a) - k * a * math.cos(a), i * math.pi + (1e-6 if i == 0 else 1e-12), i * math.pi + math.pi / 2 - 1e-12)
             for i in range(terms)]
    return 2 * sum(math.sin(a) / (a - math.sin(a) * math.cos(a)) * (1 - math.cos(a)) * math.exp(-a * a * t_star) for a in roots)


def geertsma_axis(R, D, h, dp, E, nu, biot=1.0):
    cm = biot * (1 + nu) * (1 - 2 * nu) / (E * (1 - nu))
    lo, hi = D - h / 2, D + h / 2
    return 2 * cm * (1 - nu) * dp * ((hi - lo) - (math.hypot(R, hi) - math.hypot(R, lo)))


def cylinder(r_over_a, E, nu, alpha, dT):
    """σrr, σθθ (tension +) around a cooled cylinder in plane strain (Timoshenko and Goodier)."""
    S = E * alpha * dT / (2 * (1 - nu))
    if r_over_a <= 1:
        return -S, -S
    return -S / r_over_a ** 2, S / r_over_a ** 2


def mcgarr_mw(volume_m3, G=3e10):
    """McGarr (2014): M0 = G ΔV; log10 M0 = 9.05 + 1.5 M."""
    return (math.log10(G * volume_m3) - 9.05) / 1.5


def mohr_coulomb(principal, cohesion, friction, tensile):
    """Shear margin c·cos φ + σm'·sin φ − τmax and tensile margin σ3' + T0 from three principal effective stresses
    (compression +, MPa), φ = atan μ."""
    s1, s3 = max(principal), min(principal)
    phi = math.atan(friction)
    return cohesion * math.cos(phi) + 0.5 * (s1 + s3) * math.sin(phi) - 0.5 * (s1 - s3), s3 + tensile


def caprock_principal(sv, sH, sh, pp, theta_deg, d_rr, d_tt, d_zz, d_rz):
    """Principal effective stresses of the caprock tensor at angle θ from SHmax, by eigenvalues (NumPy)."""
    c, s = math.cos(math.radians(theta_deg)), math.sin(math.radians(theta_deg))
    T = np.array([[sH * c * c + sh * s * s - pp + d_rr, (sh - sH) * s * c, d_rz],
                  [(sh - sH) * s * c, sH * s * s + sh * c * c - pp + d_tt, 0.0],
                  [d_rz, 0.0, sv - pp + d_zz]])
    return list(np.linalg.eigvalsh(T))


def kirchhoff_1d(x_over_l, gamma_alpha, p_in, p_out):
    """Steady 1-D pressure with k = k0·exp(γα(p − p_out)) (exact, Kirchhoff transform)."""
    E = math.exp(gamma_alpha * (p_in - p_out))
    return p_out + math.log(E + x_over_l * (1 - E)) / gamma_alpha
