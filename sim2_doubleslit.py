"""
Simulation 2: Double-Slit Experiment with Stochastic c(x,t)
============================================================
A 2D wave packet φ(x,y,t) propagates through a double-slit aperture in a
medium where c(x,y,t) = c* + δc_stok(x,y,t).

Each realization represents one 'particle'. The interference pattern is
built up particle-by-particle by accumulating |φ|² at a detector screen.

Born rule test: P(y) = ∑_runs |φ(x_screen, y)|² / ∫ |φ|² dy
               should match the analytic double-slit pattern.

Units: normalised so c* = 1, λ = 1, a₀ = λ/(2π).
"""

import numpy as np
import json, time

# ── Grid parameters ───────────────────────────────────────────────────────
NX, NY   = 300, 400
LX, LY   = 15.0, 20.0
dx       = LX / NX
dy       = LY / NY
x        = np.linspace(0, LX, NX)
y        = np.linspace(-LY/2, LY/2, NY)
XX, YY   = np.meshgrid(x, y, indexing='ij')

C_STAR   = 1.0               # mean-field speed (c* from §4.2)
SIGMA_C  = 1e-4 * C_STAR     # stochastic fluctuation amplitude

# Double-slit geometry
X_BARRIER = LX * 0.35        # barrier x-position
SLIT_SEP  = 1.5              # slit centre-to-centre separation d
SLIT_W    = 0.35             # slit half-width
X_SOURCE  = LX * 0.10        # initial wave-packet centre
X_SCREEN  = LX * 0.85        # detector screen

# Wave packet parameters
SIGMA_X   = 0.6              # spatial width (x)
SIGMA_Y   = 2.5              # spatial width (y) — broad to illuminate both slits
K0        = 2 * np.pi / 1.0  # central wavenumber (λ=1)
N_RUNS    = 800              # number of realizations

# ── Barrier mask (1 = open, 0 = barrier) ──────────────────────────────────
def make_barrier():
    """Return transmission mask: 1 in slits, 0 elsewhere at x ≈ X_BARRIER."""
    mask = np.zeros((NX, NY))
    for ix in range(NX):
        if abs(x[ix] - X_BARRIER) < dx * 2:
            for iy in range(NY):
                y_val = y[iy]
                if (abs(y_val - SLIT_SEP/2) < SLIT_W or
                    abs(y_val + SLIT_SEP/2) < SLIT_W):
                    mask[ix, iy] = 1.0
    return mask

barrier_mask = make_barrier()
n_open = int(barrier_mask.sum())

# ── Initial wave packet ────────────────────────────────────────────────────
def initial_packet():
    phi = (np.exp(-((XX - X_SOURCE)**2)/(2*SIGMA_X**2))
         * np.exp(-(YY**2)/(2*SIGMA_Y**2))
         * np.exp(1j * K0 * XX))
    return phi / np.sqrt((np.abs(phi)**2).sum())

# ── Time evolution (explicit FDTD, 2nd order) ─────────────────────────────
def evolve(phi, c2, dt, n_steps):
    """Advance φ using ∂_t φ = c(x,y)² ∇²φ (explicit finite differences)."""
    phi_prev = phi.copy()
    phi_curr = phi.copy()

    for _ in range(n_steps):
        # Laplacian with absorbing boundaries
        lap = np.zeros_like(phi_curr)
        lap[1:-1, 1:-1] = (
            (phi_curr[2:, 1:-1] - 2*phi_curr[1:-1, 1:-1] + phi_curr[:-2, 1:-1]) / dx**2 +
            (phi_curr[1:-1, 2:] - 2*phi_curr[1:-1, 1:-1] + phi_curr[1:-1, :-2]) / dy**2
        )
        phi_new = 2*phi_curr - phi_prev + dt**2 * c2 * lap
        # Apply barrier (zero amplitude in wall)
        # (barrier kills field outside slits at that x-slice)
        ix_bar = np.argmin(np.abs(x - X_BARRIER))
        phi_new[ix_bar, :] *= barrier_mask[ix_bar, :]
        # Absorbing edges
        phi_new[0, :]  = 0; phi_new[-1, :] = 0
        phi_new[:, 0]  = 0; phi_new[:, -1] = 0
        phi_prev = phi_curr
        phi_curr = phi_new

    return phi_curr

# ── Stochastic c(x,y) ─────────────────────────────────────────────────────
rng = np.random.default_rng(0)

def make_c2():
    """c(x,y)² = (C_STAR + δc)² ≈ C_STAR² (1 + 2δc/C_STAR)"""
    delta = SIGMA_C * rng.standard_normal((NX, NY))
    c = C_STAR + delta
    return c**2

# ── Time step (CFL condition) ─────────────────────────────────────────────
dt = 0.35 * min(dx, dy) / C_STAR
N_STEPS = int((LX / C_STAR) / dt * 1.3)   # enough time to reach screen

# ── Run ensemble ──────────────────────────────────────────────────────────
print(f"Double-slit simulation: {N_RUNS} realizations, {N_STEPS} steps each")
print(f"  Grid: {NX}×{NY},  dt={dt:.4f},  T_total={N_STEPS*dt:.2f}")
ix_screen = np.argmin(np.abs(x - X_SCREEN))

intensity_sum = np.zeros(NY)
t0 = time.time()

for run in range(N_RUNS):
    phi0 = initial_packet()
    c2   = make_c2()
    phi  = evolve(phi0, c2, dt, N_STEPS)
    intensity_sum += np.abs(phi[ix_screen, :])**2
    if (run+1) % 100 == 0:
        print(f"  Run {run+1}/{N_RUNS}  ({time.time()-t0:.1f}s)")

print(f"Done in {time.time()-t0:.1f} s")

# ── Analytic double-slit pattern ──────────────────────────────────────────
D = X_SCREEN - X_BARRIER      # source-to-screen distance
lam = 2 * np.pi / K0
theta = np.arctan2(y, D)
# Double-slit: I = cos²(π d sinθ / λ) × sinc²(a sinθ / λ)
phase = np.pi * SLIT_SEP * np.sin(theta) / lam
sinc_arg = np.pi * SLIT_W * np.sin(theta) / lam
sinc_val = np.where(np.abs(sinc_arg) < 1e-10, 1.0, np.sin(sinc_arg)/sinc_arg)
I_analytic = np.cos(phase)**2 * sinc_val**2

# Normalise both to unit area
I_sim = intensity_sum / (intensity_sum.sum() * dy)
I_ana = I_analytic / (I_analytic.sum() * dy)

# ── Compare: fringe positions ─────────────────────────────────────────────
from scipy.signal import find_peaks
peaks_sim, _ = find_peaks(I_sim, height=0.1*I_sim.max(), distance=5)
peaks_ana, _ = find_peaks(I_ana, height=0.1*I_ana.max(), distance=5)

print("\n=== Simulation 2 Results: Double-Slit Interference Pattern ===\n")
lam_eff = 2*np.pi/K0
fringe_spacing_analytic = lam_eff * D / SLIT_SEP
print(f"Analytic fringe spacing Δy = λD/d = {fringe_spacing_analytic:.4f}")

if len(peaks_sim) >= 2:
    fringe_sim = np.mean(np.diff(y[peaks_sim]))
    print(f"Simulated fringe spacing     = {fringe_sim:.4f}")
    err = 100*abs(fringe_sim - fringe_spacing_analytic)/fringe_spacing_analytic
    print(f"Error                        = {err:.2f}%")
else:
    fringe_sim = None
    print("Could not resolve multiple peaks.")

# Born rule: correlation between I_sim and I_ana
corr = np.corrcoef(I_sim, I_ana)[0,1]
print(f"\nPearson correlation (sim vs analytic): r = {corr:.6f}")
print(f"  (r = 1.000 = perfect Born-rule match)")

# Visibility
def visibility(I):
    return (I.max() - I[len(I)//2]) / (I.max() + I[len(I)//2] + 1e-30)

print(f"Fringe visibility (sim):      {visibility(I_sim):.4f}")
print(f"Fringe visibility (analytic): {visibility(I_ana):.4f}")

# Save
results = {
    "simulation": "Double-slit with stochastic c(x,t)",
    "parameters": {
        "N_runs": N_RUNS, "slit_separation_a0": SLIT_SEP,
        "slit_width_a0": SLIT_W, "sigma_c_rel": SIGMA_C/C_STAR,
        "lambda": lam
    },
    "fringe_spacing_analytic": fringe_spacing_analytic,
    "fringe_spacing_sim": float(fringe_sim) if fringe_sim else None,
    "fringe_error_pct": float(err) if fringe_sim else None,
    "pearson_correlation": float(corr),
    "visibility_sim": float(visibility(I_sim)),
    "visibility_analytic": float(visibility(I_ana)),
    "y_grid": y.tolist()[::4],
    "I_sim": I_sim.tolist()[::4],
    "I_analytic": I_ana.tolist()[::4]
}
with open("sim2_results.json", "w") as f:
    json.dump(results, f, indent=2)
print("\nResults saved to sim2_results.json")
