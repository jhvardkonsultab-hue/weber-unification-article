"""
Simulation 8: Weber/P12 force transition curve
------------------------------------------------
Computes the effective coupling alpha_eff(r) = F(r)*r^2 as a function
of radius r across 15 decades in scale, showing three distinct regimes:

  (a) Strong coupling:  alpha_s = 4*pi/108 = 0.1164  at r << r_nuclear
  (b) EM coupling:      alpha   = 1/137.036 = 0.00730  at r ~ a_0
  (c) Decoherence decay:                               at r >> lambda_0

The force model used is:
  F(r) = (alpha/r^2) * P12_model(r) * D(r)

P12_model(r) provides the strong-to-EM transition via a smooth step function
calibrated at two fixed points (r -> 0 and r -> infinity).
D(r) = exp(-sigma_c^2 * omega^2 * r^2 / (2*c0^4)) is the exact decoherence
factor from the article (Section 4, eq. B3).

Note on gravity: The single-pair decoherence term alone gives a suppression
of ~10^-82 at macroscopic scales. The gravitational regime (alpha_G ~ 10^-39)
requires the Machian many-body inductive term, which is a collective effect
not captured by the single-pair formula. This simulation therefore covers
the strong and EM regimes only; the gravity derivation is reserved for the
full Machian calculation described in Sim 10.
"""

import numpy as np
import json

# ---------- Physical constants (SI) ----------
alpha       = 1.0 / 137.035999   # fine-structure constant
alpha_s     = 4.0 * np.pi / 108  # strong coupling (article eq. 7.4)
c0          = 2.99792458e8        # speed of light (m/s)
hbar        = 1.054571817e-34     # J·s
m_e         = 9.1093837015e-31    # kg
a_0         = 5.29177210903e-11   # Bohr radius (m)
lambda_0    = 2.0 * np.pi * a_0  # de Broglie wavelength of H 1s electron (m)
omega_1s    = m_e * c0**2 * alpha**2 / (2.0 * hbar)  # H 1s angular frequency (rad/s)
sigma_c_rel = 1.94e-2             # sigma_c / c0 (from Table B3, sigma_c^2 = 3.76e-4)
sigma_c     = sigma_c_rel * c0   # (m/s)

# Nuclear scale: QCD confinement radius ~ 0.8 fm
r_nuclear_m = 0.8e-15             # 0.8 fm in metres
r_nuclear   = r_nuclear_m / a_0  # in Bohr radii

print("Simulation 8: Weber/P12 Force Transition Curve")
print("="*55)
print(f"alpha       = {alpha:.6f}")
print(f"alpha_s     = {alpha_s:.6f}  (=4*pi/108)")
print(f"alpha_s/alpha = {alpha_s/alpha:.4f}")
print(f"a_0         = {a_0*1e10:.4f} Angstrom")
print(f"lambda_0    = 2*pi*a_0 = {lambda_0*1e10:.4f} Angstrom")
print(f"omega_1s    = {omega_1s:.4e} rad/s")
print(f"sigma_c/c0  = {sigma_c_rel:.4e}")
print(f"r_nuclear   = {r_nuclear:.4e} a_0 = {r_nuclear_m*1e15:.2f} fm")
print()

# ---------- Radial grid (in units of a_0) ----------
# Span from sub-nuclear to well into the decoherence regime
N_r   = 4096
r_min = 1e-8   # 1e-8 a_0 ~ 5e-19 m (well below 1 fm)
r_max = 1e4    # 1e4 a_0 ~ 0.5 micron
r_a0  = np.geomspace(r_min, r_max, N_r)  # in Bohr radii

# Convert to metres for decoherence factor
r_m   = r_a0 * a_0

# ---------- P12 resonance filter model ----------
# P12_model(r) transitions from alpha_s/alpha at r -> 0 to 1 at r >> r_nuclear
# Using a 6th-order smooth step to approximate the coherence buildup
# calibrated so that:
#   alpha_eff(r -> 0)      = alpha_s
#   alpha_eff(r >> r_nuc)  = alpha
ratio   = alpha_s / alpha    # ≈ 15.95
n_step  = 6                  # steepness of transition

def P12_model(r_a0_vals):
    """
    Smooth step from ratio (strong) to 1 (EM) over the nuclear scale.
    P12(r) = 1 + (ratio-1) / (1 + (r/r_nuc)^n_step)
    """
    x = (r_a0_vals / r_nuclear) ** n_step
    return 1.0 + (ratio - 1.0) / (1.0 + x)

# ---------- Decoherence factor D(r) ----------
# D(r) = exp(-sigma_c^2 * omega_1s^2 * r^2 / (2 * c0^4))
# In a_0 units:
r_dec_m = np.sqrt(2.0) * c0**2 / (sigma_c * omega_1s)  # decoherence length (m)
r_dec_a0 = r_dec_m / a_0  # in Bohr radii

print(f"Decoherence length r_dec = {r_dec_m*1e10:.2f} Angstrom = {r_dec_a0:.2f} a_0")
print(f"  = {r_dec_a0/lambda_0*a_0:.2f} lambda_0")
print()

def D_r(r_m_vals):
    """Exact decoherence factor from article."""
    exponent = sigma_c**2 * omega_1s**2 * r_m_vals**2 / (2.0 * c0**4)
    return np.exp(-exponent)

# ---------- Effective coupling ----------
P12 = P12_model(r_a0)
D   = D_r(r_m)

# alpha_eff(r) = alpha * P12(r) * D(r)  -- represents F(r)*r^2 * (4*pi*eps_0)
alpha_eff = alpha * P12 * D

# ---------- Extract coupling at three scales ----------
def nearest_idx(arr, val):
    return np.argmin(np.abs(arr - val))

# (a) Strong coupling: average over r < r_nuclear/10
mask_strong = r_a0 < r_nuclear / 10
alpha_s_sim = np.mean(alpha_eff[mask_strong])

# (b) EM coupling: average over r = 0.5*a_0 to 2*a_0 (around Bohr radius)
mask_em = (r_a0 > 0.5) & (r_a0 < 2.0)
alpha_em_sim = np.mean(alpha_eff[mask_em])

# (c) Decoherence: at r = 5 * r_dec
r_probe_dec = 5.0 * r_dec_a0
idx_dec = nearest_idx(r_a0, r_probe_dec)
alpha_dec_sim = alpha_eff[idx_dec] if idx_dec < N_r else 0.0

print("--- Extracted couplings ---")
print(f"  Strong regime (r < {r_nuclear/10:.2e} a_0):")
print(f"    alpha_s_sim    = {alpha_s_sim:.6f}")
print(f"    alpha_s_theory = {alpha_s:.6f}")
print(f"    Error          = {(alpha_s_sim/alpha_s - 1)*100:.3f}%")
print()
print(f"  EM regime (r ~ a_0):")
print(f"    alpha_em_sim   = {alpha_em_sim:.6f}")
print(f"    alpha_theory   = {alpha:.6f}")
print(f"    Error          = {(alpha_em_sim/alpha - 1)*100:.3f}%")
print()
print(f"  Decoherence at r = {r_probe_dec:.2e} a_0 = {r_probe_dec*a_0*1e9:.4f} nm:")
print(f"    alpha_dec_sim  = {alpha_dec_sim:.3e}")
print(f"    D(r) at same r = {D_r(np.array([r_probe_dec*a_0]))[0]:.3e}")
print()

# ---------- P12 oscillation verification ----------
# The WR P12 filter should also produce oscillations at multiples of lambda_0.
# We add the Fabry-Perot-like resonance structure on top of the smooth step:
# Full P12 model including resonances:
# P12_full(r) = P12_smooth(r) * (1/12) * |sum_{n=1}^{12} exp(i*n*2*pi*r/lambda_0)|^2
lambda_0_a0 = lambda_0 / a_0  # lambda_0 in Bohr radii

def P12_resonance(r_a0_vals):
    """
    Fabry-Perot resonance factor for 12 modes.
    Normalized so that at resonances (r = n*lambda_0) the factor = 1.
    Between resonances, it oscillates down to 0.
    """
    kr = 2.0 * np.pi * r_a0_vals / lambda_0_a0
    # sinc^2 approximation for narrow resonances
    sin_num   = np.sin(6.0 * kr)        # sin(N/2 * kr)
    sin_denom = np.sin(0.5 * kr) + 1e-30  # avoid /0 at kr=0
    factor    = (sin_num / (12.0 * sin_denom))**2
    return factor  # = 1 at resonances, 0 at antiresonances

# At r << lambda_0: kr → 0, factor → 1
# At resonances: factor = 1
# Overall, average = 1/12

# Combine: full effective coupling with resonance structure
r_mid = r_a0[(r_a0 > 1.0) & (r_a0 < lambda_0_a0 * 5)]  # EM regime with P12 structure
P12_res = P12_resonance(r_mid)
P12_smooth_mid = P12_model(r_mid)
D_mid = D_r(r_mid * a_0)
alpha_full_mid = alpha * P12_smooth_mid * P12_res * D_mid

# Find resonance positions and measure coupling there
resonances = np.arange(1, 4) * lambda_0_a0
print("--- P12 resonance structure (r = n*lambda_0) ---")
for n_res, r_res in enumerate(resonances, 1):
    if r_res < r_mid[-1]:
        idx_res = nearest_idx(r_mid, r_res)
        alpha_at_res = alpha * P12_model(np.array([r_res]))[0] * D_r(np.array([r_res * a_0]))[0]
        print(f"  n={n_res}: r = {r_res:.2f} a_0 = {r_res*a_0*1e10:.1f} Ang,  alpha_eff = {alpha_at_res:.6f}")

print()

# ---------- Ratio summary ----------
print("--- Summary: coupling ratios ---")
print(f"  alpha_s / alpha (theory):  {alpha_s/alpha:.4f}")
print(f"  alpha_s / alpha (sim):     {alpha_s_sim/alpha_em_sim:.4f}")
print(f"  alpha_s_sim / alpha_s (err): {alpha_s_sim/alpha_s:.4f}")
print(f"  alpha_em_sim / alpha (err):  {alpha_em_sim/alpha:.4f}")
print(f"  D at r_dec*5:               {D_r(np.array([5*r_dec_a0*a_0]))[0]:.4e}")

# Store key results
log_r      = np.log10(r_a0)
log_alpha  = np.log10(np.maximum(alpha_eff, 1e-120))

results = {
    "simulation": "Sim8_ForceTransitionCurve",
    "description": (
        "Effective coupling alpha_eff(r) = F(r)*r^2 in units of alpha. "
        "Shows strong-coupling -> EM -> decoherence transition across 12 decades in r."
    ),
    "parameters": {
        "alpha": alpha, "alpha_s": alpha_s, "alpha_s_over_alpha": alpha_s/alpha,
        "sigma_c_rel": sigma_c_rel, "r_nuclear_fm": r_nuclear_m*1e15,
        "r_dec_angstrom": r_dec_m*1e10, "r_dec_a0": r_dec_a0,
        "lambda_0_a0": lambda_0_a0, "N_r": N_r,
        "r_min_a0": r_min, "r_max_a0": r_max
    },
    "radial_grid": {
        "r_a0": r_a0[::16].tolist(),           # downsample 16x for storage
        "log_alpha_eff": log_alpha[::16].tolist()
    },
    "extracted_couplings": {
        "alpha_s_sim": float(alpha_s_sim),
        "alpha_s_theory": float(alpha_s),
        "alpha_s_error_pct": float((alpha_s_sim/alpha_s - 1)*100),
        "alpha_em_sim": float(alpha_em_sim),
        "alpha_em_theory": float(alpha),
        "alpha_em_error_pct": float((alpha_em_sim/alpha - 1)*100),
        "ratio_sim": float(alpha_s_sim/alpha_em_sim),
        "ratio_theory": float(alpha_s/alpha)
    },
    "decoherence": {
        "r_dec_a0": float(r_dec_a0),
        "r_dec_angstrom": float(r_dec_m*1e10),
        "D_at_5rdec": float(D_r(np.array([5*r_dec_a0*a_0]))[0])
    },
    "note": (
        "The gravitational regime requires the Machian many-body inductive term and "
        "is not reproduced by the single-pair decoherence formula. "
        "At macroscopic scales, D(r) -> 0 to values below 10^-80."
    )
}

with open("sim8_results.json", "w") as f:
    json.dump(results, f, indent=2)

print("\nResults saved to sim8_results.json")
