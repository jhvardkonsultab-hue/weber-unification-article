import math

print("=" * 70)
print("CRITICAL NUMERICAL REVIEW OF ALL EQUATIONS AND CLAIMS")
print("=" * 70)

# === CONSTANTS (CODATA 2018) ===
alpha = 1/137.035999084  # fine-structure constant
mu_CODATA = 1836.15267343  # proton-to-electron mass ratio
m_e = 9.1093837015e-31  # kg
m_p = 1.67262192369e-27  # kg
hbar = 1.054571817e-34  # J·s
c = 299792458  # m/s
a0 = 5.29177210903e-11  # m (Bohr radius)
r_p_CODATA = 0.8414e-15  # m (CODATA 2018)
r_p_CREMA = 0.84087e-15  # m (CREMA 2013)

print("\n--- 1. EQUATION: μ = 12³ × (17/16) ---")
mu_0 = 12**3
print(f"  12³ = {mu_0}")
mu_base = mu_0 * (17/16)
print(f"  12³ × (17/16) = {mu_base:.3f}")
print(f"  Claim in paper: 1836.000 → CORRECT: {mu_base:.3f}")
print(f"  CODATA: {mu_CODATA:.8f}")
print(f"  Residual: {mu_CODATA - mu_base:.6f} (paper says ~0.153)")

print("\n--- 2. EQUATION: μ = 12³ × (17/16) × (1 + πα²/2) ---")
mu_full = mu_base * (1 + math.pi * alpha**2 / 2)
print(f"  πα²/2 = {math.pi * alpha**2 / 2:.10f}")
print(f"  1 + πα²/2 = {1 + math.pi * alpha**2 / 2:.10f}")
print(f"  μ_calc = {mu_full:.6f}")
print(f"  μ_CODATA = {mu_CODATA:.6f}")
print(f"  Difference: {mu_full - mu_CODATA:.6f}")
print(f"  Relative error: {abs(mu_full - mu_CODATA)/mu_CODATA * 100:.6f}%")
print(f"  Paper claims: 1836.154 → Calculated: {mu_full:.3f}")
dev_ppm = abs(mu_full - mu_CODATA)/mu_CODATA * 1e6
print(f"  Deviation: {dev_ppm:.1f} ppm = {dev_ppm/10:.2f} × 10⁻⁵")
print(f"  Paper claims 0.00005% = 0.5 ppm → Actual: {dev_ppm:.1f} ppm")

print("\n--- 3. EQUATION: Δμ_vel = μ₀(17/16) × πα²/2 ---")
dmu_vel = mu_base * math.pi * alpha**2 / 2
print(f"  Δμ_vel = {dmu_vel:.6f}")
print(f"  Paper claims ≈ 0.1536 → Calculated: {dmu_vel:.4f}")

print("\n--- 4. CHECK: μ = 1836 / (1 − πα²/2) ---")
mu_alt = 1836 / (1 - math.pi * alpha**2 / 2)
print(f"  1836 / (1 − πα²/2) = {mu_alt:.6f}")
print(f"  This differs from 12³ × (17/16) × (1 + πα²/2) = {mu_full:.6f}")
print(f"  ⚠️ The two forms are NOT algebraically equivalent!")
print(f"     1836 × (1 + x) = {1836 * (1 + math.pi * alpha**2/2):.6f}")
print(f"     1836 / (1 − x) = {1836 / (1 - math.pi * alpha**2/2):.6f}")
print(f"     Difference: {mu_alt - mu_full:.8f}")
print(f"     (They differ at O(x²), which is negligible)")

print("\n--- 5. DECOMPOSITION: μ = 1728 + 108 + 0.153 ---")
decomp = 1728 + 108 + 0.153
print(f"  1728 + 108 + 0.153 = {decomp:.3f}")
print(f"  But actual μ_calc = {mu_full:.6f}")
print(f"  The 0.153 should be {mu_full - 1836:.6f}")
print(f"  Paper's '0.153' is approximate, OK")

print("\n--- 6. EQUATION: 1/α = [1728/(4π)] × (1 − 1/288) × (1 + α²/2) ---")
alpha_inv_calc = (1728 / (4 * math.pi)) * (1 - 1/288) * (1 + alpha**2 / 2)
print(f"  1728/(4π) = {1728/(4*math.pi):.6f}")
print(f"  Paper claims ≈ 137.51 → Calculated: {1728/(4*math.pi):.4f}")
print(f"  (1 − 1/288) = {1 - 1/288:.8f}")
print(f"  1728/(4π) × (1 − 1/288) = {1728/(4*math.pi) * (1 - 1/288):.6f}")
print(f"  Paper claims ≈ 137.032 → Calculated: {1728/(4*math.pi) * (1 - 1/288):.6f}")
print(f"  Full: 1/α_calc = {alpha_inv_calc:.6f}")
print(f"  1/α_CODATA = {1/alpha:.6f}")
print(f"  Difference: {alpha_inv_calc - 1/alpha:.6f}")
print(f"  Relative error: {abs(alpha_inv_calc - 1/alpha)/(1/alpha) * 100:.6f}%")
dev_alpha_ppm = abs(alpha_inv_calc - 1/alpha)/(1/alpha) * 1e6
print(f"  Paper claims 0.00004% = 0.4 ppm → Actual: {dev_alpha_ppm:.1f} ppm")

print("\n--- 6b. SELF-CONSISTENCY CHECK: solve 1/α = f(α) iteratively ---")
a_inv = 137.0  # initial guess
for i in range(20):
    a = 1/a_inv
    a_inv_new = (1728 / (4 * math.pi)) * (1 - 1/288) * (1 + a**2 / 2)
    a_inv = a_inv_new
print(f"  Converged: 1/α = {a_inv:.8f}")
print(f"  CODATA:    1/α = {1/alpha:.8f}")
print(f"  Difference: {abs(a_inv - 1/alpha):.8f}")

print("\n--- 7. HELIUM PERTURBATION: Δμ = Z²_He × 3³ ---")
print(f"  Z_He = 2, Z²_He = 4")
print(f"  3³ = 27")
print(f"  Z²_He × 3³ = {4 * 27}")
print(f"  Paper claims 108 → CORRECT")
print(f"  μ₀ + 108 = {1728 + 108} = 12³ × (17/16) = {12**3 * 17/16:.0f}")
print(f"  Check: 1728 × (17/16) = 1728 + 1728/16 = 1728 + {1728/16} = {1728 + 1728/16}")
print(f"  ✓ 1728/16 = 108, so 12³ × (17/16) = 12³ + 108 is algebraically correct")

print("\n--- 8. CORRECTION TEMPLATE: ε = Z_He^p × 3^q / 1728 ---")
print(f"  ε_μ = Z²_He × 3³ / 1728 = {4*27/1728} = 1/16 ✓")
print(f"  ε_α = Z¹_He × 3¹ / 1728 = {2*3/1728:.8f} = 1/{1728/(2*3):.0f}")
print(f"  Paper claims 1/288 → {1/288:.8f} ✓")
print(f"  Ratio ε_μ/ε_α = (1/16)/(1/288) = {288/16} = 18")
print(f"  Paper claims 18 = Z_He × 3² = 2 × 9 = {2*9} ✓")

print("\n--- 9. PROTON RADIUS: r_p = 4ħ/(m_p c) ---")
lambda_p = hbar / (m_p * c)
r_p_pred = 4 * lambda_p
print(f"  ħ/(m_p c) = {lambda_p*1e15:.6f} fm")
print(f"  Paper claims 0.210 309 fm → Actual: {lambda_p*1e15:.6f} fm")
print(f"  4 × ħ/(m_p c) = {r_p_pred*1e15:.6f} fm")
print(f"  Paper claims 0.841 236 fm → Actual: {r_p_pred*1e15:.6f} fm")
print(f"  CODATA 2018: {r_p_CODATA*1e15:.4f} fm")
print(f"  Deviation from CODATA: {(r_p_pred - r_p_CODATA)/r_p_CODATA * 100:.4f}%")
print(f"  CREMA 2013: {r_p_CREMA*1e15:.5f} fm")
print(f"  Deviation from CREMA: {(r_p_pred - r_p_CREMA)/r_p_CREMA * 100:.4f}%")

print("\n--- 10. CHECK: a₀/r_p = μ/(4α) ---")
ratio_obs = a0 / r_p_CODATA
ratio_calc = mu_CODATA / (4 * alpha)
print(f"  a₀/r_p (observed) = {ratio_obs:.1f}")
print(f"  Paper claims 62 892 → Actual: {ratio_obs:.1f}")
print(f"  μ/(4α) = {ratio_calc:.1f}")
print(f"  Paper claims 62 905 → Actual: {ratio_calc:.1f}")
print(f"  Match: {abs(ratio_obs - ratio_calc)/ratio_obs * 100:.3f}%")
print(f"  Paper claims 0.02% → Actual: {abs(ratio_obs - ratio_calc)/ratio_obs * 100:.3f}%")

print("\n--- 11. CHECK: r_p / [ħ/(m_p c)] = ? ---")
ratio_rp = r_p_CODATA / lambda_p
ratio_rp_CREMA = r_p_CREMA / lambda_p
print(f"  r_p(CODATA) / λ_p = {ratio_rp:.4f}")
print(f"  r_p(CREMA)  / λ_p = {ratio_rp_CREMA:.4f}")
print(f"  Paper claims 4.001 ± 0.009 → Actual CODATA: {ratio_rp:.3f} ± {0.0019e-15/lambda_p:.3f}")

print("\n--- 12. PRODUCT RULE: μ × α ≈ 4π × (17/16) ---")
mu_alpha = mu_CODATA * alpha
val_4pi_17_16 = 4 * math.pi * 17/16
print(f"  μ × α = {mu_alpha:.6f}")
print(f"  4π × (17/16) = {val_4pi_17_16:.6f}")
print(f"  Match: {abs(mu_alpha - val_4pi_17_16)/val_4pi_17_16 * 100:.3f}%")

print("\n--- 13. HYDROGEN FREQUENCY: f₁ ---")
e = 1.602176634e-19
eps0 = 8.8541878128e-12
h = 6.62607015e-34
f1 = (2**1) * e**4 * m_e / (8 * eps0**2 * h**3)
print(f"  f₁ = Z² e⁴ m_e / (8ε₀² h³)")
print(f"  For Z=1: f₁ = {f1:.4e} Hz")
print(f"  Paper claims 6.58 × 10¹⁵ Hz → Actual: {f1:.3e} Hz")
# Actually the hydrogen ground-state frequency is usually E1/h = 13.6 eV / h
E1 = 13.605693 * e  # eV to J
f1_correct = E1 / h
print(f"  Via E₁/h = 13.6 eV / h = {f1_correct:.4e} Hz")
print(f"  ⚠️ Paper writes Z²=1 in formula but claims 6.58e15. Let's check...")
print(f"     E₁ = 13.6 eV → f = {f1_correct:.3e} Hz ≈ 3.29 × 10¹⁵ Hz")
print(f"     The 6.58 × 10¹⁵ value is 2× this, suggesting angular freq ω₁/(2π)?")
# Actually 2 × Rydberg frequency:
R_inf_Hz = 3.2898419602508e15  # Hz
print(f"     Rydberg frequency R_∞c = {R_inf_Hz:.4e} Hz")
print(f"     2 × R_∞c = {2*R_inf_Hz:.4e} Hz")
print(f"     Paper's 6.58e15 ≈ 2 × R_∞c = {2*R_inf_Hz:.3e}")
print(f"     ⚠️ POSSIBLE ISSUE: The ground-state frequency should be")
print(f"        E₁/h = R_∞c = 3.29e15 Hz, not 6.58e15 Hz")
print(f"        The formula Z²e⁴m_e/(8ε₀²h³) gives {f1:.3e}")
print(f"        which is {f1/R_inf_Hz:.2f} × R_∞c")

print("\n--- 14. WEBER BRACKET VELOCITY: ⟨ṙ²⟩_1s = (αc)² ---")
v_rms = alpha * c
print(f"  ⟨ṙ²⟩_1s = (αc)² = ({alpha:.8f} × {c})² = {v_rms**2:.4e} m²/s²")
print(f"  This is from the virial theorem: ⟨v²⟩ = (Zαc)² for Z=1")
print(f"  In hydrogen 1s, ALL kinetic energy is indeed radial (l=0)")
print(f"  ⟨ṙ²⟩ = ⟨v²⟩ = (αc)² ✓ but NOTE:")
print(f"  ⚠️ In QM, ⟨v²⟩ = (αc)² for 1s state. But not all is 'radial velocity'")
print(f"     in the Weber sense. The radial component is ⟨v_r²⟩ = (αc)²/3 × something")
print(f"     Actually for 1s: ⟨p²⟩/(2m)=E_kin, and by virial E_kin = -E_total = 13.6eV")
print(f"     ⟨v²⟩ = 2E_kin/m_e = α²c². This is total, not just radial.")
print(f"     For l=0, ALL is radial. ⟨v_r²⟩ = ⟨v²⟩ = α²c². Paper's claim is CORRECT.")

print("\n--- 15. BMW LATTICE RESULT ---")
print(f"  Paper claims BMW gives r_p = 0.827 ± 0.012 fm")
print(f"  ⚠️ CHECK: BMW 2021 in Nature 593, 51-55 is about muon g-2,")
print(f"     NOT about proton radius. The proton radius lattice result")
print(f"     from other groups varies. Need to verify this reference.")

print("\n--- 16. DISCUSSION CLAIMS ---")
print("\n  16a. α_s/α_em ≈ 16 = Z⁴_He")
alpha_s_Mz = 0.1179  # PDG 2022
alpha_em_Mz = 1/127.951  # at M_Z
ratio = alpha_s_Mz / alpha_em_Mz
print(f"    α_s(M_Z) = {alpha_s_Mz}")
print(f"    α_em(M_Z) = 1/127.95 = {alpha_em_Mz:.6f}")
print(f"    α_s/α_em = {ratio:.2f}")
print(f"    Paper claims 16.16 → Actual: {ratio:.2f}")
print(f"    Z⁴_He = 2⁴ = 16. Deviation: {abs(ratio-16)/16*100:.1f}%")
print(f"    ⚠️ Paper says 'α_s/α_em = 16.2' and '1.0%' but actual is {ratio:.2f}, dev {abs(ratio-16)/16*100:.1f}%")

print("\n  16b. sin²θ_W = 3/13")
sin2tw = 0.23122  # PDG MS-bar at M_Z
ratio_13 = 3/13
print(f"    sin²θ_W = {sin2tw}")
print(f"    3/13 = {ratio_13:.8f}")
print(f"    Deviation: {abs(sin2tw - ratio_13)/sin2tw * 100:.3f}%")
print(f"    Paper claims 0.2% → Actual: {abs(sin2tw - ratio_13)/sin2tw * 100:.3f}%")

print("\n  16c. √(m_μ × m_τ)/m_e = 12³√Y_p")
m_mu = 206.7682830  # in m_e units
m_tau = 3477.48  # in m_e units
geom_mean = math.sqrt(m_mu * m_tau)
Yp = 0.245
rhs = 1728 * math.sqrt(Yp)
print(f"    √(m_μ × m_τ)/m_e = {geom_mean:.3f}")
print(f"    12³ × √Y_p = {rhs:.3f}")
print(f"    Deviation: {abs(geom_mean - rhs)/geom_mean * 100:.3f}%")
print(f"    Paper claims 0.86% → Actual: {abs(geom_mean - rhs)/geom_mean * 100:.2f}%")

print("\n  16d. m_μ + m_τ ≈ 2m_p")
mu_ratio = 1836.15267343
sum_leptons = m_mu + m_tau  # in m_e
two_mp = 2 * mu_ratio
print(f"    m_μ + m_τ = {sum_leptons:.3f} m_e")
print(f"    2m_p = {two_mp:.3f} m_e")
print(f"    Deviation: {abs(sum_leptons - two_mp)/sum_leptons * 100:.3f}%")
print(f"    Paper claims 0.32% → Actual: {abs(sum_leptons - two_mp)/sum_leptons * 100:.2f}%")

print("\n  16e. m_H/m_e ≈ 12⁵")
m_H_me = 125.25e3 / 0.51100  # Higgs mass / electron mass in MeV
val_12_5 = 12**5
val_12_5_corr = 12**5 * (1 - 1/288)
print(f"    m_H/m_e = {m_H_me:.1f}")
print(f"    12⁵ = {val_12_5}")
print(f"    12⁵ × (1−1/288) = {val_12_5_corr:.1f}")
print(f"    Deviation from 12⁵: {abs(m_H_me - val_12_5)/m_H_me * 100:.2f}%")
print(f"    Deviation from 12⁵(1−1/288): {abs(m_H_me - val_12_5_corr)/m_H_me * 100:.2f}%")
print(f"    Paper claims 1.15% → Actual: {abs(m_H_me - val_12_5_corr)/m_H_me * 100:.2f}%")

print("\n  16f. log₁₂(M_Pl/m_p) ≈ 18")
M_Pl = 1.22089e19  # GeV
m_p_GeV = 0.93827  # GeV
log12_ratio = math.log(M_Pl/m_p_GeV) / math.log(12)
print(f"    M_Pl/m_p = {M_Pl/m_p_GeV:.4e}")
print(f"    log₁₂(M_Pl/m_p) = {log12_ratio:.4f}")
print(f"    Deviation from 18: {abs(log12_ratio - 18)/18 * 100:.2f}%")
print(f"    Paper claims ≈1.6% → Actual: {abs(log12_ratio - 18)/18 * 100:.2f}%")

print("\n--- 17. DRIFT RATE: |Δμ/μ Δt| ≈ 7 × 10⁻⁶ Gyr⁻¹ ---")
print(f"  ⚠️ This drift rate is VERY large. Current bounds:")
print(f"     Bagdonaite+ 2013: |Δμ/μ| < 1 × 10⁻⁷ over z~0.89")
print(f"     Ubachs+ 2016 review: |Δμ/μ| < few × 10⁻⁸ per Gyr")
print(f"     7 × 10⁻⁶ Gyr⁻¹ is ~100× ABOVE current bounds!")
print(f"     ⚠️ THIS IS A SERIOUS FACTUAL ERROR in the paper.")

print("\n--- 18. EQUATION NUMBERING CHECK ---")
print(f"  Eq (5): a₀/r_p = 62 892 ✓")
print(f"  Eq (6): a₀/r_p = μ/(4α) ✓")
print(f"  Eq (7): r_p = 4ħ/(m_p c) ✓")
print(f"  Eq (8): r_p = Z²_He × λ_p ✓")
print(f"  Eq (9): Weber force law (§6.1) ✓")
print(f"  ⚠️ No equations numbered (1)-(4) in the text! They should be in §2-4")

print("\n--- 19. REFERENCE CHECK ---")
print(f"  [16] and [1] both cite Tiesinga et al. 2021 for CODATA 2018")
print(f"  ⚠️ These are the SAME reference, cited twice with different numbers")
print(f"  [17] BMW 2021 Nature 593 is about muon g-2, NOT proton radius")
print(f"  ⚠️ Referenced in §5.4 for proton radius lattice result — WRONG PAPER")

print("\n" + "=" * 70)
print("SUMMARY OF ISSUES FOUND")
print("=" * 70)
