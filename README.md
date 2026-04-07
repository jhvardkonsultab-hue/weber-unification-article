# Weber-Resonance Unification Framework — Python Code

Companion code for the paper:

> **From Weber's Force to Quantum Mechanics: Mass, Gravitation and the Particle Spectrum from Base-12 Geometry and a Stochastic Speed of Light**
> Johan Hägglund, 2026

All predictions in the paper are parameter-free. The simulations and analyses in this repository verify the key results numerically.

---

## Repository Structure

```
├── simulations/             Numbered simulations (Appendix B of the paper)
│   ├── sim1_hydrogen.py       Sim 1  — Hydrogen bound states from WR field equation
│   ├── sim2_doubleslit.py     Sim 2  — Double-slit with stochastic c(x,t)
│   ├── sim3_tunneling.py      Sim 3  — Tunnelling transmission via stochastic c
│   ├── sim8_force_curve.py    Sim 8  — Weber/P₁₂ force transition curve α_eff(r)
│   ├── sim9_binding_energy.py Sim 9  — Nuclear binding energy (Weber–Weizsäcker)
│   ├── sim11_bell.py          Sim 11 — Bell–CHSH: Weber P₁₂ cosine model
│   ├── sim12_dispersion.py    Sim 12 — ħ_eff = σ_c²/c₀: wave-packet dispersion
│   ├── sim13_charge_quant.py  Sim 13 — Charge quantisation from Z₄/Z₁₂ winding
│   ├── sim14_spin_half.py     Sim 14 — Spin-½ from P₁₂ double cover
│   ├── sim18_charge_derivation.py  Sim 18 — Elementary charge e from P₁₂ geometry
│   ├── sim19_electron_mass.py Sim 19 — Electron mass mₑ from P₁₂ self-consistency
│   ├── sim20_mach_sum.py      Sim 20 — C_N from P₁₂ Machian gravitational sum
│   ├── sim21_CN_vertex.py     Sim 21 — C_N vertex correction
│   ├── sim27_6D_projection.py Sim 27 — 6D→4D projection σ_c² verification
│   ├── sim27b_N48.py          Sim 27b— 6D projection on N=48 lattice
│   ├── simulate_c_field_v2.py        Corrected 3D c(x,t) pseudospectral sim to T=80
│   ├── field_simulation.py           General field simulation utilities
│   └── development/         Phase scripts (development history, Phase 1–7)
│
├── analysis/                Numerical verification and pattern analysis
│   ├── full_verification.py    Full verification of μ, 1/α, rₚ predictions
│   ├── statistical_analysis.py Monte Carlo significance of base-12 decompositions
│   ├── proton_radius_derivation.py  rₚ = 4ħ/(mₚc) from helium Z² correction
│   ├── proton_radius_NLO.py    NLO corrections to proton charge radius
│   ├── unified_equation.py     Unified field equation verification
│   ├── derive_exponents.py     Base-12 exponents for lepton/hadron generations
│   ├── deep_analysis2.py       Deep pattern search in particle spectrum
│   ├── deep_patterns.py        Extended pattern analysis
│   ├── deeper_patterns.py      Refined search with Monte Carlo background
│   ├── critical_review.py      Internal logic check of key derivations
│   ├── critical_review_v2.py   Updated critical review
│   ├── review_extra.py         Additional review analyses
│   ├── review_extra2.py        Additional review analyses (extended)
│   └── refine_results.py       Convergence checks and result refinement
│
└── article_editing/         Scripts that edited the .docx XML directly (internal tooling)
```

---

## Key Results Verified by the Simulations

| Quantity | Prediction | Measured | Error | Simulation |
|---|---|---|---|---|
| Proton/electron mass ratio μ | 12³ × 17/16 = 1836.000 | 1836.152 | 0.008 % | `full_verification.py` |
| Fine-structure constant 1/α | 1728/(4π) × corr = 137.036 | 137.036 | 0.00004 % | `full_verification.py` |
| Proton charge radius rₚ | 4ħ/(mₚc) = 0.8412 fm | 0.8409 fm | 0.04 % | `proton_radius_derivation.py` |
| Speed of light fixed point c* | 0.98506 c₀ | 0.98510 c₀ (seed 0) | 0.004 % | `simulate_c_field_v2.py` |
| Bell–CHSH S value | 2√2 = 2.828 | 2.826 (Weber P₁₂) | 0.07 % | `sim11_bell.py` |
| ħ_eff = σ_c²/c₀ | exact identity | verified (R²=1.000) | — | `sim12_dispersion.py` |

---

## Requirements

```
numpy
scipy       (optional — some analysis scripts)
lxml        (article_editing scripts only)
```

Install with:
```bash
pip install numpy scipy lxml
```

Python 3.8 or later. No GPU required; all simulations run on a standard laptop.

---

## Quick Start

```bash
# Clone and install dependencies
git clone https://github.com/<username>/hagglund-2026-weber-resonance.git
cd hagglund-2026-weber-resonance
pip install numpy scipy

# Run the full numerical verification
python analysis/full_verification.py

# Run the 3D c(x,t) field simulation (takes ~1–2 min)
python simulations/simulate_c_field_v2.py

# Run the Bell–CHSH test
python simulations/sim11_bell.py
```

---

## Background

The framework derives all fundamental physical constants from a single postulate: Weber's 1848 force law extended to a 6-dimensional phase space with base-12 resonance (the P₁₂ projector). The key structural numbers are:

- **N = 12**: unique resonance ground state (proven in `simulations/development/phase4_spectral_s2.py`)
- **N³ = 1728**: 3D mode count → origin of μ₀ and 1/α
- **N³ + 108 = 1836**: full proton–electron mass ratio with helium perturbation
- **c(x,t)**: stochastic speed of light → Schrödinger equation, Heisenberg uncertainty, Born rule

---

## Citation

```bibtex
@article{hagglund2026weber,
  author  = {Hägglund, Johan},
  title   = {From Weber's Force to Quantum Mechanics: Mass, Gravitation and the
             Particle Spectrum from Base-12 Geometry and a Stochastic Speed of Light},
  year    = {2026},
  note    = {Preprint}
}
```

---

*Code developed with Claude (Anthropic), 2026.*
