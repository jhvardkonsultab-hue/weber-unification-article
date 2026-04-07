import math

print("--- 27. HYDROGEN FREQUENCY: Resolving the discrepancy ---")
# The formula in the paper is f₁ = Z² e⁴ m_e / (8ε₀² h³)
# Let me check if this is correct for the IONIZATION frequency
# E_ion = 13.6 eV (= 1 Rydberg)
# Actually E_1 = -13.6 eV so |E_1| = 13.6 eV = m_e e⁴ / (2(4πε₀)² ℏ²)
# = m_e e⁴ / (32π²ε₀²ℏ²) = m_e e⁴ / (8ε₀²h²) ... let me verify

e = 1.602176634e-19
eps0 = 8.8541878128e-12
h_val = 6.62607015e-34
hbar = h_val / (2*math.pi)
m_e = 9.1093837015e-31

E1_method1 = m_e * e**4 / (2 * (4*math.pi*eps0)**2 * hbar**2)
E1_method2 = m_e * e**4 / (8 * eps0**2 * h_val**2)
print(f"  Method 1: m_e e⁴ / (2(4πε₀)²ℏ²) = {E1_method1/e:.6f} eV")
print(f"  Method 2: m_e e⁴ / (8ε₀²h²)     = {E1_method2/e:.6f} eV")
print(f"  Ratio: {E1_method2/E1_method1:.6f}")
print()
# So: (4πε₀)² = 16π²ε₀²
# 2 × 16π²ε₀² = 32π²ε₀²
# ℏ² = h²/(4π²)
# 32π²ε₀² × h²/(4π²) = 8ε₀²h²
# So m_e e⁴/(2(4πε₀)²ℏ²) = m_e e⁴/(8ε₀²h²) ✓
# Both give 13.6 eV (1 Rydberg)
# So f = E₁/h = m_e e⁴/(8ε₀²h³) = 3.29e15 Hz
f1_correct = E1_method1 / h_val
print(f"  f₁ = E₁/h = {f1_correct:.4e} Hz ≈ 3.29 × 10¹⁵ Hz")
print(f"  Paper claims: f₁ ≈ 6.58 × 10¹⁵ Hz with same formula")
print(f"  ⚠️ The VALUE 6.58e15 is WRONG for the ground-state frequency.")
print(f"     The FORMULA is correct and gives 3.29e15 Hz.")
print(f"     There's a factor-of-2 error: either the formula or the value.")
print(f"     Most likely: the Z² factor with Z=1 was accidentally applied twice,")
print(f"     or the paper confused 'orbital frequency' (2× ionization frequency)")
print(f"     with ionization energy/h.")

print("\n--- 28. PRODUCT RULE DETAILED CHECK ---")
mu = 1836.15267343
alpha = 1/137.035999084
print(f"  μ × α = {mu * alpha:.8f}")
print(f"  4π × (17/16) = {4*math.pi*17/16:.8f}")
print(f"  Difference: {abs(mu*alpha - 4*math.pi*17/16):.6f}")
print(f"  Relative: {abs(mu*alpha - 4*math.pi*17/16)/(4*math.pi*17/16)*100:.3f}%")
print(f"  ⚠️ 0.35% mismatch is NOT small enough to call this a 'rule'")
print(f"     The paper says 'closes the loop' but 0.35% is 10× worse")
print(f"     than the individual predictions.")

print("\n--- 29. SIGN CONSISTENCY CHECK (§3.4) ---")
print(f"  Paper: 'velocity brackets reduce the instantaneous Weber force'")
print(f"  Weber: F = F_Coulomb × [1 - ṙ²/2c² + r̈r/c²]")
print(f"  Velocity term -ṙ²/2c² is always negative → reduces force ✓")
print(f"  Acceleration term +r̈r/c²: sign depends on sign of r̈")
print(f"     For bound orbits undergoing deceleration at periapsis: r̈ > 0")
print(f"     For acceleration at apoapsis: r̈ < 0")
print(f"  Paper: 'both brackets reduce the force' → acceleration bracket")
print(f"     For helium correction +108: paper says constructive interference")
print(f"     but also says 'reduces force'. This is internally inconsistent.")
print(f"  ⚠️ The sign argument in §3.4 final paragraph needs clarification")

print("\n--- 30. EQUATION (5) VALUE CHECK ---")
a0 = 5.29177210903e-11  # m
r_p = 0.8414e-15  # m
print(f"  a₀/r_p = {a0/r_p:.1f}")
print(f"  Paper claims 62 892")
print(f"  ⚠️ Actual: {a0/r_p:.1f} — Paper rounds to integer, matches")

print("\n--- 31. OVERALL PARAMETER COUNT ---")
print(f"  Claimed: 'no continuously adjustable parameters'")
print(f"  Actual discrete choices made:")
print(f"    1. Base integer = 12  (postulated)")
print(f"    2. Recursive depth = 3  (from quantum numbers)")
print(f"    3. (p,q) = (2,3) for μ  (chosen)")
print(f"    4. (p,q) = (1,1) for α  (chosen)")
print(f"    5. Factor 4π for α  (geometric argument)")
print(f"    6. Factor π in velocity correction  (geometric argument)")
print(f"    7. Factor Z²_He = 4 for proton radius  (chosen)")
print(f"  While none are continuous, items 3,4,7 are discrete choices")
print(f"  with multiple alternatives possible.")
print(f"  ⚠️ This should be more honestly characterized: 'no CONTINUOUS")
print(f"     parameters, but several DISCRETE choices whose justification")
print(f"     is verbal rather than derived.'")

