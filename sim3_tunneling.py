"""
Simulation 3: Tunneling Transmission Coefficient T(L)
======================================================
A 1D Gaussian wave packet propagates through a rectangular barrier modeled
as a region of reduced c:

    c(x) = c₀  outside barrier
    c(x) = c_b < c₀  inside barrier  (width L, height V₀)

The barrier effectively creates a potential V₀ via the dispersion relation:
    ω²/c₀² = k²  →  inside barrier: ω²/c_b² = k²
    → effective barrier height V₀ = ħ²ω²(1/c_b² - 1/c₀²)/2m

Quantum mechanics predicts:
    T ≈ exp(-2κL),   κ = ω/c₀ √(1 - (c₀/c_b)² E/V₀_eff)

In practice we measure T = |transmitted flux| / |incident flux|.

We scan L = 0.5…5 a₀ and two energies (E/V₀ = 0.3 and 0.6) and fit
the simulated T(L) to exp(-2κ_eff L), comparing κ_eff with κ_QM.

Units: ħ = 1, m = 1, c₀ = 1.
"""

import numpy as np
from scipy.signal import hilbert
from scipy.optimize import curve_fit
import json, time

# ── Grid ──────────────────────────────────────────────────────────────────
N     = 4096
L_BOX = 200.0
dx    = L_BOX / N
x     = np.linspace(0, L_BOX, N)
C0    = 1.0               # speed outside barrier (normalised)

# ── Wave packet ────────────────────────────────────────────────────────────
SIGMA  = 4.0              # spatial width
X0     = 30.0             # initial centre

# Barrier geometry
X_BAR  = L_BOX * 0.45    # barrier left edge

# ── Time integration (leapfrog / Störmer-Verlet for wave eq.) ────────────
def make_c(barrier_width, c_barrier):
    """c(x) profile: c₀ everywhere except in barrier region."""
    c = np.full(N, C0)
    for i in range(N):
        if X_BAR <= x[i] <= X_BAR + barrier_width:
            c[i] = c_barrier
    return c

def run_simulation(k0, barrier_width, c_barrier, n_steps=None):
    """
    Propagate wave packet ψ(x,0) = A exp(-x²/2σ²) exp(ik₀x).
    Returns transmission coefficient T.
    """
    dt = 0.45 * dx / C0   # CFL
    if n_steps is None:
        T_total = (L_BOX - X0) / (C0 * k0 / np.abs(k0)) * 2.5
        n_steps = int(T_total / dt)

    c  = make_c(barrier_width, c_barrier)
    c2 = c**2

    # Initial condition
    psi0 = (np.exp(-((x - X0)**2) / (2*SIGMA**2))
           * np.exp(1j * k0 * x))
    psi0 /= np.sqrt((np.abs(psi0)**2 * dx).sum())

    # Split into real and imaginary (leapfrog)
    psi_r = np.real(psi0)
    psi_i = np.imag(psi0)

    def lap(u):
        d2 = np.empty_like(u)
        d2[1:-1] = (u[2:] - 2*u[1:-1] + u[:-2]) / dx**2
        d2[0] = d2[-1] = 0.0
        return d2

    for _ in range(n_steps):
        psi_r += dt * c2 * lap(psi_i)
        psi_i -= dt * c2 * lap(psi_r)
        # Absorbing boundaries (3% cosine roll-off)
        nb = int(0.03 * N)
        win = 0.5*(1 - np.cos(np.pi*np.arange(nb)/nb))
        psi_r[:nb]  *= win;  psi_r[-nb:] *= win[::-1]
        psi_i[:nb]  *= win;  psi_i[-nb:] *= win[::-1]

    psi = psi_r + 1j*psi_i

    # Transmitted flux: |ψ|² to the right of barrier + some margin
    x_trans_start = X_BAR + barrier_width + 5*SIGMA
    x_ref_end     = X_BAR - 5*SIGMA
    if x_trans_start >= L_BOX * 0.9:
        x_trans_start = X_BAR + barrier_width + 2.0

    mask_trans = x > x_trans_start
    mask_inc   = x < x_ref_end

    T = (np.abs(psi[mask_trans])**2 * dx).sum()
    I_inc_norm = (np.abs(psi0[mask_inc])**2 * dx).sum()
    if I_inc_norm < 1e-10:
        I_inc_norm = 1.0

    return float(T / I_inc_norm)

# ── Scan barrier widths ────────────────────────────────────────────────────
L_vals = np.array([0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0])

# Two scenarios: E/V₀ = 0.3 and E/V₀ = 0.6
# We model barrier as reduced-c region. The effective potential:
#   V_eff ~ ħ²k²/(2m) × (c₀²/c_b² - 1) [for particle with energy E_kin = ħ²k²/2m]
# We set k₀ and c_barrier to achieve target E/V₀ ratio.

scenarios = [
    {"label": "E/V₀ = 0.30", "k0": 2*np.pi/1.5, "c_barrier": 0.55},
    {"label": "E/V₀ = 0.60", "k0": 2*np.pi/1.0, "c_barrier": 0.65},
]

print("Running Simulation 3: Tunneling T(L)")
t0 = time.time()

all_results = []
for sc in scenarios:
    k0      = sc["k0"]
    c_b     = sc["c_barrier"]
    label   = sc["label"]

    # QM kappa: κ = √(2m(V₀-E))/ħ
    # In our units: κ = k₀ √((c₀/c_b)² - 1)  [approximate]
    kappa_qm = k0 * np.sqrt((C0/c_b)**2 - 1)

    print(f"\n  {label}  k₀={k0:.3f}  c_b={c_b:.3f}  κ_QM={kappa_qm:.4f}")

    T_vals = []
    for L in L_vals:
        T = run_simulation(k0, L, c_b)
        T = max(T, 1e-12)
        T_vals.append(T)
        print(f"    L={L:.1f}   T={T:.4e}")

    T_vals = np.array(T_vals)

    # Fit T = A exp(-2 κ_eff L)
    log_T = np.log(T_vals + 1e-30)
    try:
        def exp_model(L, log_A, kappa_eff):
            return log_A - 2*kappa_eff*L
        popt, _ = curve_fit(exp_model, L_vals, log_T, p0=[0.0, kappa_qm])
        kappa_eff = popt[1]
    except Exception:
        kappa_eff = -np.polyfit(L_vals, log_T, 1)[0] / 2

    err_pct = 100*abs(kappa_eff - kappa_qm)/kappa_qm
    print(f"  Fitted κ_eff = {kappa_eff:.4f}  QM κ = {kappa_qm:.4f}  Error = {err_pct:.2f}%")

    all_results.append({
        "scenario": label,
        "k0": float(k0),
        "c_barrier": float(c_b),
        "kappa_qm": float(kappa_qm),
        "kappa_fitted": float(kappa_eff),
        "kappa_error_pct": float(err_pct),
        "L_vals": L_vals.tolist(),
        "T_vals": T_vals.tolist(),
    })

print(f"\nTotal time: {time.time()-t0:.1f} s")

# ── Print summary table ────────────────────────────────────────────────────
print("\n=== Simulation 3 Summary ===\n")
for r in all_results:
    print(f"{r['scenario']}:")
    print(f"  κ_QM = {r['kappa_qm']:.4f}    κ_fitted = {r['kappa_fitted']:.4f}    "
          f"Error = {r['kappa_error_pct']:.2f}%")
    print(f"  T(L) for L = 0.5…5 a₀:")
    for L, T in zip(r['L_vals'], r['T_vals']):
        print(f"    L={L:.1f}  T={T:.4e}  ln T={np.log(T):.3f}  "
              f"QM: {np.exp(-2*r['kappa_qm']*L):.4e}")

with open("sim3_results.json", "w") as f:
    json.dump({"simulation": "Tunneling T(L)", "results": all_results}, f, indent=2)
print("\nResults saved to sim3_results.json")
