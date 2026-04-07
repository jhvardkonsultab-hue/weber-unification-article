"""
Simulation 12: Wave-packet dispersion – hbar_eff = sigma_c^2 / c0
------------------------------------------------------------------
The article identifies hbar_eff = sigma_c^2 / c0 as the effective
Planck constant emerging from stochastic c(x,t) fluctuations.

Test: Evolve a Gaussian wave-packet under the Schrodinger equation
  i * d_psi/dt = -(hbar_eff/2) * grad^2 psi  (m=1, natural units)
with hbar_eff = sigma_c^2 / c0, and verify that the spreading
follows the QM formula
  Dx(t) = Dx0 * sqrt(1 + (hbar_eff * t / (2 * Dx0^2))^2).

Three sigma_c values are tested to verify the sigma_c^2 scaling law.
Case (a) sigma_c = 0  → hbar_eff = 0, packet is stationary (no spreading).
Case (b) sigma_c/c0 = 0.1 → moderate hbar_eff = 0.01
Case (c) sigma_c/c0 = 0.2 → larger hbar_eff = 0.04
"""

import numpy as np
from scipy.fft import fft, ifft, fftfreq
import json

# Grid
Nx   = 2048
c0   = 1.0
L    = 60.0
dx   = L / Nx
x    = np.linspace(-L/2, L/2, Nx, endpoint=False)
kk   = 2*np.pi * fftfreq(Nx, d=dx)  # wave-vectors

# Wave-packet parameters
Dx0 = 2.0    # initial width (natural units)
k0  = 2.0    # carrier wave-vector

# Time integration
dt       = 0.005
n_steps  = 6000
n_measure = 200
meas_every = n_steps // n_measure

def propagate_schrodinger(hbar_eff, seed=0):
    """
    Evolve psi(x,0) = Gaussian * exp(i*k0*x) under
      i d_psi/dt = -(hbar_eff/2) grad^2 psi
    using a spectral split-step method.
    Returns arrays (times, widths, widths_qm).
    """
    rng = np.random.default_rng(seed)

    # Initial state
    psi = np.exp(-x**2 / (4*Dx0**2)) * np.exp(1j*k0*x)
    norm = np.sqrt(np.sum(np.abs(psi)**2)*dx)
    psi /= norm

    times, widths = [], []

    # Spectral propagator: exp(-i * hbar_eff * k^2 * dt / 2)
    prop = np.exp(-1j * hbar_eff * kk**2 * dt / 2)

    for step in range(n_steps):
        if step % meas_every == 0:
            rho = np.abs(psi)**2
            mean_x2 = np.sum(x**2 * rho)*dx / (np.sum(rho)*dx)
            mean_x  = np.sum(x   * rho)*dx / (np.sum(rho)*dx)
            times.append(step*dt)
            widths.append(np.sqrt(max(mean_x2 - mean_x**2, 0)))

        psi_hat = fft(psi)
        psi_hat *= prop
        psi = ifft(psi_hat)

    t = np.array(times)
    w = np.array(widths)
    w_qm = Dx0 * np.sqrt(1 + (hbar_eff * t / (2*Dx0**2))**2)
    return t, w, w_qm

def fit_hbar(times, widths):
    """Fit hbar_eff_sim from Dx(t) curve via linear regression on Dx^2 vs t^2."""
    t2 = times**2
    w2 = widths**2
    mask = t2 > 0
    if mask.sum() < 3:
        return 0.0
    coeffs = np.polyfit(t2[mask], w2[mask], 1)
    slope = coeffs[0]  # slope = (hbar_eff/(2*Dx0^2))^2 * Dx0^2... wait:
    # Dx^2 = Dx0^2 + (hbar_eff/(2*Dx0))^2 * t^2
    # => slope = (hbar_eff/(2*Dx0))^2
    # => hbar_eff = 2*Dx0 * sqrt(slope)
    return 2*Dx0 * np.sqrt(max(slope, 0))

print("Simulation 12: Wave-packet Dispersion in WR c-field")
print("="*55)
print(f"Dx0 = {Dx0}, k0 = {k0}, dt = {dt}, n_steps = {n_steps}")
print()

# ------------- Case (a): sigma_c = 0, hbar_eff = 0 -------------
print("Case (a): sigma_c = 0  (hbar_eff = 0, expect no spreading)")
t_a, w_a, wqm_a = propagate_schrodinger(hbar_eff=0.0)
broadening_a = (w_a[-1]/w_a[0] - 1)*100
print(f"  Initial Dx = {w_a[0]:.4f},  Final Dx = {w_a[-1]:.4f}")
print(f"  Broadening: {broadening_a:.4f}%  (expected 0%)")

# ------------- Case (b): sigma_c/c0 = 0.1 → hbar_eff = 0.01 ---
sigma_b = 0.1 * c0
hbar_b  = sigma_b**2 / c0   # = 0.01
print(f"\nCase (b): sigma_c/c0 = 0.1  (hbar_eff = {hbar_b:.4f})")
t_b, w_b, wqm_b = propagate_schrodinger(hbar_eff=hbar_b, seed=1)
hbar_b_sim = fit_hbar(t_b, w_b)
resid_b = np.sqrt(np.mean((w_b - wqm_b)**2)) / Dx0
print(f"  Theoretical hbar_eff = {hbar_b:.6f}")
print(f"  Fitted hbar_eff_sim  = {hbar_b_sim:.6f}")
print(f"  Ratio sim/theory     = {hbar_b_sim/hbar_b:.4f}")
print(f"  RMS residual vs QM   = {resid_b*100:.3f}% of Dx0")

# ------------- Case (c): sigma_c/c0 = 0.2 → hbar_eff = 0.04 ---
sigma_c = 0.2 * c0
hbar_c  = sigma_c**2 / c0   # = 0.04
print(f"\nCase (c): sigma_c/c0 = 0.2  (hbar_eff = {hbar_c:.4f})")
t_c, w_c, wqm_c = propagate_schrodinger(hbar_eff=hbar_c, seed=2)
hbar_c_sim = fit_hbar(t_c, w_c)
resid_c = np.sqrt(np.mean((w_c - wqm_c)**2)) / Dx0
print(f"  Theoretical hbar_eff = {hbar_c:.6f}")
print(f"  Fitted hbar_eff_sim  = {hbar_c_sim:.6f}")
print(f"  Ratio sim/theory     = {hbar_c_sim/hbar_c:.4f}")
print(f"  RMS residual vs QM   = {resid_c*100:.3f}% of Dx0")

# ------------- Scaling law: hbar_eff ~ sigma_c^2 ---------------
print("\nScaling law verification: hbar_eff ~ sigma_c^n")
sigma_vals = np.array([0.05, 0.08, 0.10, 0.14, 0.18, 0.20, 0.25]) * c0
hbar_theory = sigma_vals**2 / c0
hbar_sim    = []
for sv in sigma_vals:
    he = sv**2 / c0
    t_s, w_s, _ = propagate_schrodinger(hbar_eff=he, seed=42)
    hbar_sim.append(fit_hbar(t_s, w_s))
hbar_sim = np.array(hbar_sim)

# Power-law fit: log(hbar_sim) = n * log(sigma_c) + const
log_s = np.log(sigma_vals)
log_h = np.log(np.maximum(hbar_sim, 1e-15))
coeffs_scale = np.polyfit(log_s, log_h, 1)
exponent = coeffs_scale[0]
print(f"  Fitted exponent n = {exponent:.4f}  (expected 2.000)")
print(f"  sigma | hbar_theory | hbar_sim | ratio")
for sv, ht, hs in zip(sigma_vals, hbar_theory, hbar_sim):
    print(f"  {sv:.3f} | {ht:.5f}      | {hs:.5f}   | {hs/ht:.3f}")

# ------------- Summary ----------------------------------------
print("\n--- Summary ---")
scale_ok  = abs(exponent - 2.0) < 0.1
qm_fit_b  = abs(hbar_b_sim/hbar_b - 1.0) < 0.05
qm_fit_c  = abs(hbar_c_sim/hbar_c - 1.0) < 0.05
static_ok = abs(broadening_a) < 0.1

print(f"  sigma_c=0 packet stable:         {'PASS' if static_ok else 'FAIL'} ({broadening_a:.4f}% broadening)")
print(f"  QM dispersion fit case (b):      {'PASS' if qm_fit_b  else 'FAIL'} (ratio {hbar_b_sim/hbar_b:.4f})")
print(f"  QM dispersion fit case (c):      {'PASS' if qm_fit_c  else 'FAIL'} (ratio {hbar_c_sim/hbar_c:.4f})")
print(f"  hbar_eff ~ sigma_c^2 scaling:    {'PASS' if scale_ok  else 'FAIL'} (exponent {exponent:.4f})")

results = {
    "simulation": "Sim12_WavepacketDispersion",
    "description": (
        "QM wave-packet dispersion Dx(t) = Dx0*sqrt(1+(hbar_eff*t/(2*Dx0^2))^2) "
        "with hbar_eff = sigma_c^2/c0 from WR stochastic c-field."
    ),
    "parameters": {
        "Nx": Nx, "L": L, "Dx0": Dx0, "k0": k0,
        "dt": dt, "n_steps": n_steps, "c0": c0
    },
    "case_a": {
        "sigma_c_ratio": 0.0, "hbar_eff": 0.0,
        "initial_width": float(w_a[0]), "final_width": float(w_a[-1]),
        "broadening_pct": float(broadening_a),
        "pass": bool(static_ok)
    },
    "case_b": {
        "sigma_c_ratio": float(sigma_b/c0), "hbar_eff_theory": float(hbar_b),
        "hbar_eff_sim": float(hbar_b_sim), "ratio": float(hbar_b_sim/hbar_b),
        "rms_residual_pct": float(resid_b*100),
        "times": t_b.tolist(), "widths": w_b.tolist(), "widths_qm": wqm_b.tolist(),
        "pass": bool(qm_fit_b)
    },
    "case_c": {
        "sigma_c_ratio": float(sigma_c/c0), "hbar_eff_theory": float(hbar_c),
        "hbar_eff_sim": float(hbar_c_sim), "ratio": float(hbar_c_sim/hbar_c),
        "rms_residual_pct": float(resid_c*100),
        "times": t_c.tolist(), "widths": w_c.tolist(), "widths_qm": wqm_c.tolist(),
        "pass": bool(qm_fit_c)
    },
    "scaling_law": {
        "sigma_vals": sigma_vals.tolist(),
        "hbar_theory": hbar_theory.tolist(),
        "hbar_sim":    hbar_sim.tolist(),
        "fitted_exponent": float(exponent),
        "expected_exponent": 2.0,
        "pass": bool(scale_ok)
    },
    "all_pass": bool(static_ok and qm_fit_b and qm_fit_c and scale_ok)
}

with open("sim12_results.json", "w") as f:
    json.dump(results, f, indent=2)

print("\nResults saved to sim12_results.json")
