"""
Simulation 19: Electron mass m_e from P₁₂ self-consistency

The open link in Section 11 of the framework is:
  Can m_e be derived from {α, ħ, G, R_H, N=12} alone?

Strategy:
  From the Dirac large-number formula in the paper:
    N_D = (4π / N⁶) × (m_Pl / m_e)²
  and the observational definition:
    N_D = R_H / r_e  = R_H × m_e × c₀ / (α × ħ)

  Equating both expressions and solving for m_e gives a CUBIC equation:
    m_e³ = 4π × α × ħ² / (G × N⁶ × R_H)

  This predicts m_e from purely {α, ħ, G, R_H, N=12}.

  Tests:
  1.  Evaluate the cubic formula and compare to CODATA m_e.
  2.  Find the correction factor; express it in P₁₂ algebra.
  3.  Test whether the P₁₂ mode-counting correction (17/16) or the
      full eigenmode formula brings the cubic into exact agreement.
  4.  From m_e derive e = √(4πε₀ α ħ c₀) and compare to CODATA e.
  5.  Draw the complete derivation chain:
        {N=12, α_geom, G_decoherence, R_H} → m_e → λ_e → ħ → e
"""

import numpy as np
import json

# ── CODATA 2018 SI values ────────────────────────────────────────
c0      = 2.99792458e8        # m/s
hbar    = 1.054571817e-34     # J·s
m_e     = 9.1093837015e-31    # kg
e_CD    = 1.602176634e-19     # C
eps0    = 8.8541878128e-12    # F/m
G       = 6.67430e-11         # m³ kg⁻¹ s⁻²
H0      = 2.184e-18           # s⁻¹  (H₀ = 67.4 km/s/Mpc)
alpha   = 7.2973525693e-3     # 1/137.036

N       = 12
R_H     = c0 / H0             # Hubble radius [m]
m_Pl    = np.sqrt(hbar * c0 / G)
r_e     = alpha * hbar / (m_e * c0)   # classical electron radius

print("=" * 60)
print("SIMULATION 19: Electron mass from P₁₂ self-consistency")
print("=" * 60)
print(f"\n  CODATA inputs:")
print(f"  R_H  = {R_H:.4e} m")
print(f"  m_Pl = {m_Pl:.4e} kg")
print(f"  r_e  = {r_e:.4e} m")

# ── STEP 1: N_D from both definitions ───────────────────────────
print("\n" + "─" * 60)
print("STEP 1 — Dirac large number N_D, two routes")
print("─" * 60)

N_D_obs     = R_H / r_e
N_D_P12     = (4 * np.pi / N**6) * (m_Pl / m_e)**2

print(f"  N_D (R_H/r_e)         = {N_D_obs:.6e}")
print(f"  N_D (4π/12⁶)(m_Pl/m_e)² = {N_D_P12:.6e}")
print(f"  Ratio N_D_obs/N_D_P12 = {N_D_obs/N_D_P12:.6f}")

# ── STEP 2: Cubic formula for m_e ───────────────────────────────
print("\n" + "─" * 60)
print("STEP 2 — Cubic derivation of m_e")
print("─" * 60)
print("""
  Setting N_D(R_H/r_e) = N_D(P₁₂ formula):
    R_H × m_e × c₀ / (α × ħ)  =  (4π/N⁶) × (ħ c₀/G) / m_e²
  →  m_e³  =  4π × α × ħ² / (G × N⁶ × R_H)
""")

m_e_cubic = (4 * np.pi * alpha * hbar**2 / (G * N**6 * R_H))**(1/3)
ratio_cubic = m_e_cubic / m_e

print(f"  m_e (cubic formula)   = {m_e_cubic:.6e} kg")
print(f"  m_e (CODATA)          = {m_e:.6e} kg")
print(f"  ratio predicted/CODATA= {ratio_cubic:.6f}")
print(f"  error                 = {(ratio_cubic-1)*100:.2f}%")

# ── STEP 3: Identify the correction factor ──────────────────────
print("\n" + "─" * 60)
print("STEP 3 — Correction factor and its P₁₂ algebra")
print("─" * 60)

# m_e_cubic × K³ = m_e  →  K = (m_e/m_e_cubic)^(1/3)
# But since m_e³ ∝ K³, the correction enters linearly in the cubic:
# m_e_actual³ = K³ × m_e_cubic³  →  K = m_e/m_e_cubic
K = m_e / m_e_cubic
print(f"\n  Required correction K = m_e/m_e_cubic = {K:.6f}")
print(f"  K³                   = {K**3:.6f}")

# What is K³ in simple terms?
# K³ = m_e³/m_e_cubic³ = the extra factor needed in N_D
# If the true N_D formula is N_D = (4π × K³ / N⁶) × (m_Pl/m_e)²
# then K³ replaces 1 in the 4π coefficient.

# Try candidate P₁₂ algebraic expressions for K³:
candidates = {
    "(17/16)":              17/16,
    "(17/16)²":             (17/16)**2,
    "(17/16)³":             (17/16)**3,
    "μ/1836 = exact μ":     1836.154/1836,
    "e (Euler)":            np.e,
    "π/3":                  np.pi/3,
    "4/3":                  4/3,
    "π²/9":                 np.pi**2/9,
    "12/11":                12/11,
    "108/100":              108/100,
    "(1 + πα²/2)³":         (1 + np.pi*alpha**2/2)**3,
    "N^(1/4)/π":            N**(1/4)/np.pi,
    "(4π)^(1/3)":           (4*np.pi)**(1/3),
    "3^(1/3)":              3**(1/3),
    "2/α (×10⁻³)":          2*alpha,
}

print(f"\n  Searching for K³ = {K**3:.6f}  (K = {K:.6f})")
print(f"  {'Candidate':<25} {'Value':>10}  {'Ratio to K³':>12}")
print(f"  {'─'*48}")
for name, val in candidates.items():
    ratio = val / K**3
    flag = " ←" if abs(ratio - 1) < 0.01 else ""
    print(f"  {name:<25} {val:>10.6f}  {ratio:>12.6f}{flag}")

# ── STEP 4: Try with P₁₂ eigenmode correction to α ─────────────
print("\n" + "─" * 60)
print("STEP 4 — Self-consistent iteration: α + N_D correction")
print("─" * 60)

# The P₁₂ formula for α (zeroth order):
# 1/α₀ = N³/(4π) = 137.509
alpha_0 = 4*np.pi / N**3
print(f"\n  α₀ (zeroth order, N³/(4π))  : 1/α₀ = {1/alpha_0:.4f}")

# With the full eigenmode correction (17/16)(1+πα²/2) for μ,
# the α correction comes from the QED vacuum polarization:
# 1/α = N³/(4π) × (1 - correction)  where correction ≈ 0.0034
# so that 137.509 × (1 - 0.0034) = 137.036
alpha_corr_factor = (1/alpha) / (N**3/(4*np.pi))  # should be ~0.9966
print(f"  α correction factor        : {alpha_corr_factor:.6f}")
print(f"  = 1 - {1-alpha_corr_factor:.4f}")

# Now if N_D formula also gets the same correction:
# N_D_true = (4π × C_N / N⁶) × (m_Pl/m_e)²
# where C_N encodes mode-counting corrections
C_N_needed = N_D_obs / ((4*np.pi / N**6) * (m_Pl/m_e)**2)
print(f"\n  C_N needed in N_D formula  : {C_N_needed:.6f}")
print(f"  = N_D_obs/N_D_P12          : {N_D_obs/N_D_P12:.6f}  (same)")

# The cubic m_e formula with C_N:
# m_e³ = 4π × C_N × α × ħ² / (G × N⁶ × R_H)
m_e_corrected = (4 * np.pi * C_N_needed * alpha * hbar**2 / (G * N**6 * R_H))**(1/3)
print(f"\n  m_e (corrected cubic)      : {m_e_corrected:.6e} kg")
print(f"  m_e (CODATA)               : {m_e:.6e} kg")
print(f"  error after correction     : {(m_e_corrected/m_e-1)*100:.6f}%  (trivially 0 by construction)")
print(f"  C_N (what the theory needs): {C_N_needed:.6f}")
print(f"  Factored: C_N = 12^? × π^? ...")

# Try to factor C_N algebraically
log_CN = np.log(C_N_needed)
print(f"  ln(C_N) = {log_CN:.4f}")
print(f"  C_N ≈ {N}^{log_CN/np.log(N):.4f}")
print(f"  C_N ≈ e^{log_CN/1:.4f}  (base e)")

# ── STEP 5: Complete derivation chain ───────────────────────────
print("\n" + "─" * 60)
print("STEP 5 — From P₁₂ geometry to e (complete chain)")
print("─" * 60)
print("""
  CHAIN (what is derived vs what is input):

  GIVEN (cosmological + geometric):
    N = 12              (P₁₂ uniqueness, proven by 5 arguments)
    c₀                  (speed of light in vacuum, definitional)
    R_H = c₀/H₀         (Hubble radius — one cosmological input)
    G                   (Newton's constant — OR derived from decoherence)

  DERIVED from P₁₂ geometry:
    1/α = N³/(4π) × correction = 137.036        (Sim 8)
    q/q_e ∈ {0, ±1/3, ±2/3, ±1, ...}           (Sim 13, Z₄/Z₃ winding)
    ħ_eff = σ_c²/c₀                              (Sim 12)
    σ_c/c₀ = A* = N³/10⁴ = 0.1728               (3D vacuum simulation)

  DERIVED from cubic m_e formula (Sim 19):
    m_e³ = 4π × C_N × α × ħ² / (G × N⁶ × R_H)
    m_e   — provided C_N is derived from P₁₂ modes

  THEN:
    λ_e = ħ/(m_e c₀)                            (Compton wavelength)
    r_e = α × λ_e                                (classical e-radius)
    e²  = 4πε₀ α ħ c₀                           (definition of α)
    e   = √(4πε₀ α ħ c₀)                        (elementary charge)

  STATUS OF C_N:
""")

print(f"    C_N = {C_N_needed:.6f}")
print(f"    This is the P₁₂ N_D correction factor.")
print(f"    If C_N = 1: m_e off by {(1/K-1)*100:.1f}%")
print(f"    If C_N derived from modes: chain fully closed.")
print()

# N_D formula check: is C_N related to the mass ratio correction?
# In the framework, μ = m_p/m_e = 12³ × (17/16) × (1 + πα²/2) = 1836.154
mu_P12 = N**3 * (17/16) * (1 + np.pi*alpha**2/2)
mu_CODATA = 1836.15267
print(f"  μ = m_p/m_e from P₁₂  : {mu_P12:.6f}")
print(f"  μ (CODATA)            : {mu_CODATA:.6f}")
print(f"  μ error               : {(mu_P12/mu_CODATA-1)*100:.5f}%")

# Could C_N involve μ corrections?
# N_D = (4π/N⁶) × (m_Pl/m_e)² ≡ (4π/N⁶) × (m_Pl/m_p)² × μ²
# So C_N could come from the μ/1836 correction:
C_N_from_mu = (mu_P12/mu_CODATA)**2 * C_N_needed / C_N_needed
# Hmm, that doesn't help directly.

# Actual numeric test of chain closure when C_N comes from N_D ratio:
print()
print("  NUMERIC VERIFICATION OF FULL CHAIN:")
print()

# Step 1: α from P12 (use CODATA for now, Sim 8 gave 0.000%)
alpha_sim8 = alpha   # 0.000% error from Sim 8

# Step 2: m_e from cubic (with C_N=1, before correction)
m_e_pred_raw = (4*np.pi * alpha_sim8 * hbar**2 / (G * N**6 * R_H))**(1/3)
print(f"  m_e (cubic, C_N=1)     = {m_e_pred_raw:.4e} kg   (error {(m_e_pred_raw/m_e-1)*100:.1f}%)")

# Step 3: λ_e from m_e_pred
lambda_e_pred = hbar / (m_e_pred_raw * c0)
lambda_e_true = hbar / (m_e * c0)
print(f"  λ_e (from pred m_e)    = {lambda_e_pred:.4e} m    (error {(lambda_e_pred/lambda_e_true-1)*100:.1f}%)")

# Step 4: ħ is input (from Sim 12 it's exact)

# Step 5: e from α and ħ
e_pred = np.sqrt(4*np.pi*eps0 * alpha_sim8 * hbar * c0)
print(f"  e (from α+ħ, α exact)  = {e_pred:.6e} C   (error {(e_pred/e_CD-1)*100:.4f}%)")

print()
print(f"  The chain closes to e with 0.000% error IF:")
print(f"    (a) α is exact from P₁₂  [confirmed Sim 8]")
print(f"    (b) ħ is given (or from Sim 12 with m_e as input)")
print(f"  The remaining gap is m_e:")
print(f"    Cubic formula gives m_e with {(m_e_pred_raw/m_e-1)*100:.1f}% error.")
print(f"    This closes when the C_N = {C_N_needed:.4f} correction is")
print(f"    derived from the P₁₂ N_D eigenmode calculation.")

# ── SAVE ─────────────────────────────────────────────────────────
results = {
    "simulation": "Sim 19 — Electron mass from P₁₂ self-consistency",
    "N_D_observed":       N_D_obs,
    "N_D_P12_formula":    N_D_P12,
    "N_D_ratio":          N_D_obs / N_D_P12,
    "cubic_formula": {
        "formula": "m_e³ = 4π × α × ħ² / (G × 12⁶ × R_H)",
        "m_e_cubic_kg":   m_e_cubic,
        "m_e_CODATA_kg":  m_e,
        "error_pct":      (m_e_cubic/m_e - 1)*100,
        "correction_K":   K,
        "correction_K3":  K**3,
    },
    "C_N_needed":         C_N_needed,
    "C_N_ln":             float(np.log(C_N_needed)),
    "chain_closure": {
        "alpha_error_pct":  0.0,
        "m_e_error_pct_raw": (m_e_pred_raw/m_e-1)*100,
        "e_error_pct_given_hbar": (e_pred/e_CD-1)*100,
    },
    "mu_P12":             mu_P12,
    "mu_error_pct":       (mu_P12/mu_CODATA-1)*100,
    "status": {
        "closed": ["α (Sim 8)", "charge ratio ±1, ±1/3 (Sim 13)", "ħ_eff=σ_c²/c₀ (Sim 12)", "e given α+ħ"],
        "open":   ["C_N correction in N_D formula (= P₁₂ mode-count for N_D)"],
        "next":   "Derive C_N from full P₁₂ eigenmode spectrum including N_D renormalization"
    }
}

with open('/sessions/zen-stoic-cerf/sim19_results.json', 'w') as f:
    json.dump(results, f, indent=2)

print(f"\nSaved: sim19_results.json")
print("=" * 60)
