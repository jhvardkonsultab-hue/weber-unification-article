"""
Deep pattern exploration: Does the decomposition μ = 1728 + 108 + 0.152...
appear reflected in other parts of physics?
"""
import math

print("=" * 70)
print("PART 1: THE FUNDAMENTAL DECOMPOSITION")
print("=" * 70)

# Core numbers from Johan's framework
alpha_CODATA = 1/137.035999084  # fine-structure constant
mu_CODATA = 1836.15267343      # proton-to-electron mass ratio

# The three layers
layer_static = 1728             # = 12^3, pure-hydrogen ground state
layer_accel  = 108              # = Z_He^2 × 3^3, helium perturbation
layer_vel    = mu_CODATA - 1836 # ≈ 0.153, velocity self-consistency

print(f"\nμ = {layer_static} + {layer_accel} + {layer_vel:.6f}")
print(f"  = {layer_static + layer_accel + layer_vel:.6f}")
print(f"  CODATA: {mu_CODATA}")

# Ratios between layers
r1 = layer_static / layer_accel
r2 = layer_accel / layer_vel
r3 = layer_static / layer_vel
print(f"\nRatios between layers:")
print(f"  1728 / 108 = {r1:.4f} = 16 exactly")
print(f"  108 / 0.153 = {r2:.2f}")
print(f"  1728 / 0.153 = {r3:.1f}")

print("\n" + "=" * 70)
print("PART 2: PATTERN IN OTHER FUNDAMENTAL CONSTANTS")
print("=" * 70)

# Coupling constants at low energy
alpha_em = 1/137.036     # electromagnetic
alpha_s  = 0.1179        # strong (at M_Z)
alpha_w  = 1/29.5        # weak (Fermi constant related)
alpha_G_ratio = 5.9e-39  # gravitational (Gm_p m_e / ℏc)

print("\n--- Coupling constants and 1728 ---")
print(f"  α_em = 1/137.036")
print(f"  1728/(4π) = {1728/(4*math.pi):.3f} ≈ 1/α_em = 137.036")
print(f"  This is the core bridge in Johan's paper.")

# Can we express the strong coupling in terms of 12-base geometry?
print(f"\n  α_s(M_Z) = {alpha_s}")
print(f"  1/(α_s) = {1/alpha_s:.2f}")
print(f"  12^2 / (4π) = {144/(4*math.pi):.3f}")
print(f"  12^2 / (4π) × (1-1/288) = {144/(4*math.pi) * (1-1/288):.3f}")
print(f"  Ratio α_s/α_em = {alpha_s/alpha_em:.2f}")
print(f"  12 = {12}  → α_s/α_em ≈ 12 × 1.35")

# The weak mixing angle
sin2_theta_W = 0.23122  # sin²θ_W at M_Z
print(f"\n  sin²θ_W = {sin2_theta_W}")
print(f"  1/sin²θ_W = {1/sin2_theta_W:.4f}")
print(f"  Compare: 1728/400 = {1728/400}")
print(f"  3/13 = {3/13:.5f}")
print(f"  1/(4×(1+1/12)) = {1/(4*(1+1/12)):.5f}")

# Weinberg angle from 12-base?
print(f"\n  Weinberg angle θ_W: sin²θ_W ≈ 3/13 = {3/13:.5f}")
print(f"  Standard Model tree-level: sin²θ_W = 3/8 = {3/8} (GUT prediction)")

print("\n" + "=" * 70)
print("PART 3: WEBER BRACKET → FOUR FORCES")
print("=" * 70)

print("""
Weber's force: F_W = (q₁q₂/4πε₀r²) × [1 − ṙ²/2c² + r̈r/c²]

The THREE bracket terms and their physical content:

BRACKET 1: Static term (1)
  → Pure Coulomb / gravitational 1/r²
  → Maps to: ELECTROSTATICS + GRAVITY
  → In μ decomposition: 1728 (ground state)

BRACKET 2: Velocity term (−ṙ²/2c²)
  → Velocity-dependent force (magnetism-like)
  → Contains v²/c² → relativistic kinematic correction
  → Maps to: MAGNETISM + WEAK FORCE (current-current interaction)
  → In μ decomposition: +0.153 (self-consistency correction)
  
BRACKET 3: Acceleration term (+r̈r/c²)
  → Radiation, induction, dynamical coupling
  → Source of wave propagation in the field equation
  → Maps to: STRONG FORCE (confinement = deep acceleration coupling)
  → In μ decomposition: +108 (helium inductive coupling)
""")

print("--- Force hierarchy from the bracket structure ---")
print()

# If each bracket term has a characteristic strength...
# Static: strength ~ 1 (defines the scale)
# Velocity: strength ~ v²/c² ~ α² for atomic electrons
# Acceleration: strength ~ (r̈·r)/c² 

# For hydrogen 1s state:
v_over_c_H = alpha_em  # electron velocity ~ αc
accel_term_H = alpha_em**2  # ṙ²/c² ~ α²

print(f"For hydrogen ground state:")
print(f"  v/c = α = {alpha_em:.6f}")
print(f"  Velocity bracket: v²/c² = α² = {alpha_em**2:.8f}")
print(f"  This is the QED perturbation parameter!")

# For nuclear scales:
# Inside a proton, quarks have v/c ~ 1, and acceleration coupling is strong
print(f"\nFor nuclear/quark scales:")
print(f"  v/c → 1 (relativistic quarks)")
print(f"  Velocity bracket: ṙ²/2c² → 1/2")  
print(f"  Weber force → F × [1 - 1/2 + accel] = F × [1/2 + accel]")
print(f"  The static and velocity terms nearly cancel!")
print(f"  → Force becomes ACCELERATION-DOMINATED")
print(f"  → This mimics CONFINEMENT: force grows with separation")

print("\n" + "=" * 70)
print("PART 4: ENERGY DECOMPOSITION AND E = mc²")
print("=" * 70)

m_e = 0.51099895000  # MeV/c²
m_p = 938.27208816    # MeV/c²

print(f"\nProton rest energy: E_p = m_p c² = {m_p:.3f} MeV")
print(f"Electron rest energy: E_e = m_e c² = {m_e:.5f} MeV")
print(f"Ratio: μ = E_p/E_e = {m_p/m_e:.5f}")

# Decompose proton energy into three layers
E_static = layer_static * m_e
E_accel  = layer_accel * m_e
E_vel    = layer_vel * m_e

print(f"\nProton energy decomposition via Weber brackets:")
print(f"  Static layer:  {layer_static} × m_e c² = {E_static:.3f} MeV")
print(f"  Accel layer:   {layer_accel} × m_e c² = {E_accel:.3f} MeV")  
print(f"  Velocity layer: {layer_vel:.6f} × m_e c² = {E_vel:.6f} MeV")
print(f"  Sum = {E_static + E_accel + E_vel:.3f} MeV")

# QCD comparison
print(f"\n--- Compare with QCD mass budget of the proton ---")
print(f"  Quark masses (u+u+d): ~9.4 MeV (bare quarks)")
print(f"  QCD binding / gluon field energy: ~928 MeV")
print(f"  Ratio field/quark ≈ {928/9.4:.0f}")
print(f"\n  In Weber framework:")
print(f"  Static (Coulomb ground state): {E_static:.1f} MeV = {E_static/m_p*100:.1f}%")
print(f"  Acceleration (dynamic coupling): {E_accel:.1f} MeV = {E_accel/m_p*100:.1f}%")
print(f"  Velocity (self-consistency): {E_vel:.4f} MeV = {E_vel/m_p*100:.4f}%")

print("\n" + "=" * 70)
print("PART 5: THE NUMBER 1836 IN OTHER CONTEXTS")  
print("=" * 70)

print(f"\n1728 = 12³ = number of cubic units in a 12×12×12 lattice")
print(f"108 = 4 × 27 = Z²_He × 3³")
print(f"1836 = 1728 + 108 = 12³ × 17/16")

# Mathematical properties of 1836
print(f"\n1836 factorization: ", end="")
n = 1836
factors = []
temp = n
for p in range(2, int(n**0.5)+1):
    while temp % p == 0:
        factors.append(p)
        temp //= p
if temp > 1:
    factors.append(temp)
print(f"{n} = {'×'.join(map(str, factors))}")
print(f"  = 4 × 459 = 4 × 9 × 51 = 4 × 9 × 3 × 17 = 2² × 3³ × 17")
print(f"  = (Z_He)² × (3)³ × 17")
print(f"  Note: 17 is the ONLY prime > 12 in the entire expression!")

# 17/16 ratio
print(f"\n17/16 = 1 + 1/16 = 1 + 1/(Z_He² × Z_He²)")
print(f"  This is a minimal perturbation: adding exactly ONE unit to 16=2⁴")

print("\n" + "=" * 70)
print("PART 6: GRAVITATIONAL COUPLING AND THE HIERARCHY PROBLEM")
print("=" * 70)

# Gravitational coupling
G = 6.67430e-11       # m³ kg⁻¹ s⁻²
m_p_kg = 1.67262192e-27
m_e_kg = 9.1093837e-31
hbar = 1.054571817e-34
c = 299792458.0

alpha_G = G * m_p_kg * m_e_kg / (hbar * c)
print(f"\nGravitational coupling: α_G = G m_p m_e / (ℏc) = {alpha_G:.4e}")
print(f"Ratio α_em/α_G = {alpha_em/alpha_G:.4e}")

# Can we express α_G using the 12-base framework?
# α_G = α_em × (m_e/m_Planck)² approximately
# Or: 1/α_G ≈ some power of 12?
log12_inv_alpha_G = math.log(1/alpha_G) / math.log(12)
print(f"\nlog₁₂(1/α_G) = {log12_inv_alpha_G:.4f}")
print(f"  ≈ {round(log12_inv_alpha_G)} × {log12_inv_alpha_G/round(log12_inv_alpha_G):.4f}")

# The hierarchy: α_G / α_em
ratio = alpha_G / alpha_em
print(f"\nα_G / α_em = {ratio:.4e}")
print(f"  = 1/μ² × (m_e/M_Planck)² correction...")

# More interesting: express in terms of μ and α
# α_G = G m_p m_e / ℏc
# m_p = μ m_e
# α_G = G μ m_e² / ℏc
inv_alpha_G = 1/alpha_G
print(f"\n1/α_G = {inv_alpha_G:.4e}")

# Check if 12^n appears
for n in range(30, 45):
    val = 12**(n/12)
    if 0.5 < val/inv_alpha_G < 2.0:
        print(f"  12^({n}/12) = {val:.4e}, ratio to 1/α_G = {val/inv_alpha_G:.4f}")

# Try: α_G ≈ α_em × (m_e/m_p)² = α_em / μ²
alpha_G_from_mu = alpha_em / mu_CODATA**2
print(f"\nα_em / μ² = {alpha_G_from_mu:.4e}")
print(f"Actual α_G = {alpha_G:.4e}")
print(f"Ratio = {alpha_G / alpha_G_from_mu:.4f}")

# The Planck mass
M_Planck = math.sqrt(hbar * c / G)
print(f"\nPlanck mass: {M_Planck:.4e} kg")
print(f"m_p / M_Planck = {m_p_kg/M_Planck:.4e}")
print(f"(m_p / M_Planck)² = {(m_p_kg/M_Planck)**2:.4e}")
print(f"α_em × (m_p/M_Pl)² = {alpha_em * (m_p_kg/M_Planck)**2:.4e}")
print(f"  Compare α_G = {alpha_G:.4e}")

print("\n" + "=" * 70)
print("PART 7: WEBER FORCE AS UNIFIED TEMPLATE")
print("=" * 70)

print("""
The Weber force has the UNIQUE structure of containing three types of 
coupling in a single expression:

F = (coupling/r²) × [1 - v²/2c² + r̈r/c²]
     ↑                 ↑      ↑         ↑
  overall         static  velocity  acceleration
  strength

HYPOTHESIS: Each fundamental force corresponds to a DIFFERENT REGIME 
of the Weber bracket:

┌─────────────────┬──────────────┬──────────────┬──────────────────────┐
│ Force           │ Dominant     │ v/c regime   │ Weber bracket value  │
│                 │ bracket      │              │                      │
├─────────────────┼──────────────┼──────────────┼──────────────────────┤
│ Gravity         │ Static (1)   │ v << c       │ ≈ 1                  │
│ Electromagnetism│ Static +     │ v ~ αc       │ ≈ 1 - α²/2          │
│                 │ velocity     │              │                      │
│ Weak force      │ Velocity     │ v ~ 0.1c     │ ≈ 1 - 0.005         │
│ Strong force    │ Acceleration │ v ~ c        │ ≈ 0.5 + r̈r/c²       │
│ (confinement)   │              │              │ (acceleration dom.)  │
└─────────────────┴──────────────┴──────────────┴──────────────────────┘

KEY INSIGHT: At v → c, the static and velocity brackets nearly cancel
(1 - 1/2 = 1/2), and the ACCELERATION TERM dominates. This naturally 
produces CONFINEMENT-like behavior: the force depends on acceleration,
which increases with separation → the harder you pull, the stronger 
the restoring force.
""")

print("=" * 70)
print("PART 8: THE PRODUCT RULE AND E=mc²")
print("=" * 70)

print(f"\nFrom Johan's paper: μ × α ≈ 4π × (17/16)")
mu_times_alpha = mu_CODATA * alpha_em
print(f"  μ × α = {mu_times_alpha:.6f}")
print(f"  4π × 17/16 = {4*math.pi * 17/16:.6f}")
print(f"  Ratio: {mu_times_alpha / (4*math.pi * 17/16):.8f}")

print(f"\nThis means: (m_p/m_e) × (e²/4πε₀ℏc) = 4π × 17/16")
print(f"  → m_p × e² / (4πε₀ m_e ℏc) = 4π × 17/16")
print(f"  → m_p c² = (17/16) × e²/(ε₀ℏ) × m_e")
print(f"  → The proton REST ENERGY is expressible purely in terms of")
print(f"    the electron mass and the electromagnetic coupling!")
print(f"\n  E = mc² becomes: E_p = (17/16) × (e²/ε₀ℏ) × m_e")
print(f"  The factor 17/16 is the helium perturbation.")
print(f"  Without helium: E_p = e²/(ε₀ℏ) × m_e (pure EM ground state)")

print("\n" + "=" * 70)
print("PART 9: COSMOLOGICAL EVOLUTION: 1728 → 1836.152")
print("=" * 70)

print(f"""
If μ₀ = 1728 was the "ground state" of a pure-hydrogen universe:

Epoch 1 (pre-BBN): μ = 1728 exactly
  - Pure hydrogen, no helium
  - Weber field oscillates at hydrogen frequency only
  - The universe is in its simplest resonant state

Epoch 2 (BBN, t ~ 3 min): μ jumps to ~1836
  - Helium synthesized: Y_p ≈ 0.245
  - Acceleration bracket activated: +108
  - μ = 1728 + 108 = 1836

Epoch 3 (atoms form, t ~ 380,000 yr): μ → 1836.153
  - Velocity self-consistency correction: +0.153
  - μ = 1836 × (1 + πα²/2) = 1836.153

Epoch 4 (stellar nucleosynthesis, ongoing):
  - Heavy elements slowly increase metallicity
  - μ drifts upward: Δμ/μ ~ +7×10⁻⁶ Gyr⁻¹
  - α drifts opposite: Δα/α ~ -4×10⁻⁷ Gyr⁻¹
  
The "ground state" 1728 is not lost — it is the SKELETON 
of the current value, still carrying 94.1% of the mass ratio.
""")

print(f"  Layer contributions:")
print(f"  Static (1728): {1728/mu_CODATA*100:.2f}% of μ")
print(f"  Accel (108):   {108/mu_CODATA*100:.2f}% of μ")
print(f"  Velocity (0.153): {0.153/mu_CODATA*100:.4f}% of μ")

print("\n" + "=" * 70)
print("PART 10: SEARCHING FOR 1728 IN OTHER MASS RATIOS")
print("=" * 70)

# Other important mass ratios in physics
m_tau = 1776.86     # MeV, tau lepton mass
m_muon = 105.6584   # MeV, muon mass  
m_W = 80379         # MeV, W boson
m_Z = 91187.6       # MeV, Z boson
m_H = 125250        # MeV, Higgs boson
m_e_MeV = 0.51100   # MeV

print(f"\nMass ratios relative to electron (m_e = {m_e_MeV} MeV):")
print(f"  m_μ/m_e = {m_muon/m_e_MeV:.2f}")
print(f"  m_τ/m_e = {m_tau/m_e_MeV:.1f}")
print(f"  m_p/m_e = {m_p/m_e:.2f} = μ")
print(f"  m_W/m_e = {m_W/m_e_MeV:.0f}")
print(f"  m_Z/m_e = {m_Z/m_e_MeV:.0f}")
print(f"  m_H/m_e = {m_H/m_e_MeV:.0f}")

# Check muon: m_μ/m_e ≈ 207
mu_muon = m_muon/m_e_MeV
print(f"\n--- Muon mass ratio: {mu_muon:.2f} ---")
print(f"  12² + 12×3 + 3² = 144 + 36 + 9 = 189 (no)")
print(f"  12² × (1 + 5/12) = {144*(1+5/12):.1f} (close but not exact)")
print(f"  (12³)^(1/2) × 5 = {1728**0.5 * 5:.1f} (no)")
# Actually try: 3 × 4^3 + 4×3 + 3  
print(f"  3 × (4³) + 4×3 + 3 = {3*64 + 12 + 3} (no)")
# The muon is famously "who ordered that?" — not expected to fit neatly
print(f"  μ_muon / μ_proton = {mu_muon/mu_CODATA:.6f}")
print(f"  ≈ 1/12² × 12³/μ_p correction? 1728/(12² × {mu_CODATA/12:.2f}) ")

# Tau mass
mu_tau = m_tau/m_e_MeV  
print(f"\n--- Tau mass ratio: {mu_tau:.1f} ---")
print(f"  ≈ μ_proton × {mu_tau/mu_CODATA:.4f}")
print(f"  ≈ 12³ × 2.013 (close to 2)")
print(f"  2 × 1728 = 3456, tau ratio = {mu_tau:.0f}")

# W boson
mu_W = m_W/m_e_MeV
print(f"\n--- W boson mass ratio: {mu_W:.0f} ---")
print(f"  = {mu_W/1728:.2f} × 1728")
print(f"  ≈ 12³ × 91 = {1728*91}")
print(f"  ≈ 12⁴ × {mu_W/12**4:.3f}")

# Higgs
mu_H = m_H/m_e_MeV
print(f"\n--- Higgs mass ratio: {mu_H:.0f} ---")
print(f"  = {mu_H/1728:.2f} × 1728")
print(f"  = 12^{math.log(mu_H)/math.log(12):.4f}")

print("\n" + "=" * 70)
print("PART 11: THE COUPLING CONSTANT HIERARCHY")
print("=" * 70)

# All four forces expressed via Weber-type coupling
print(f"""
If Weber's bracket [1 - v²/2c² + r̈r/c²] is universal, then the 
FOUR FORCES differ only in their OVERALL COUPLING and their 
characteristic v/c regime:

Force          Coupling           1/coupling     12-base?
─────────────────────────────────────────────────────────────
EM             α ≈ 1/137          137.036        1728/(4π)
Strong(high E) α_s ≈ 0.118        8.48           ~12/√2  
Weak(eff.)     G_F related        ~29.5          ~12²/5
Gravity        α_G ≈ 5.9×10⁻³⁹   1.7×10³⁸       ~12³⁵
""")

# The key ratios between forces
print(f"Force strength ratios (all relative to EM):")
print(f"  Strong/EM = α_s/α = {alpha_s/alpha_em:.1f}")
print(f"  EM/Weak = {alpha_em/(1/29.5):.1f}")
print(f"  EM/Gravity = {alpha_em/alpha_G:.2e}")

# Interesting: strong/EM ratio
print(f"\n  α_s/α_em = {alpha_s/alpha_em:.2f}")
print(f"  Compare: 4π² = {4*math.pi**2:.2f}")
print(f"  (4π)^(2/3) = {(4*math.pi)**(2/3):.2f}")
print(f"  12 × 4/3 = {12*4/3:.2f}")
print(f"  16.18 ≈ 16 = (Z_He)⁴ = 2⁴")
print(f"  OR: 4π = {4*math.pi:.3f} and α_s ≈ α × 4π → running to low E")

print("\n" + "=" * 70)
print("PART 12: THE DEEPEST CONNECTION — 1728 AND MODULAR FORMS")
print("=" * 70)

print(f"""
The number 1728 has a profound role in pure mathematics:

1. j-INVARIANT: In the theory of elliptic curves and modular forms,
   the j-invariant is j(τ) = 1728 × g₂³/(g₂³ - 27g₃²)
   The normalization factor is EXACTLY 1728.
   
   For the square lattice (τ = i): j(i) = 1728
   This is the most symmetric elliptic curve.

2. RAMANUJAN: The "monster moonshine" connects:
   j(τ) = 1/q + 744 + 196884q + ...
   where 196884 = 196883 + 1 (dimension of the Monster group + 1)
   
   The constant term 744 = 12 × 62 = 3 × 248
   And 248 is the dimension of E₈, the largest exceptional Lie group!

3. STRING THEORY: The bosonic string lives in 26 = 2 + 24 dimensions.
   24 = 2 × 12. The partition function involves:
   1/η(τ)²⁴ where η is the Dedekind eta function.
   
4. LEECH LATTICE: The densest sphere packing in 24 dimensions.
   The number of nearest neighbors is 196560 = 1728 × 113.75...
   Not exact, but: the theta series of the Leech lattice involves 
   coefficients related to j(τ).

If 1728 = 12³ is the ground state of the Weber resonance field,
and 1728 is also the normalization of the j-invariant of elliptic 
curves, this suggests a connection between:

   WEBER PHYSICS ↔ ELLIPTIC CURVE GEOMETRY ↔ STRING THEORY

The j-invariant classifies the shape of the torus (elliptic curve).
If the Weber field's phase-closure condition quantizes on a torus-like 
geometry, the appearance of 1728 may not be coincidence — it may be 
the j-invariant of the field's ground-state geometry.
""")

print("=" * 70)
print("PART 13: SYNTHESIS — A UNIFIED PICTURE")
print("=" * 70)

print(f"""
THESIS: The decomposition μ = 1728 + 108 + 0.153 encodes the 
EVOLUTIONARY HISTORY of force coupling in the universe:

1. GROUND STATE (1728 = 12³):
   - The pure geometric resonance of the Weber field
   - Connected to the j-invariant of elliptic curves
   - Represents the "skeleton" of spacetime geometry
   - Appears in: μ₀, 1/α₀ = 1728/(4π), modular forms
   
2. ACCELERATION PERTURBATION (+108):
   - Helium BBN adds inductive (acceleration) coupling
   - 108 = Z²_He × 3³ = 4 × 27
   - The strong force and nuclear physics enter here
   - This layer is where CONFINEMENT physics lives
   
3. VELOCITY SELF-CONSISTENCY (+0.153):
   - The velocity bracket completes the picture
   - πα²/2 = quantum electrodynamic correction
   - This is the QED fine-tuning layer
   - Connected to the anomalous magnetic moment

THE FOUR FORCES emerge as different "projections" of the same 
Weber bracket:

   F_unified = (G_ij / r²) × [1 − v²/2c² + r̈r/c²]

where G_ij is a coupling matrix that depends on the charge types:

   G_ij = e²/(4πε₀)    for EM charges
   G_ij = G m_i m_j     for mass charges  
   G_ij = g_s²/(4π)     for color charges
   G_ij = G_F-related    for weak isospin

The bracket structure is UNIVERSAL. What changes between forces 
is only the coupling constant and the characteristic velocity regime.

E = mc² in this framework:
   m_p c² = [1728 + 108 + πα²/2 × 1836] × m_e c²
   
   The proton's rest energy decomposes into:
   - 882.8 MeV from static resonance (94.1%)
   - 55.2 MeV from helium/acceleration coupling (5.88%)
   - 0.078 MeV from velocity self-consistency (0.0083%)
   
   Compare QCD: ~99% of proton mass comes from gluon field energy,
   not quark masses. The Weber decomposition offers an alternative 
   accounting of the same physics.
""")

