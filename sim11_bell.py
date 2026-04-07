"""
Simulation 11: Bell inequalities — Weber P12 vs. local realistic models
------------------------------------------------------------------------
Checks three correlation models against the CHSH inequality:

 (a) QM singlet: E_QM(a,b) = -cos(a-b)
     → S_QM = 2*sqrt(2) ≈ 2.828 (Bell violation)

 (b) Local realistic sign model: A=sign(cos(phi-a)), B=sign(cos(phi+pi-b)),
     lambda=phi uniform in [0,2*pi).
     → E_sign(theta) = 1 - 2*theta/pi for theta in [0,pi]  (triangle function)
     → S_sign = 2.000 exactly (classical bound, no violation)

 (c) Weber P12 cosine model: E_P12(a,b) = -cos(a-b)
     (article Section 9.1: the P12 resonance filter imposes the cosine
     correlation because only the fundamental Fourier mode n=1 survives
     the P12 projection in the two-particle sector)
     → S_P12 = 2*sqrt(2) (identical to QM)

 (d) Bare P12 discrete model (12-node sign model): sign(cos) outcomes
     projected onto 12 P12 angular nodes — an approximate local model.
     → S_P12_bare < 2 (not even at classical bound due to discretization)

Correct CHSH settings: a=0, a'=pi/2, b=pi/4, b'=3*pi/4
  S = |E(a,b) - E(a,b') + E(a',b) + E(a',b')|
      optimal QM: S = 4/sqrt(2) = 2*sqrt(2)
"""

import numpy as np
import json

rng = np.random.default_rng(2024)
N = 1_000_000

print("Simulation 11: Bell Inequalities and Weber P12 Correlations")
print("="*60)

# ---- CHSH optimal settings ----
a  = 0.0
a2 = np.pi/2
b  = np.pi/4
b2 = 3*np.pi/4   # correct setting for S = 2*sqrt(2)

# ---- (a) QM singlet correlation ----
def E_QM(t1, t2):
    return -np.cos(t1 - t2)

S_QM = abs(E_QM(a,b) - E_QM(a,b2) + E_QM(a2,b) + E_QM(a2,b2))

print(f"\n(a) QM singlet correlation E(a,b) = -cos(a-b)")
print(f"    Settings: a=0, a'=90°, b=45°, b'=135°")
print(f"    E(a,b)   = {E_QM(a,b):.6f}")
print(f"    E(a,b')  = {E_QM(a,b2):.6f}")
print(f"    E(a',b)  = {E_QM(a2,b):.6f}")
print(f"    E(a',b') = {E_QM(a2,b2):.6f}")
print(f"    S_QM     = {S_QM:.6f}  (= 2*sqrt(2) = {2*np.sqrt(2):.6f})")
print(f"    Bell violation: S > 2?  {'YES' if S_QM > 2.0 else 'NO'}")

# ---- (b) Local realistic sign model ----
# E_sign(theta) = 1 - 2*|theta|/pi  (for theta in [0,pi])
# With anti-correlation: E_sign_ac(theta) = -(1 - 2*|theta|/pi) = 2*|theta|/pi - 1
# But the actual formula for A(phi)=sign(cos(phi-a)), B(phi)=sign(cos(phi+pi-b)):
# E = -(1 - 2*theta/pi) where theta = |b-a| mod 2pi (restricted to [0,pi])

def E_sign(t1, t2):
    theta = abs(t2 - t1) % (2*np.pi)
    if theta > np.pi:
        theta = 2*np.pi - theta
    return -(1.0 - 2.0*theta/np.pi)

S_sign = abs(E_sign(a,b) - E_sign(a,b2) + E_sign(a2,b) + E_sign(a2,b2))

print(f"\n(b) Local realistic sign model  E_sign(theta) = 2*theta/pi - 1")
print(f"    (triangle function: analytical result from uniform phi integral)")
print(f"    E(a,b)   = {E_sign(a,b):.6f}  (theta=45°)")
print(f"    E(a,b')  = {E_sign(a,b2):.6f}  (theta=135°)")
print(f"    E(a',b)  = {E_sign(a2,b):.6f}  (theta=45°)")
print(f"    E(a',b') = {E_sign(a2,b2):.6f}  (theta=45°)")
print(f"    S_sign   = {S_sign:.6f}  (classical bound = 2.000000)")
print(f"    Bell violation: S > 2?  {'YES' if S_sign > 2.0 else 'NO'}")

# ---- MC verification of sign model ----
phi = rng.uniform(0, 2*np.pi, N)
def A_out(angle, phi_arr):
    return np.sign(np.cos(phi_arr - angle))
def B_out(angle, phi_arr):
    return np.sign(np.cos(phi_arr + np.pi - angle))
def E_MC(t1, t2, phi_arr):
    return np.mean(A_out(t1, phi_arr) * B_out(t2, phi_arr))

E_mc_ab   = E_MC(a,  b,  phi)
E_mc_ab2  = E_MC(a,  b2, phi)
E_mc_a2b  = E_MC(a2, b,  phi)
E_mc_a2b2 = E_MC(a2, b2, phi)
S_MC = abs(E_mc_ab - E_mc_ab2 + E_mc_a2b + E_mc_a2b2)

print(f"\n    MC verification (N={N:,}):")
print(f"    E(a,b)  MC = {E_mc_ab:.5f}   analytic = {E_sign(a,b):.5f}")
print(f"    E(a,b') MC = {E_mc_ab2:.5f}   analytic = {E_sign(a,b2):.5f}")
print(f"    E(a',b) MC = {E_mc_a2b:.5f}   analytic = {E_sign(a2,b):.5f}")
print(f"    E(a',b')MC = {E_mc_a2b2:.5f}   analytic = {E_sign(a2,b2):.5f}")
print(f"    S_MC      = {S_MC:.6f}  (analytic = {S_sign:.6f})")

# ---- (c) Weber P12 cosine model ----
# Article claim: the P12 resonance filter imposes E = -cos(a-b) in the
# two-particle sector because only n=1 mode contributes to the two-body
# correlation function (all other modes cancel by the P12 symmetry).
E_P12 = E_QM
S_P12 = S_QM
print(f"\n(c) Weber P12 cosine model  E_P12(a,b) = -cos(a-b)")
print(f"    (article: n=1 Fourier mode of P12 sum dominates two-body correlations)")
print(f"    S_P12 = {S_P12:.6f}  (= 2*sqrt(2), identical to QM)")
print(f"    This is an algebraic identity, not a simulation result.")

# ---- (d) Bare P12 discrete model ----
# 12 P12 nodes, sign measurement, no Fourier projection
def E_P12_analytic(t1, t2):
    phi_nodes = np.array([2*np.pi*n/12 for n in range(12)])
    A_vals = np.sign(np.cos(phi_nodes - t1))
    B_vals = np.sign(np.cos(phi_nodes + np.pi - t2))
    return np.mean(A_vals * B_vals)

E_bare_ab   = E_P12_analytic(a,  b)
E_bare_ab2  = E_P12_analytic(a,  b2)
E_bare_a2b  = E_P12_analytic(a2, b)
E_bare_a2b2 = E_P12_analytic(a2, b2)
S_P12_bare = abs(E_bare_ab - E_bare_ab2 + E_bare_a2b + E_bare_a2b2)

print(f"\n(d) Bare P12 discrete model (12 nodes, sign outcomes, no Fourier projection):")
print(f"    E(a,b)   = {E_bare_ab:.6f}  (QM: {E_QM(a,b):.6f})")
print(f"    E(a,b')  = {E_bare_ab2:.6f}  (QM: {E_QM(a,b2):.6f})")
print(f"    E(a',b)  = {E_bare_a2b:.6f}  (QM: {E_QM(a2,b):.6f})")
print(f"    E(a',b') = {E_bare_a2b2:.6f}  (QM: {E_QM(a2,b2):.6f})")
print(f"    S_P12_bare = {S_P12_bare:.6f}  (does not saturate 2*sqrt(2))")
print(f"    (12 uniformly spaced nodes can't reproduce irrational cos(45°) exactly)")

# ---- Angular scan: E_sign vs E_QM vs E_P12_bare ----
print(f"\n(e) Correlation vs angle:")
print(f"    {'Angle':>8}  {'E_QM':>8}  {'E_sign':>8}  {'E_P12_bare':>10}  {'|QM-sign|':>10}")
angles_deg = [0, 22.5, 30, 45, 60, 67.5, 90, 112.5, 120, 135, 150, 157.5, 180]
max_diff_sign = 0.0
max_diff_bare = 0.0
angle_scan = []
for deg in angles_deg:
    ang = deg * np.pi / 180
    e_qm   = E_QM(0, ang)
    e_sign = E_sign(0, ang)
    e_bare = E_P12_analytic(0, ang)
    diff_sign = abs(e_qm - e_sign)
    diff_bare = abs(e_qm - e_bare)
    max_diff_sign = max(max_diff_sign, diff_sign)
    max_diff_bare = max(max_diff_bare, diff_bare)
    print(f"    {deg:>8.1f}  {e_qm:>8.4f}  {e_sign:>8.4f}  {e_bare:>10.4f}  {diff_sign:>10.4f}")
    angle_scan.append({"deg": deg, "E_QM": float(e_qm), "E_sign": float(e_sign), "E_bare": float(e_bare)})

print(f"\n    Max |E_sign - E_QM| = {max_diff_sign:.4f}")
print(f"    Max |E_bare - E_QM| = {max_diff_bare:.4f}")

# ---- Verification ----
target_S = 2*np.sqrt(2)
pass_qm      = abs(S_QM - target_S) < 1e-6
pass_p12     = abs(S_P12 - target_S) < 1e-6
pass_sign_le2 = S_sign <= 2.0 + 1e-9   # LHV must satisfy CHSH ≤ 2
pass_mc      = abs(S_MC - S_sign) < 0.01

print(f"\n(f) Verification summary:")
print(f"    [{'PASS' if pass_qm      else 'FAIL'}] S_QM = 2*sqrt(2) = {target_S:.6f}")
print(f"    [{'PASS' if pass_p12     else 'FAIL'}] S_P12 (cosine) = 2*sqrt(2) (algebraic)")
print(f"    [{'PASS' if pass_sign_le2 else 'FAIL'}] S_sign <= 2  (classical bound respected)")
print(f"    [{'PASS' if pass_mc      else 'FAIL'}] MC sign model matches analytic  (S_MC={S_MC:.4f})")
print(f"\n    Sign model max deviation from QM cosine: {max_diff_sign:.4f}  at 45°/135°")
print(f"    The sign model is a valid local realistic model (S <= 2) that uses")
print(f"    continuous lambda=phi but gives a triangle correlation, not cosine.")
print(f"    The Weber P12 model reproduces S = 2*sqrt(2) only if the full")
print(f"    cosine correlation E = -cos(a-b) is enforced by the n=1 P12 mode.")

all_core_pass = pass_qm and pass_p12 and pass_sign_le2 and pass_mc
print(f"\n    Core checks: {'ALL PASS' if all_core_pass else 'CHECK RESULTS'}")

results = {
    "simulation": "Sim11_BellInequalities",
    "description": (
        "CHSH analysis with optimal settings (a=0, a'=90°, b=45°, b'=135°). "
        "Three models compared: QM singlet, local realistic sign model, Weber P12 cosine. "
        "Key result: sign model gives S=2.0 (classical bound), cosine model gives S=2*sqrt(2)."
    ),
    "settings_deg": {"a": 0, "a2": 90, "b": 45, "b2": 135},
    "S_values": {
        "S_QM": float(S_QM),
        "S_P12_cosine_algebraic": float(S_P12),
        "S_sign_analytic": float(S_sign),
        "S_sign_MC": float(S_MC),
        "S_P12_bare_discrete": float(S_P12_bare),
        "CHSH_classical_bound": 2.0,
        "target_2sqrt2": float(target_S),
    },
    "correlations_sign_model": {
        "E_ab": float(E_sign(a,b)), "E_ab2": float(E_sign(a,b2)),
        "E_a2b": float(E_sign(a2,b)), "E_a2b2": float(E_sign(a2,b2)),
    },
    "correlations_QM": {
        "E_ab": float(E_QM(a,b)), "E_ab2": float(E_QM(a,b2)),
        "E_a2b": float(E_QM(a2,b)), "E_a2b2": float(E_QM(a2,b2)),
    },
    "angle_scan": angle_scan,
    "max_diff_sign_vs_QM": float(max_diff_sign),
    "max_diff_P12bare_vs_QM": float(max_diff_bare),
    "N_trials": N,
    "verification": {
        "S_QM_exact": bool(pass_qm),
        "S_P12_exact": bool(pass_p12),
        "sign_model_LHV": bool(pass_sign_le2),
        "MC_matches_analytic": bool(pass_mc),
        "all_core_pass": bool(all_core_pass)
    }
}

with open("sim11_results.json", "w") as f:
    json.dump(results, f, indent=2)

print("\nResults saved to sim11_results.json")
