"""
3D pseudospectral simulation of the Weber-Resonance c(x,t) field.
Corrected: G_k = B = 0.50 (absolute gain, not ratio to alpha).
Condition for growth: G_k > alpha_damp → 0.50 > 0.21 ✓
Stuart-Landau fixed point: delta_c* = (sigma_omega/k_res)*sqrt(ln(B/alpha)) = 0.01494
"""
import numpy as np
import json, time

# ── Parameters ──────────────────────────────────────────────────────────────
N = 24
L = 24.0
dt = 0.003
T_max = 80.0
G_k   = 0.50          # absolute gain amplitude (G_k > alpha for growth)
alpha = 0.21          # damping
beta_c = 0.50
Q12   = 62.4
tau_relax = 2.0
c0 = 1.0

k_res     = 2*np.pi*12/L
sigma_omega = k_res / Q12

# ── Analytical fixed-point prediction ──────────────────────────────────────
import math
if G_k > alpha:
    delta_c_star = (sigma_omega/k_res) * math.sqrt(math.log(G_k/alpha))
    c_star = c0 - delta_c_star
    A_star = math.sqrt(2*delta_c_star/beta_c)
    print(f"Analytical: delta_c* = {delta_c_star:.5f}, c* = {c_star:.5f}, A* = {A_star:.5f}")
else:
    print("WARNING: G_k <= alpha, no non-trivial fixed point!")

# ── Grid & wavenumbers ───────────────────────────────────────────────────────
dx = L/N
kx = 2*np.pi*np.fft.fftfreq(N, d=dx)
KX, KY, KZ = np.meshgrid(kx, kx, kx, indexing='ij')
K2 = KX**2 + KY**2 + KZ**2
K  = np.sqrt(K2)
K_max = np.max(np.abs(kx))
alias_mask = ((np.abs(KX) <= 2/3*K_max) & 
              (np.abs(KY) <= 2/3*K_max) & 
              (np.abs(KZ) <= 2/3*K_max))

def shell_power(ph, l_target, dl=0.5):
    r = l_target * 2*np.pi/L
    return float(np.sum(np.abs(ph)**2 * ((K >= r-dl) & (K < r+dl))))

def G_eff_fn(delta_c):
    shift = delta_c * k_res
    return G_k * np.exp(-(shift/sigma_omega)**2)

def rhs(phi_h, phi_t_h, c_bar_val):
    dc = c0 - c_bar_val
    Gk = G_eff_fn(dc)
    
    # wave equation: ddot_phi = div(c^2 grad phi) + (Gk - alpha)*dot_phi
    lap_h = -K2 * phi_h * c_bar_val**2 * alias_mask
    dphi_t_h = (lap_h + (Gk - alpha) * phi_t_h) * alias_mask
    dphi_h   = phi_t_h * alias_mask
    
    phi_r = np.real(np.fft.ifftn(phi_h * alias_mask))
    c_inst = c0 - beta_c * float(np.mean(phi_r**2))
    dc_bar = (c_inst - c_bar_val) / tau_relax
    
    return dphi_h, dphi_t_h, dc_bar

# ── Three seeds ──────────────────────────────────────────────────────────────
seeds = [0, 1, 2]
all_results = {}

for seed in seeds:
    np.random.seed(seed)
    phi   = 0.10 * np.random.randn(N, N, N)
    phi_t = np.zeros((N, N, N))
    phi_h   = np.fft.fftn(phi)   * alias_mask
    phi_t_h = np.fft.fftn(phi_t) * alias_mask
    c_bar = c0

    times, c_bars, A_rmss = [], [], []
    t, step = 0.0, 0
    rep = int(5.0/dt)
    t0 = time.time()

    print(f"\n--- Seed {seed} ---")
    print(f"{'Time':>8} {'c_bar':>10} {'A_rms':>10} {'P(12)/P(11)':>14} {'P(12)/P(13)':>14}")
    
    while t <= T_max + dt/2:
        if step % rep == 0:
            phi_r = np.real(np.fft.ifftn(phi_h))
            A = float(np.sqrt(np.mean(phi_r**2)))
            p12 = shell_power(phi_h, 12)
            p11 = shell_power(phi_h, 11)
            p13 = shell_power(phi_h, 13)
            r11 = p12/max(p11,1e-30)
            r13 = p12/max(p13,1e-30)
            times.append(t); c_bars.append(c_bar); A_rmss.append(A)
            print(f"{t:8.1f} {c_bar:10.6f} {A:10.6f} {r11:14.1f} {r13:14.1f}")
        
        # RK4
        k1p, k1v, k1c = rhs(phi_h, phi_t_h, c_bar)
        k2p, k2v, k2c = rhs(phi_h+.5*dt*k1p, phi_t_h+.5*dt*k1v, c_bar+.5*dt*k1c)
        k3p, k3v, k3c = rhs(phi_h+.5*dt*k2p, phi_t_h+.5*dt*k2v, c_bar+.5*dt*k2c)
        k4p, k4v, k4c = rhs(phi_h+   dt*k3p, phi_t_h+   dt*k3v, c_bar+   dt*k3c)
        
        phi_h   += dt/6*(k1p+2*k2p+2*k3p+k4p)
        phi_t_h += dt/6*(k1v+2*k2v+2*k3v+k4v)
        c_bar   += dt/6*(k1c+2*k2c+2*k3c+k4c)
        phi_h   *= alias_mask
        phi_t_h *= alias_mask
        t += dt; step += 1

    elapsed = time.time() - t0
    phi_r = np.real(np.fft.ifftn(phi_h))
    A_final = float(np.sqrt(np.mean(phi_r**2)))
    print(f"  Seed {seed} done in {elapsed:.1f}s | c_bar={c_bar:.6f} | A_rms={A_final:.6f}")
    
    all_results[seed] = {
        'c_bar_final': float(c_bar), 'delta_c_final': float(c0-c_bar),
        'A_rms_final': A_final, 'times': times, 'c_bars': c_bars, 'A_rms': A_rmss
    }

# ── Summary ──────────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("SUMMARY vs analytical prediction")
print(f"{'':10} {'c_bar':>10} {'delta_c':>10} {'A_rms':>10}")
print(f"{'Theory':10} {'0.98506':>10} {'0.01494':>10} {'0.17280':>10}")
for s, r in all_results.items():
    print(f"Seed {s}:    {r['c_bar_final']:>10.5f} {r['delta_c_final']:>10.5f} {r['A_rms_final']:>10.5f}")

with open('sim_results_v2.json', 'w') as f:
    json.dump({'params': {'G_k': G_k, 'alpha': alpha, 'beta_c': beta_c, 'Q12': Q12,
                          'c_star_theory': c_star, 'delta_c_star_theory': delta_c_star,
                          'A_star_theory': A_star},
               'seeds': all_results}, f, indent=2)
print("\nSaved sim_results_v2.json")
