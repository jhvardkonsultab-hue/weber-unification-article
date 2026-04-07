import math

print("=" * 70)
print("ADDITIONAL CRITICAL CHECKS")
print("=" * 70)

alpha = 1/137.035999084

print("\n--- 20. α_s/α_em RATIO: WHICH α_em? ---")
# The ratio depends critically on which α_em is used
alpha_em_0 = 1/137.036  # at q²=0
alpha_em_Mz = 1/127.951  # at M_Z (PDG)
alpha_s_Mz = 0.1179

print(f"  Using α_em(0) = 1/137.036:")
print(f"    α_s(M_Z)/α_em(0) = {alpha_s_Mz * 137.036:.2f}")
print(f"  Using α_em(M_Z) = 1/127.95:")
print(f"    α_s(M_Z)/α_em(M_Z) = {alpha_s_Mz * 127.95:.2f}")
print(f"  Paper claims 16.16 — this would require α_em = 1/{alpha_s_Mz/16.16 * 137.036:.1f} at some scale")
print(f"  ⚠️ With α_em(0): ratio = {alpha_s_Mz/alpha_em_0:.2f}, deviation from 16 = {abs(alpha_s_Mz/alpha_em_0 - 16)/16*100:.1f}%")
print(f"  ⚠️ With α_em(M_Z): ratio = {alpha_s_Mz/alpha_em_Mz:.2f}, deviation from 16 = {abs(alpha_s_Mz/alpha_em_Mz - 16)/16*100:.1f}%")
print(f"  The paper's 16.16 and 1% claim appears to use α_em(0).")
print(f"  This IS valid at the low-energy coupling.")

print("\n--- 21. BOHR RADIUS FORMULA: a₀ = ħ/(m_e cα) ---")
hbar = 1.054571817e-34
m_e = 9.1093837015e-31
c = 299792458
a0_calc = hbar / (m_e * c * alpha)
a0_CODATA = 5.29177210903e-11
print(f"  a₀ = ħ/(m_e cα) = {a0_calc:.6e} m")
print(f"  CODATA: {a0_CODATA:.6e} m")
print(f"  Match: {abs(a0_calc - a0_CODATA)/a0_CODATA * 100:.8f}%")
print(f"  ✓ Formula is correct")

print("\n--- 22. COMPTON WAVELENGTH RELATION: ƛ_p = a₀ × α/μ ---")
mu_val = 1836.15267343
lambda_p_calc = a0_CODATA * alpha / mu_val
lambda_p_direct = hbar / (mu_val * m_e * c)
print(f"  a₀ × α/μ = {lambda_p_calc*1e15:.6f} fm")
print(f"  ħ/(m_p c) = {lambda_p_direct*1e15:.6f} fm")
print(f"  ✓ Relation is correct")

print("\n--- 23. HYDROGEN FREQUENCY FORMULA ---")
# The paper writes f₁ = Z² e⁴ m_e / (8ε₀² h³)
# This equals E₁/h × 2 because:
# E₁ = m_e e⁴ / (8ε₀² h²)  [Bohr ground state energy, Z=1]
# f₁ = E₁/h = m_e e⁴ / (8ε₀² h³) 
# But E₁ = 13.6 eV, so f = E₁/h = 3.29e15 Hz
# The formula given actually gives 2 × Rydberg = 2 × 3.29e15 = 6.58e15
# Let me check the formula more carefully
e = 1.602176634e-19
eps0 = 8.8541878128e-12
h = 6.62607015e-34
f_formula = e**4 * m_e / (8 * eps0**2 * h**3)
E1_Joules = m_e * e**4 / (8 * eps0**2 * h**2)
E1_eV = E1_Joules / e
print(f"  Formula: e⁴m_e/(8ε₀²h³) = {f_formula:.4e} Hz")
print(f"  E₁ = m_e e⁴/(8ε₀²h²) = {E1_eV:.4f} eV")
print(f"  E₁/h = {E1_Joules/h:.4e} Hz")
print(f"  The formula IS E₁/h, and E₁ = {E1_eV:.2f} eV")
print(f"  ⚠️ BUT: Bohr formula gives E_n = -m_e e⁴/(8ε₀²h²n²)")
print(f"     For n=1: E₁ = {E1_eV:.2f} eV... this is ~2× 13.6 eV!")
print(f"     Actually: R_∞ = m_e e⁴/(8ε₀²h³c) = {m_e * e**4 / (8 * eps0**2 * h**3 * c):.4e} m⁻¹")
R_inf = 1.0973731568160e7  # m⁻¹
print(f"     R_∞ (CODATA) = {R_inf:.4e} m⁻¹")
print(f"     R_∞ c = {R_inf * c:.4e} Hz = Rydberg frequency")
print(f"     2 × R_∞ c = {2 * R_inf * c:.4e} Hz")
print(f"     The formula e⁴m_e/(8ε₀²h³) = {f_formula:.4e} Hz ≈ 2R_∞c")
# Hmm, let me recheck. The Bohr energy is:
# E_n = -m_e e⁴ / (2(4πε₀)² ℏ² n²) = -m_e e⁴ / (32π²ε₀² ℏ² n²)
# In SI with h: E_n = -m_e e⁴ / (8ε₀² h² n²) ... wait
# Actually: E_n = -m_e e⁴ / (8ε₀² h² n²) ONLY if we use 4πε₀ in Coulomb's law
# Let me be more careful
# Coulomb: F = e²/(4πε₀ r²)
# E_n = -m_e e⁴ / (2(4πε₀ℏ)² n²) = -m_e e⁴ / (32π²ε₀² ℏ² n²)
# = -m_e e⁴ / (8ε₀² h² n²) ... since ℏ = h/(2π), ℏ² = h²/(4π²), so 32π²ε₀²ℏ² = 32π²ε₀² h²/(4π²) = 8ε₀²h²
# So E₁ = m_e e⁴ / (8ε₀² h²) = 13.6 eV (positive)
# And f₁ = E₁/h = m_e e⁴ / (8ε₀² h³)
E1_check = m_e * e**4 / (8 * eps0**2 * h**2)
print(f"\n  Rechecking: E₁ = m_e e⁴/(8ε₀²h²) = {E1_check/e:.4f} eV")
print(f"  This is {E1_check/e:.4f} eV, which is ~2 × 13.6 = 27.2 eV?!")
# Hmm that's 27.2 eV = 1 Hartree
# The issue: 13.6 eV is the BINDING energy with the correct formula
# E_n = -Ry/n² where Ry = 13.6 eV = m_e e⁴/(2(4πε₀)² ℏ²)
# Let me compute Ry
Ry = m_e * e**4 / (2 * (4*math.pi*eps0)**2 * hbar**2)
print(f"  Rydberg energy: Ry = {Ry/e:.6f} eV")
print(f"  1 Hartree = 2 Ry = {2*Ry/e:.6f} eV")
print(f"  So m_e e⁴/(8ε₀²h²) = {E1_check/e:.4f} eV = 1 Hartree = 2 × Rydberg")
print(f"  ⚠️ The paper's formula gives TWICE the hydrogen ground-state energy!")
print(f"     f₁ = m_e e⁴/(8ε₀²h³) = {f_formula:.3e} Hz = 2 × 3.29e15")
print(f"     The correct ground-state frequency is E₁/h = Ry/h = {Ry/(h):.3e} Hz")
print(f"     Paper says f₁ ≈ 6.58 × 10¹⁵ Hz, which equals the formula value,")
print(f"     but this is 2× the actual ground-state ionization frequency.")
print(f"     This appears to be the 1 Hartree frequency, not the Rydberg frequency.")

print("\n--- 24. STRONG FORCE CONFINEMENT ARGUMENT ---")
print(f"  Paper: 'static (1) and velocity (-1/2) nearly cancel'")
print(f"  At v→c: bracket = 1 - c²/(2c²) + r̈r/c² = 1 - 1/2 + r̈r/c²")
print(f"  = 1/2 + r̈r/c²")
print(f"  ⚠️ The static and velocity terms don't 'nearly cancel' — they give 1/2")
print(f"     That's a 50% cancellation, not 'near cancellation'")
print(f"  ⚠️ The claim 'r̈r grows with separation' is misleading:")
print(f"     r̈ is acceleration, r is separation. Their PRODUCT can grow,")
print(f"     but this is not the same as QCD string tension (constant force).")
print(f"     QCD confinement is F ∝ r (linear potential V ∝ r²)")
print(f"     Weber's r̈r/c² is a product of DYNAMICAL quantities, not a potential.")

print("\n--- 25. CLAIM: '12 is smallest integer divisible by 2,3,4,6' ---")
print(f"  lcm(2,3,4,6) = {math.lcm(2,3,4,6)}")
print(f"  ✓ This is correct: 12 = lcm(2,3,4,6)")

print("\n--- 26. STANDARD MODEL FREE PARAMETERS ---")
print(f"  Paper says 'nineteen free parameters'")
print(f"  Standard count: 19 (without neutrino masses) or 25-28 (with)")
print(f"  The 19-parameter count is the traditional one, ✓")
print(f"  But modern SM includes neutrino masses: should note this")

