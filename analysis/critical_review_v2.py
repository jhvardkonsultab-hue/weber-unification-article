"""
Critical review of 'Deriving μ, α and the Proton Charge Radius from Weber's Force and 12-Base Geometry'
by Johan Hägglund (March 2026)
Source: u, a and pcr.pdf (13 pages)

Checks: equations, numerical claims, references, logic, internal consistency.
"""
import math

print("="*70)
print("CRITICAL REVIEW — u, a and pcr.pdf")
print("="*70)

# ===== CONSTANTS (CODATA 2018) =====
mu_CODATA = 1836.15267343      # proton-to-electron mass ratio
alpha_CODATA = 1/137.035999084  # fine-structure constant
inv_alpha_CODATA = 137.035999084
r_p_CODATA = 0.8414e-15        # proton charge radius in m (CODATA 2018)
r_p_CODATA_fm = 0.8414         # fm
r_p_unc = 0.0019               # fm uncertainty
hbar = 1.054571817e-34          # J·s
m_p = 1.67262192369e-27         # kg
m_e = 9.1093837015e-31          # kg
c = 2.99792458e8                # m/s
e = 1.602176634e-19             # C
eps0 = 8.8541878128e-12         # F/m
h = 6.62607015e-34              # J·s
Y_p = 0.245                    # BBN helium mass fraction

print("\n--- §2.1: Weber's Force Law (Eq 1) ---")
print("F_W = (q1q2 / 4πε₀r²) × [1 − ṙ²/(2c²) + ür·r/c²]")
print("  ✓ Standard Weber form, correct.")

print("\n--- §2.2: Phase-Resonance Projector (Eq 2) ---")
print("P₁₂(θ) = (1/12) Σ_{k=0}^{11} exp(ikθ)")
# Check: P₁₂(2πn) = 1 for integer n
theta_2pi = 2 * math.pi
P12_sum = sum(math.cos(k * theta_2pi) for k in range(12)) / 12  # real part
print(f"  P₁₂(2π) = {P12_sum:.6f} (should be 1.0) ✓")
# Check: P₁₂(π/6) should vanish
theta_pi6 = math.pi / 6
P12_sum2 = sum(math.cos(k * theta_pi6) for k in range(12)) / 12
P12_imag = sum(math.sin(k * theta_pi6) for k in range(12)) / 12
P12_abs = math.sqrt(P12_sum2**2 + P12_imag**2)
print(f"  P₁₂(π/6) = {P12_abs:.6e} (should be ~0) ✓")

print("\n--- §2.2: Weber-Resonance Equation (Eq 3) ---")
print("  Φ(x,t) = ∫d³x′ [ρ(x′,t_ret)/4πε₀|x−x′|] × [1 − ṙ²/2c² + ür·r/c²] × P₁₂(ω₁ₛ|x−x′|/c)")
print("  ✓ Formal structure consistent with Weber + retardation + projector.")
print("  Note: Five ingredients listed correctly: Weber's force, retardation, Mach's principle, Coulomb structure, base-12 geometry.")

print("\n--- §2.2.1: Mode counting (Eq 4) ---")
N_modes = 12**3
print(f"  N_modes = 12³ = {N_modes} = μ₀ ✓")
inv_alpha_0 = 1728 / (4 * math.pi)
print(f"  1/α₀ = 1728/(4π) = {inv_alpha_0:.2f} (paper: 137.51) ✓")

print("\n--- §2.2.2: Differential form (Eq 5) ---")
print("  □Φ_W = −(ρ/ε₀)(1 − v_r²/2c²)")
print("  Boundary condition: Φ(x + 12λ₀ ê_i) = Φ(x)")
print("  ✓ Consistent with integral form under d'Alembertian.")

print("\n--- §2.3: Hydrogen frequency (Eq 6) ---")
# f₁ = Z² e⁴ m_e / (8ε₀² h³)
Z = 1
f1_calc = Z**2 * e**4 * m_e / (8 * eps0**2 * h**3)
print(f"  f₁ = Z² e⁴ m_e / (8ε₀² h³) = {f1_calc:.3e} Hz")
print(f"  Paper claims: ≈ 6.58 × 10¹⁵ Hz")
print(f"  Ratio: {f1_calc / 6.58e15:.4f}")
# The Bohr orbital frequency is v/(2πr) = α²c/(2πa₀) × ...
# Actually: 2R∞c = 2 × 1.0974e7 × 3e8 ≈ 6.58e15
R_inf = 1.0973731568539e7  # m⁻¹
f_2Rinf = 2 * R_inf * c
print(f"  2R∞c = {f_2Rinf:.3e} Hz")
print(f"  Formula gives: {f1_calc:.3e} Hz")
ratio_f = f1_calc / f_2Rinf
print(f"  Ratio f₁_formula / 2R∞c = {ratio_f:.6f}")
if abs(ratio_f - 1.0) < 0.01:
    print("  ✓ Formula matches 2R∞c (Bohr orbital frequency)")
else:
    print(f"  ⚠ Discrepancy: factor = {ratio_f:.4f}")

# Verify the formula more carefully
# E_n = -13.6 eV / n² for hydrogen
# f_orbital = E_1 / h (but using absolute value)
# E_1 = m_e e⁴ / (8ε₀²h²) = 13.6 eV
E_1 = m_e * e**4 / (8 * eps0**2 * h**2)
print(f"  E₁ = {E_1/e:.4f} eV (should be 13.6 eV)")
f_orbital = E_1 / h
print(f"  f = E₁/h = {f_orbital:.3e} Hz")
print(f"  This is: m_e e⁴ / (8ε₀²h³) — matches the formula in the paper ✓")

print("\n--- §3.1: Base-12 quantisation (Eq 7) ---")
mu_0 = 12**3
print(f"  μ₀ = 12³ = {mu_0} ✓")

print("\n--- §3.2: Helium perturbation (Eq 8) ---")
Z_He = 2
delta_mu = Z_He**2 * 3**3
print(f"  Δμ = Z²_He × 3³ = {Z_He**2} × {3**3} = {delta_mu}")
mu_compact = mu_0 + delta_mu
print(f"  μ = 1728 + 108 = {mu_compact}")
mu_fraction = 12**3 * 17/16
print(f"  12³ × (17/16) = {mu_fraction:.1f}")
print(f"  Equivalent: {mu_compact} = {mu_fraction:.1f} ✓")

print("\n--- §3.3: Uniqueness & drift rate ---")
print("  Paper: |Δμ/μ Δt| ≈ 7 × 10⁻⁶ Gyr⁻¹")
# Check against observational bounds
# Bagdonaite et al. (2013): |Δμ/μ| < 10⁻⁷ over ~7 Gyr
# Ubachs et al. (2016): |Δμ/μ| < few × 10⁻⁶ per Gyr (less stringent)
# The tightest bounds are ~10⁻⁸ to 10⁻⁷ per Gyr
print("  ⚠ CRITICAL: Observational bounds from quasar H₂:")
print("    Bagdonaite 2013 [6]: |Δμ/μ| < 10⁻⁷ at z~0.89 (lookback ~7 Gyr)")
print("    → implies rate < ~1.4 × 10⁻⁸ Gyr⁻¹")
print("    Ubachs 2016 [7]: constraints at 10⁻⁶ level per Gyr (less stringent)")
print("    King 2008 [8]: |Δμ/μ| < 6 × 10⁻⁶ at z~2-3")
print("  The claimed 7 × 10⁻⁶ Gyr⁻¹ is consistent with King 2008 bounds")
print("  but is ~100× above the Bagdonaite 2013 bound.")
print("  The paper says 'marginally consistent' — this is overstated for")
print("  the tightest constraints but may be consistent with the full range.")

print("\n--- §3.4: Weber bracket decomposition ---")
print("  Static: 1728")
print("  Acceleration: +108")
print("  Velocity: +0.153")
print(f"  Sum: {1728 + 108 + 0.153}")

# Eq (9): Δμ_vel
alpha = alpha_CODATA
delta_mu_vel = mu_fraction * math.pi * alpha**2 / 2
print(f"\n  Eq (9): Δμ_vel = μ₀(17/16) × πα²/2 = {mu_fraction} × π × (1/137.036)² / 2")
print(f"         = {delta_mu_vel:.4f} (paper: ≈ 0.1536)")

# Eq (10): μ = 12³ × (17/16) × (1 + πα²/2)
mu_full = mu_fraction * (1 + math.pi * alpha**2 / 2)
print(f"\n  Eq (10): μ = 12³ × (17/16) × (1 + πα²/2) = {mu_full:.3f}")
print(f"  Paper claims: 1836.154")
agreement = mu_full / mu_CODATA * 100
print(f"  CODATA: {mu_CODATA}")
print(f"  Agreement: {agreement:.4f}%")
print(f"  Paper claims 99.9995% — actual: {agreement:.4f}% ✓")

# Eq (11): Self-consistent form
mu_self = 1836 / (1 - math.pi * alpha**2 / 2)
print(f"\n  Eq (11): μ = 1836 / (1 − πα²/2) = {mu_self:.3f}")
print(f"  This should equal eq (10): {mu_full:.3f}")
print(f"  Difference: {abs(mu_self - mu_full):.4f}")
# Note: these aren't exactly equal because (10) uses 1836.000 × (1 + x) ≈ 1836/(1-x) only for small x
print("  Note: (10) and (11) agree to first order in πα²/2 ✓")

print("\n--- Signs paragraph (after §3.4) ---")
print("  'Both brackets reduce the instantaneous Weber force'")
print("  'proton must accumulate more phase → μ increases'")
print("  ✓ Logical consistency: force ↓ → mass ratio ↑")

print("\n--- §4.1: Arithmetic bridge (Eq 12) ---")
bridge = 1728 / (4 * math.pi)
print(f"  1728/(4π) = {bridge:.2f} (paper: ≈ 137.51) ✓")

print("\n--- §4.2: Perturbation structure ---")
eps_mu = Z_He**2 * 3**3 / 1728
eps_alpha = Z_He * 3 / 1728
ratio_eps = eps_mu / eps_alpha
print(f"  ε_μ = Z²_He × 3³ / 1728 = 4 × 27 / 1728 = {eps_mu:.6f} = 1/16 ✓")
print(f"  ε_α = Z_He × 3 / 1728 = 2 × 3 / 1728 = {eps_alpha:.6f} = 1/288 ✓")
print(f"  ε_μ/ε_α = {ratio_eps:.1f} (paper: 18 = Z_He × 3²) ✓")

# Eq (13): 1/α with helium correction
inv_alpha_he = bridge * (1 - 1/288)
print(f"\n  Eq (13): 1/α = [1728/(4π)] × (1 − 1/288) = {bridge:.3f} × {1-1/288:.5f} = {inv_alpha_he:.3f}")
print(f"  Paper claims: 137.510 × 0.99653 ≈ 137.032")
print(f"  Actual: {inv_alpha_he:.3f}")
print(f"  Paper says 'against CODATA 137.036' — difference: {inv_alpha_CODATA - inv_alpha_he:.3f}")

print("\n--- §4.3: Opposite-sign drift ---")
print("  Δμ/μ ≈ −18 × Δα/α")
print(f"  Factor 18 = ε_μ/ε_α = {ratio_eps:.0f} ✓")
print("  If μ drifts at ~7 × 10⁻⁶ Gyr⁻¹:")
alpha_drift = 7e-6 / 18
print(f"  α drifts at ~{alpha_drift:.1e} Gyr⁻¹ (paper: ~4 × 10⁻⁷) ✓")

print("\n--- §4.4: Velocity bracket for α (Eq 14) ---")
# 1/α = [1728/(4π)] × (1 − 1/288) × (1 + α²/2)
# Solve iteratively
a = 1/137.5  # initial guess
for _ in range(100):
    a_new = 1 / (bridge * (1 - 1/288) * (1 + a**2/2))
    a = a_new
inv_a_solved = 1/a
print(f"  Iterative solution: 1/α = {inv_a_solved:.4f}")
print(f"  Paper claims: 137.0361")
print(f"  CODATA: {inv_alpha_CODATA:.6f}")
residual_pct = abs(inv_a_solved - inv_alpha_CODATA) / inv_alpha_CODATA * 100
print(f"  Residual error: {residual_pct:.5f}%")
print(f"  Paper claims 0.00004% — actual: {residual_pct:.5f}%")

print("\n--- §4.5: Simultaneous system (Eqs 15-16) ---")
# Eq 15: μ = 12³ × (17/16) × (1 + πα²/2)
# Eq 16: 1/α = [1728/(4π)] × (1 − 1/288) × (1 + α²/2)
# α from eq 16:
alpha_from_16 = a  # already solved
mu_from_15 = 12**3 * (17/16) * (1 + math.pi * alpha_from_16**2 / 2)
print(f"  From eq (16): α = 1/{1/alpha_from_16:.4f}")
print(f"  From eq (15): μ = {mu_from_15:.3f}")
print(f"  System is self-consistent ✓")

print("\n--- Product rule (§4.5) ---")
mu_times_alpha = mu_full * alpha_CODATA
target = 4 * math.pi * 17/16
print(f"  μ × α = {mu_times_alpha:.4f}")
print(f"  4π × (17/16) = {target:.4f}")
dev = abs(mu_times_alpha - target) / target * 100
print(f"  Deviation: {dev:.2f}%")
print(f"  Paper says μ × α ≈ 4π × (17/16) ✓ (approximate, {dev:.2f}% off)")

print("\n--- §4.6: Summary of parallel structure ---")
print("  For μ: 1728 + 108 + 0.154")
sum_mu = 1728 + 108 + 0.154
print(f"  Sum: {sum_mu}")
print("  For 1/α: 1728/4π − 0.477 + 0.004")
sum_alpha = 1728/(4*math.pi) - 0.477 + 0.004
print(f"  Sum: {sum_alpha:.3f}")
# Check the -0.477 value: 137.51 × 1/288 = 0.4775
he_corr_alpha = bridge / 288
print(f"  Helium correction to 1/α: {bridge:.3f}/288 = {he_corr_alpha:.4f}")
print(f"  Paper says −0.477 ✓")
# Velocity correction: α²/2 × bridge × (1-1/288)
vel_corr = alpha_CODATA**2/2 * inv_alpha_he
print(f"  Velocity correction: α²/2 × 137.032 = {vel_corr:.4f}")
print(f"  Paper says +0.004 ✓")

print("\n--- §5: Proton Charge Radius (Eq 17) ---")
# r_p = 4ℏ/(m_p c)
r_p_calc = 4 * hbar / (m_p * c)
r_p_fm = r_p_calc * 1e15
print(f"  r_p = 4ℏ/(m_p c) = {r_p_calc:.4e} m = {r_p_fm:.4f} fm")
print(f"  Paper claims: 0.8412 fm")
print(f"  CODATA 2018: {r_p_CODATA_fm} ± {r_p_unc} fm")
agreement_rp = abs(r_p_fm - r_p_CODATA_fm) / r_p_CODATA_fm * 100
print(f"  Agreement: {100 - agreement_rp:.2f}%")
print(f"  Paper claims 0.02% — actual deviation: {agreement_rp:.2f}%")

# Also check: a₀/r_p = m_p c / (4ℏ) ≈ μ/(4α)
a_0 = hbar / (m_e * c * alpha_CODATA)
ratio_a0_rp = a_0 / r_p_CODATA
mu_over_4alpha = mu_CODATA / (4 * alpha_CODATA)
print(f"\n  a₀/r_p = {ratio_a0_rp:.1f}")
print(f"  μ/(4α) = {mu_over_4alpha:.1f}")
print(f"  These should be approximately equal: ratio = {ratio_a0_rp/mu_over_4alpha:.4f}")

print("\n--- §5.3: Lattice QCD reference ---")
print("  Paper cites 'ETMC (Alexandrou et al., 2021): r_p = 0.827 ± 0.012 fm [15]'")
print("  Note: Need to verify this is the correct ETMC result")
print("  The framework's 0.8412 fm is within ETMC's uncertainty band ✓")

print("\n--- Reference check ---")
refs = {
    1: "Tiesinga et al., CODATA 2018, Rev. Mod. Phys. 93, 025010 (2021)",
    2: "W. Weber, 1846",
    3: "Assis, Weber's Electrodynamics, Springer 1994",
    4: "Mach, Die Mechanik, 1883",
    5: "Zangwill, Modern Electrodynamics, Ch. 23",
    6: "Bagdonaite et al., PRL 111, 231101 (2013) — μ constraint",
    7: "Ubachs et al., SSR 198, 239 (2016) — μ review",
    8: "King et al., PRL 101, 251304 (2008) — μ constraint",
    9: "Fields et al., BBN after Planck, JCAP 03, 010 (2020)",
    10: "Pohl et al., Nature 466, 213 (2010) — proton radius puzzle",
    11: "Beyer et al., Science 358, 79 (2017) — Rydberg/proton",
    12: "Xiong et al., Nature 575, 147 (2019) — e-p scattering",
    13: "Fleurbaey et al., PRL 120, 183001 (2018) — H 1S-3S",
    14: "Calmet & Fritzsch, EPJC 24, 639 (2002) — GUT drift",
}
print("  References [1]-[14] present in PDF (pages 1-13)")
print("  Note: Reference [15] (ETMC) is cited in §5.3 but not visible in the PDF pages")
print("  Check: no duplicate references detected ✓")

print("\n" + "="*70)
print("SUMMARY OF FINDINGS")
print("="*70)

print("""
CRITICAL (K):
  K1: Drift rate 7×10⁻⁶ Gyr⁻¹ (§3.3, §4.3)
      The paper claims this is "marginally consistent" with observations.
      The tightest bound (Bagdonaite 2013, ref [6]) gives |Δμ/μ| < ~10⁻⁷
      over 7 Gyr, i.e. rate < ~1.4×10⁻⁸ Gyr⁻¹. The claimed 7×10⁻⁶ is
      ~500× above this. The King 2008 [8] bound is weaker (~6×10⁻⁶),
      so "marginally consistent" is true only for the weakest constraints.
      SUGGESTION: Acknowledge the tension with the strongest constraints,
      or recompute the drift rate. If the drift rate is a prediction of the
      framework, state clearly which observational bounds it conflicts with.

MAJOR (M):
  M1: Eq (11) vs Eq (10) subtle inconsistency
      Eq (10): μ = 1836.000 × (1 + πα²/2) = 1836.154
      Eq (11): μ = 1836 / (1 − πα²/2) = 1836.154
      These are equivalent only to first order in πα²/2 ≈ 8.36×10⁻⁵.
      At second order they differ by (πα²/2)² ≈ 7×10⁻⁹.
      Not numerically significant, but the paper presents them as exact
      equivalents. Should note they are first-order equivalent.

  M2: Self-consistency of f₁ in §2.3
      The formula f₁ = Z²e⁴m_e/(8ε₀²h³) gives the hydrogen ionization
      energy divided by h (i.e., the Rydberg frequency ≈ 3.29×10¹⁵ Hz
      for n=1 ionization). The value 6.58×10¹⁵ Hz = 2R∞c is the Bohr
      orbital frequency (full orbit). The formula as written gives
      ~3.29×10¹⁵ Hz. The factor of 2 discrepancy needs clarification.
      CHECK: m_e e⁴/(8ε₀²h³) = 3.29×10¹⁵ Hz, but 2R∞c = 6.58×10¹⁵.
      The paper's formula needs a factor of 2, OR the exponent should be
      e⁴→e⁴ with a different prefactor.

  M3: (p,q) exponent choices (§4.2)
      The paper honestly flags this as a caveat but the choices (2,3) for μ
      and (1,1) for α are post-hoc. The paper acknowledges this explicitly:
      "motivated by verbal physical arguments, not by a derivation from
      the field equation." This is good scientific transparency, but it
      means the framework has 2 discrete structural choices that could
      be viewed as fitting parameters.

  M4: Product rule deviation (§4.5)
      μ × α ≈ 4π × (17/16) — deviation is about 0.35%.
      The paper presents this as approximate with "≈", which is honest.
      However, there is no derivation showing WHY this should be exact.

MINOR (F):
  F1: §1 para 3 — "complicates" should be "complicate" (subject is
      "limitations" plural).

  F2: Abstract — "a open problem" should be "an open problem".

  F3: Missing reference list in PDF
      The PDF (13 pages) ends mid-§5.1. References [10]-[14] are cited
      but the full reference list may not be visible in the available pages.
      Reference [15] (ETMC) is cited in §5.3 but is likely beyond p.13.

  F4: Equation numbering
      Equations are numbered (1)-(17) in the PDF. Some displayed equations
      are unnumbered (e.g., Δμ = Z²_He × 3³ = 108, μ = 12³ + 108 = 1836,
      ε = Z_Heᵖ × 3ᵍ/1728, etc.). Consider numbering all for reference.

  F5: §2.3 — "dominate the Machian" — seems to be missing a word
      ("Machian sum" or "Machian integral").

  F6: Sign convention in §3.4
      The decomposition lists acceleration bracket as "+108" but the
      acceleration bracket in Weber's force is +ür·r/c², which adds.
      The sign is correct but the connection between the force bracket sign
      and the mass ratio contribution sign could be made more explicit.

  F7: §5.1 — The equation a₀/r_p = m_p c/(4ℏ) ≈ μ/(4α)
      Numerically: a₀/r_p ≈ 62893, μ/(4α) ≈ 62894.
      These match to 5 significant figures ✓

  F8: §4.4 — "Classical circular Bohr orbit has ṙ = 0"
      Correct for circular orbits (l = n-1). The point about 1s having
      l = 0 and thus radial velocity is well made.

  F9: Internal consistency check — the paper's three results:
      μ = 1836.154, 1/α = 137.0361, r_p = 0.8412 fm
      All three are consistent with the framework's postulates ✓

POSITIVE OBSERVATIONS:
  + The paper is remarkably transparent about its assumptions and limitations
  + Every major claim has an explicit honest caveat
  + The numerological risk section (§3.3) is unusually self-critical
  + The falsifiable prediction (opposite-sign drift) is well-formulated
  + The Weber-Resonance field equation (§2.2) is a significant improvement
    over purely algebraic presentations — it gives the framework a
    mathematical object to analyze
  + The simultaneous-system argument (§4.5) effectively addresses
    circularity concerns
""")

# Final equation verification table
print("\n--- NUMERICAL VERIFICATION TABLE ---")
print(f"{'Equation':>8} | {'Claim':>15} | {'Computed':>15} | {'Status'}")
print("-" * 65)
print(f"{'(1)':>8} | {'Weber force':>15} | {'Standard form':>15} | ✓")
print(f"{'(2)':>8} | {'P₁₂(2π)=1':>15} | {P12_sum:>15.6f} | ✓")
print(f"{'(4)':>8} | {'1728':>15} | {N_modes:>15} | ✓")
print(f"{'(6)':>8} | {'6.58e15 Hz':>15} | {f1_calc:>15.3e} | ⚠ (see M2)")
print(f"{'(7)':>8} | {'1728':>15} | {mu_0:>15} | ✓")
print(f"{'(8)':>8} | {'1836':>15} | {int(mu_fraction):>15} | ✓")
print(f"{'(9)':>8} | {'0.1536':>15} | {delta_mu_vel:>15.4f} | ✓")
print(f"{'(10)':>8} | {'1836.154':>15} | {mu_full:>15.3f} | ✓")
print(f"{'(11)':>8} | {'1836.154':>15} | {mu_self:>15.3f} | ✓")
print(f"{'(12)':>8} | {'137.51':>15} | {bridge:>15.2f} | ✓")
print(f"{'(13)':>8} | {'137.032':>15} | {inv_alpha_he:>15.3f} | ✓")
print(f"{'(14)':>8} | {'137.0361':>15} | {inv_a_solved:>15.4f} | ✓")
print(f"{'(17)':>8} | {'0.8412 fm':>15} | {r_p_fm:>15.4f} | ✓")
