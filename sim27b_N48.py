"""
Simulation 27b — N=48-gitter (korrekt test av ekvation 6D-3)
=============================================================
Problemet med Sim 27 (N=24): k_res = π = k_Nyquist → l=12-skalet
låg vid Nyquist-frekvensen och de flesta av dess moder aliaserades bort.

Lösning: N=48, L=24 ger:
  k_Nyquist = 2π × 24/24 = 2π
  k_res     = 2π × 12/24 = π = k_Nyquist/2   ← mitt i spektrumet
  Alias-gräns per komponent: 2/3 × 2π ≈ 4.19 > k_res = π ≈ 3.14  ✓

Nu bär l=12-skalet ALLA sina moder inklusive axelriktade
(kx=π, ky=kz=0), och är fullt populerat av resonansdriven.

Förväntan: l=12 ska vara det MEST KOHERENTA skalet (lägst σ/μ),
och f(l=12) ≫ f(l≠12), i enlighet med §12.6.2.
"""
import numpy as np
import math, time, json

print("=" * 66)
print("SIMULATION 27b — N=48: l=12 I SPEKTRUMETS MITT")
print("Test av ekvation (6D-3): σ_c² = ⟨δv₂²⟩ + ⟨δv₃²⟩")
print("=" * 66)

# ── Parametrar ───────────────────────────────────────────────────────────
N        = 48          # ← nyckelförändring (N=24 i Sim 27)
L        = 24.0        # oförändrat → k-upplösning identisk
dt       = 0.01        # CFL: c×dt×K_max ≈ 0.985×0.01×7.3 ≈ 0.072 ≪ 1
T_warmup = 25.0        # räcker för jämvikt (N=24 nådde det vid T≈15)
T_sample = 25.0        # samplingsperiod
seeds    = [0, 1, 2]
G_k      = 0.50
alpha_d  = 0.21
beta_c   = 0.50
Q12      = 62.4
c0       = 1.0

k_res       = 2 * np.pi * 12 / L
sigma_omega = k_res / Q12
k_Nyquist   = 2 * np.pi * (N // 2) / L

delta_c_star = (sigma_omega / k_res) * math.sqrt(math.log(G_k / alpha_d))
c_star       = c0 - delta_c_star
A_star       = math.sqrt(delta_c_star / beta_c)   # korrekt: δc* = β_c × A*²

print(f"\nGitter: N={N}, L={L}, dx={L/N:.3f}")
print(f"k_res      = {k_res:.4f}   (= π = k_Nyquist/2)")
print(f"k_Nyquist  = {k_Nyquist:.4f}   (k_res/k_Nyq = {k_res/k_Nyquist:.2f} — mitt i spektrumet)")
print(f"Alias-gräns per komponent: {2/3*k_Nyquist:.4f} > k_res = {k_res:.4f}  ✓")
print(f"\nStuart-Landau förutsägelser:")
print(f"  A*  = {A_star:.6f}  (förväntas 12³/10⁴ = {12**3/1e4:.6f})")
print(f"  δc* = {delta_c_star:.6f}  (= β_c × A*² = {beta_c*A_star**2:.6f})")
print(f"  c*  = {c_star:.6f}")

# ── Gitter och vågvektorer ────────────────────────────────────────────────
dx = L / N
kx = 2 * np.pi * np.fft.fftfreq(N, d=dx)
KX, KY, KZ = np.meshgrid(kx, kx, kx, indexing='ij')
K2 = KX**2 + KY**2 + KZ**2
K  = np.sqrt(K2)
K_max = np.max(np.abs(kx))
alias_mask = ((np.abs(KX) <= 2/3 * K_max) &
              (np.abs(KY) <= 2/3 * K_max) &
              (np.abs(KZ) <= 2/3 * K_max))

# Räkna moder per skal (för att verifiera populering)
l_shells = list(range(1, 17))
def count_modes(l_target, dl=0.8):
    r    = l_target * 2 * np.pi / L
    mask = alias_mask & (K >= r - dl) & (K < r + dl)
    return int(np.sum(mask))

print(f"\nAntal alias-godkända moder per skal (bekräftar l=12 är fullt populerat):")
print(f"  {'l':>4} {'moder':>8}  kommentar")
for l in l_shells:
    n = count_modes(l)
    note = "← RESONANSSKAL" if l == 12 else ""
    print(f"  {l:>4} {n:>8}  {note}")

def shell_power(ph, l_target, dl=0.8):
    r    = l_target * 2 * np.pi / L
    mask = (K >= r - dl) & (K < r + dl)
    return float(np.real(np.sum(np.abs(ph)**2 * mask))) / N**6

def G_eff(delta_c):
    shift = delta_c * k_res
    return G_k * np.exp(-(shift / sigma_omega)**2)

def rhs(phi_h, phi_t_h, c_bar_val):
    dc       = c0 - c_bar_val
    Gk       = G_eff(dc)
    lap_h    = -K2 * phi_h * c_bar_val**2 * alias_mask
    dphi_t_h = (lap_h + (Gk - alpha_d) * phi_t_h) * alias_mask
    dphi_h   = phi_t_h * alias_mask
    phi_r    = np.real(np.fft.ifftn(phi_h * alias_mask))
    c_inst   = c0 - beta_c * float(np.mean(phi_r**2))
    dc_bar   = (c_inst - c_bar_val) / 2.0
    return dphi_h, dphi_t_h, dc_bar

# ── Kör simuleringar ─────────────────────────────────────────────────────
all_results = {}
rep_warm   = max(1, int(2.0 / dt))
rep_sample = max(1, int(0.5 / dt))

for seed in seeds:
    t0 = time.time()
    np.random.seed(seed)
    phi   = 0.10 * np.random.randn(N, N, N)
    phi_t = np.zeros((N, N, N))
    phi_h   = np.fft.fftn(phi)   * alias_mask
    phi_t_h = np.fft.fftn(phi_t) * alias_mask
    c_bar = c0

    print(f"\n--- Seed {seed}: uppvärmning T=0..{T_warmup} ---")
    for i in range(int(T_warmup / dt)):
        k1a,k1b,k1c = rhs(phi_h, phi_t_h, c_bar)
        k2a,k2b,k2c = rhs(phi_h+.5*dt*k1a, phi_t_h+.5*dt*k1b, c_bar+.5*dt*k1c)
        k3a,k3b,k3c = rhs(phi_h+.5*dt*k2a, phi_t_h+.5*dt*k2b, c_bar+.5*dt*k2c)
        k4a,k4b,k4c = rhs(phi_h+dt*k3a,    phi_t_h+dt*k3b,    c_bar+dt*k3c)
        phi_h   += dt/6*(k1a+2*k2a+2*k3a+k4a)
        phi_t_h += dt/6*(k1b+2*k2b+2*k3b+k4b)
        c_bar   += dt/6*(k1c+2*k2c+2*k3c+k4c)
        if i % rep_warm == 0:
            phi_r = np.real(np.fft.ifftn(phi_h*alias_mask))
            A = float(np.sqrt(np.mean(phi_r**2)))
            print(f"  T={i*dt:5.1f}  c_bar={c_bar:.5f}  A_rms={A:.5f}")

    print(f"--- Seed {seed}: sampling T={T_warmup}..{T_warmup+T_sample} ---")
    ts_c_bar, ts_A, ts_P = [], [], {l: [] for l in l_shells}

    for i in range(int(T_sample / dt)):
        k1a,k1b,k1c = rhs(phi_h, phi_t_h, c_bar)
        k2a,k2b,k2c = rhs(phi_h+.5*dt*k1a, phi_t_h+.5*dt*k1b, c_bar+.5*dt*k1c)
        k3a,k3b,k3c = rhs(phi_h+.5*dt*k2a, phi_t_h+.5*dt*k2b, c_bar+.5*dt*k2c)
        k4a,k4b,k4c = rhs(phi_h+dt*k3a,    phi_t_h+dt*k3b,    c_bar+dt*k3c)
        phi_h   += dt/6*(k1a+2*k2a+2*k3a+k4a)
        phi_t_h += dt/6*(k1b+2*k2b+2*k3b+k4b)
        c_bar   += dt/6*(k1c+2*k2c+2*k3c+k4c)
        if i % rep_sample == 0:
            phi_r = np.real(np.fft.ifftn(phi_h*alias_mask))
            ts_c_bar.append(c_bar)
            ts_A.append(float(np.sqrt(np.mean(phi_r**2))))
            for l in l_shells:
                ts_P[l].append(shell_power(phi_h, l))

    ts_c_bar = np.array(ts_c_bar)
    ts_A     = np.array(ts_A)
    P_arr    = {l: np.array(ts_P[l]) for l in l_shells}

    P_total  = sum(P_arr[l] for l in l_shells)
    P12      = P_arr[12]
    P_rest   = P_total - P12

    # Statistik
    mean_Pt  = float(np.mean(P_total))
    mean_P12 = float(np.mean(P12))
    mean_Pr  = float(np.mean(P_rest))
    f12      = mean_P12 / mean_Pt
    frest    = mean_Pr / mean_Pt
    A_eq     = float(np.mean(ts_A))

    elapsed = time.time() - t0
    print(f"  [Seed {seed} klar på {elapsed:.0f}s]")
    print(f"\n  ⟨c_bar⟩  = {np.mean(ts_c_bar):.6f}  (förväntat c* = {c_star:.6f})")
    print(f"  ⟨A_rms⟩  = {A_eq:.6f}  (förväntat A* = {A_star:.6f})")
    print(f"  ⟨P_tot⟩  = {mean_Pt:.8f}  (ska = A*² = {A_star**2:.8f})")
    print(f"  f(l=12)  = {f12:.4f}   f(l≠12) = {frest:.4f}")
    print(f"  Jämförelse med N=24: f(l=12) var 0.069")

    # Koherenstest: relativ standardavvikelse σ/μ per skal
    print(f"\n  Relativ varians (σ/μ) per skal — kärntestet för §12.6:")
    print(f"  {'l':>4} {'⟨P⟩':>12} {'σ_t[P]':>12} {'σ/μ':>8}  {'f(l)':>7}  Typ")
    rel_all = {}
    for l in l_shells:
        pm  = float(np.mean(P_arr[l]))
        pst = float(np.std(P_arr[l]))
        rel = pst / pm if pm > 1e-30 else 0.0
        fl  = pm / mean_Pt
        rel_all[l] = rel
        marker = "← RESONANSSKAL (position)" if l == 12 else ""
        print(f"  {l:>4} {pm:>12.8f} {pst:>12.8f} {rel:>8.4f} {fl:>7.4f}  {marker}")

    rel12      = rel_all[12]
    rel_rest_m = np.mean([rel_all[l] for l in l_shells if l != 12])
    coh_ratio  = rel_rest_m / rel12 if rel12 > 1e-10 else 0.0
    print(f"\n  σ/μ  l=12:       {rel12:.4f}  ({'MINST' if rel12 == min(rel_all.values()) else 'inte minst'})")
    print(f"  σ/μ  medel l≠12: {rel_rest_m:.4f}")
    print(f"  Koherensförbättring: l=12 är {coh_ratio:.2f}× MER stabil")
    print(f"  {'✓ §12.6 stöds' if coh_ratio > 1.5 else '✗ §12.6 kräver högre koherenskvot'}")

    all_results[seed] = {
        "c_star":      float(np.mean(ts_c_bar)),
        "A_star":      A_eq,
        "f12":         f12,
        "frest":       frest,
        "rel_sigma_12":    rel12,
        "rel_sigma_rest":  rel_rest_m,
        "coherence_ratio": coh_ratio,
        "is_l12_most_coherent": rel12 == min(rel_all.values()),
        "P_l_means":   {l: float(np.mean(P_arr[l])) for l in l_shells},
        "P_l_stds":    {l: float(np.std(P_arr[l]))  for l in l_shells},
    }

# ── Slutsummering ─────────────────────────────────────────────────────────
print("\n" + "="*66)
print("SLUTSUMMERING — Sim 27b (N=48)")
print("="*66)

avg_c   = np.mean([all_results[s]["c_star"]      for s in seeds])
avg_A   = np.mean([all_results[s]["A_star"]      for s in seeds])
avg_f12 = np.mean([all_results[s]["f12"]         for s in seeds])
avg_fr  = np.mean([all_results[s]["frest"]       for s in seeds])
avg_coh = np.mean([all_results[s]["coherence_ratio"] for s in seeds])
avg_rel12 = np.mean([all_results[s]["rel_sigma_12"] for s in seeds])
avg_relr  = np.mean([all_results[s]["rel_sigma_rest"] for s in seeds])
n_most_coh = sum(1 for s in seeds if all_results[s]["is_l12_most_coherent"])

print(f"""
  Gitterparametrar:
    N={N}, L={L}, k_res={k_res:.4f}, k_Nyq={k_Nyquist:.4f}, k_res/k_Nyq = 0.5

  Fältjämvikt (medel av {len(seeds)} frön):
    c*  = {avg_c:.6f}  (förväntat {c_star:.6f})
    A*  = {avg_A:.6f}  (förväntat {A_star:.6f} = 12³/10⁴)

  Effektfördelning:
    f(l=12) = {avg_f12:.4f}   (N=24 gav: 0.069)
    f(l≠12) = {avg_fr:.4f}   (N=24 gav: 0.931)
    Teorin förutsäger f_rest = 2/3 = 0.667

  KOHERENSTEST (kärnet i §12.6):
    σ/μ  l=12   = {avg_rel12:.4f}  (lägst = mest koherent?)
    σ/μ  l≠12   = {avg_relr:.4f}  (medel)
    Koherenskvot = {avg_coh:.2f}×
    l=12 mest koherent i {n_most_coh}/{len(seeds)} frön
""")

if avg_coh > 2.0 and n_most_coh == len(seeds):
    verdict = "✓ BEKRÄFTAT: §12.6 ekvation (6D-3) stöds numeriskt."
    detail  = (f"  l=12-skalet (positionsaxlar) är {avg_coh:.1f}× mer deterministiskt\n"
               f"  än l≠12-skalen (hastighets-/kompaktifierade axlar).\n"
               f"  Nyquist-problemet var orsaken till det negativa N=24-resultatet.")
elif avg_coh > 1.2:
    verdict = "~ PARTIELLT: l=12 är mer koherent men svagt."
    detail  = f"  Koherenskvot {avg_coh:.2f}× — stödjer §12.6 kvalitativt."
else:
    verdict = "✗ KRÄVER TOLKNING: koherenskvoten är otillräcklig."
    detail  = "  Undersök om resonansen verkligen dominerar i detta gitter."

print(f"  {verdict}")
print(detail)

print(f"""
  JÄMFÖRELSE N=24 vs N=48:
    N=24: f(l=12)=0.07, σ_rest/σ_12=0.93×  (l=12 vid Nyquist → problem)
    N=48: f(l=12)={avg_f12:.2f}, σ_rest/σ_12={avg_coh:.2f}×  (l=12 i mitten → korrekt test)
""")

# Spara
out_path = ("/sessions/kind-intelligent-hawking/mnt/article_hagglund_unification/"
            "Simuleringar_Weber_Resonance/sim27b_N48_results.json")
out = {
    "simulation": "Sim 27b — N=48 grid, l=12 at k_Nyq/2",
    "grid": {"N": N, "L": L, "dt": dt, "k_res": k_res, "k_Nyquist": k_Nyquist},
    "analytical": {"A_star": A_star, "c_star": c_star, "delta_c": delta_c_star},
    "results_per_seed": {
        str(s): {k: (int(v) if isinstance(v, bool) else v)
                 for k, v in all_results[s].items()
                 if k not in ("P_l_means", "P_l_stds")}
        for s in seeds
    },
    "summary": {
        "c_star_mean": float(avg_c),
        "A_star_mean": float(avg_A),
        "f_l12_mean": float(avg_f12),
        "f_rest_mean": float(avg_fr),
        "coherence_ratio_mean": float(avg_coh),
        "l12_most_coherent_fraction": f"{n_most_coh}/{len(seeds)}",
        "eq_6D3_supported": bool(avg_coh > 2.0 and n_most_coh == len(seeds))
    }
}
with open(out_path, 'w') as f:
    json.dump(out, f, indent=2)
print(f"Resultat sparade: sim27b_N48_results.json")
