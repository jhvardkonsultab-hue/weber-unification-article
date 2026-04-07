#!/usr/bin/env python3
"""
compact_edits.py
Three sets of changes:
  1. Compact §10 (QM) – trim repetitions and simplify
  2. Remove master summary rows: charge quant., spin-statistics, baryon asymmetry
  3. Compact c(x,t) sections: §3.3, §4.2, §5.3
"""

from lxml import etree

NS  = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
XNS = 'http://www.w3.org/XML/1998/namespace'
W   = lambda t: f'{{{NS}}}{t}'

tree = etree.parse('article_unpacked/word/document.xml')
root = tree.getroot()
body = root.find(f'.//{W("body")}')

# ── helpers ──────────────────────────────────────────────────────────────────

def get_text(el):
    return ''.join(t.text or '' for t in el.findall(f'.//{W("t")}'))

def get_style(p):
    pPr = p.find(f'{W("pPr")}')
    if pPr is not None:
        ps = pPr.find(f'{W("pStyle")}')
        if ps is not None:
            return ps.get(W('val'), '')
    return ''

def set_text(p, new_text):
    """Replace all text in a paragraph with new_text (first run, clear rest)."""
    ts = p.findall(f'.//{W("t")}')
    if not ts:
        # No existing t – create one run
        r = etree.SubElement(p, W('r'))
        t = etree.SubElement(r, W('t'))
        t.set(f'{{{XNS}}}space', 'preserve')
        t.text = new_text
        return
    ts[0].text = new_text
    ts[0].set(f'{{{XNS}}}space', 'preserve')
    for t in ts[1:]:
        t.text = ''

def find_para(body, startswith_text):
    """Return first body child whose full text starts with the given string."""
    for el in body:
        if get_text(el).startswith(startswith_text):
            return el
    return None

def remove_para(body, startswith_text):
    p = find_para(body, startswith_text)
    if p is not None:
        body.remove(p)
        return True
    print(f'  WARNING: not found – "{startswith_text[:60]}"')
    return False

# ── count ────────────────────────────────────────────────────────────────────
before = len(list(body))
print(f'Paragraphs before: {before}')
removed = 0
edited  = 0

# ═══════════════════════════════════════════════════════════════════════
# 1.  COMPACT §10 QM
# ═══════════════════════════════════════════════════════════════════════

# --- §10 intro para: trim the verbose (i)…(v) list ----------------------
p = find_para(body, 'The framework proposes candidate replacements for the central equations of quantum mechanics. In each case')
if p:
    set_text(p,
        "The framework proposes candidate replacements for the central equations of quantum "
        "mechanics: what are postulates in standard QM emerge here as field properties of "
        "c(x,t) with the P₁₂ projector. Randomness arises from stochastic c(x,t) "
        "fluctuations rather than being intrinsic; quantisation emerges from resonance "
        "rather than postulate. All five replacements have been tested numerically — "
        "Schrödinger (Phase\u202f6), Heisenberg and Born rule (Phase\u202f7A), Pauli "
        "exclusion and helium (Phase\u202f7C), tunnelling (Phase\u202f7B) — at 5–65\u202f% "
        "accuracy consistent with finite-grid approximation. Closed-form analytic "
        "derivations remain to be developed."
    )
    edited += 1; print('  Edited §10 intro')

# --- §10.1 Schrödinger: shorten standard-QM intro, remove bridge sentence --
p = find_para(body, 'In standard quantum mechanics, the Schrödinger equation')
if p:
    set_text(p,
        "The standard Schrödinger equation i\u0127\u202fd\u03c8/dt\u202f=\u202fH\u03c8 "
        "treats \u03c8 as a complex postulate and \u0127 as an irreducible quantum of action. "
        "The Weber-Resonance equivalent is:"
    )
    edited += 1; print('  Edited §10.1 intro (Schrödinger)')

# Remove bridge sentence "In the Weber-Resonance framework, the corresponding equation is:"
if remove_para(body, 'In the Weber-Resonance framework, the corresponding equation is:'):
    removed += 1; print('  Removed bridge sentence §10.1')

# Merge §10.1 explanation paras 334+335 → keep 334 trimmed, delete 335
p = find_para(body, 'This is a real-valued, deterministic field equation')
if p:
    set_text(p,
        "The field \u03c6 is a real physical entity — the local Weber-Resonance amplitude. "
        "Planck's constant is replaced by \u03c3_c\u00b2/c\u2080; quantisation arises from "
        "the P₁₂ projector, not postulate. Interference (including the double-slit "
        "experiment) follows from superposition of c-field modes, as in a resonant cavity."
    )
    edited += 1; print('  Edited §10.1 explanation (merged 334)')

if remove_para(body, 'The complex phase of the standard wave function is replaced'):
    removed += 1; print('  Removed §10.1 para 335 (complex phase)')

# --- §10.2 Heisenberg: merge paras 344+345 → keep 344 trimmed, delete 345 --
p = find_para(body, 'The physical origin is clear: the stochastic fluctuations')
if p:
    set_text(p,
        "The stochastic fluctuations in c(x,t) create an irreducible noise floor: "
        "localising position blurs momentum, and vice versa. The variance \u03c3_c\u00b2 "
        "is set by the virtual e\u207be\u207a density; depleting that density (e.g. inside "
        "an electromagnetic cavity) would reduce \u03c3_c\u00b2 — and hence \u0127_eff — "
        "a testable prediction."
    )
    edited += 1; print('  Edited §10.2 explanation (merged 344+345)')

if remove_para(body, 'The variance \u03c3_c\u00b2 is set by the density'):
    removed += 1; print('  Removed §10.2 para 345 (variance)')

# --- §10.3 Pauli: merge paras 354+355 → keep 354 trimmed, delete 355 ------
p = find_para(body, 'The antisymmetric combination A(1,2) − A(2,1) vanishes identically')
if p:
    set_text(p,
        "The antisymmetric combination A(1,2)\u2212A(2,1) vanishes when both particles "
        "share the same mode index — the P₁₂ lattice enforces destructive interference "
        "via the Z₂ coset structure. Bosons (even-k modes) carry the symmetric combination "
        "A(1,2)+A(2,1), giving Bose–Einstein statistics and stimulated emission."
    )
    edited += 1; print('  Edited §10.3 Pauli explanation (merged 354+355)')

if remove_para(body, 'Bosons, by contrast, live in the Z₂ subgroup'):
    removed += 1; print('  Removed §10.3 para 355 (bosons)')

# --- §10.5 Tunnelling: remove standard-QM intro, fold into WR para ----------
if remove_para(body, 'In standard QM, tunneling is the phenomenon where a particle passes'):
    removed += 1; print('  Removed §10.5 standard-QM tunneling intro')

p = find_para(body, 'In the Weber-Resonance framework, tunneling has a physical mechanism')
if p:
    set_text(p,
        "In standard QM tunneling relies on wave-function evanescence (T\u202f\u223c\u202f"
        "exp(\u22122\u03baL)). In the Weber-Resonance framework the mechanism is explicit: "
        "stochastic fluctuations \u03b4c_stok temporarily open resonance channels through "
        "the barrier when the local propagation speed rises above the evanescent threshold. "
        "The transmission probability becomes:"
    )
    edited += 1; print('  Edited §10.5 tunneling para')

# ═══════════════════════════════════════════════════════════════════════
# 2.  MASTER SUMMARY TABLE — remove charge, spin, asymmetry rows
# ═══════════════════════════════════════════════════════════════════════

tbls = root.findall(f'.//{W("tbl")}')
# Master summary is table 19 (0-indexed)
master_tbl = tbls[19]
rows_before = len(master_tbl.findall(f'{W("tr")}'))
print(f'\nMaster summary table: {rows_before} rows before')

remove_keywords = ['Charge quant.', 'Spin-statistics', 'Baryon asymmetry']
rows_removed_tbl = 0
for tr in list(master_tbl.findall(f'{W("tr")}')):
    row_txt = get_text(tr)
    for kw in remove_keywords:
        if kw in row_txt:
            master_tbl.remove(tr)
            rows_removed_tbl += 1
            print(f'  Removed master-summary row: {row_txt[:60]}')
            break

rows_after = len(master_tbl.findall(f'{W("tr")}'))
print(f'Master summary table: {rows_after} rows after (removed {rows_removed_tbl})')

# ═══════════════════════════════════════════════════════════════════════
# 3.  COMPACT c(x,t) SECTIONS
# ═══════════════════════════════════════════════════════════════════════

# --- §3.3 intro: fix forward reference -----------------------------------
p = find_para(body, 'Section 4 introduced the speed of light as a local dynamical field')
if p:
    set_text(p,
        "The c(x,t) field equation (§4, eqs.\u202f13–13d) has the analytical fixed point "
        "c*\u202f=\u202f0.98506\u202fc\u2080 derived in §4.2. This section presents the "
        "full 3D pseudospectral verification of that prediction."
    )
    edited += 1; print('\n  Fixed §3.3 intro (removed forward ref)')

# --- §3.3.1: remove repeated equations (24h)–(24k); keep heading only -----
# Remove: intro bridge + all equations + their explanatory text
targets_331 = [
    'The self-consistent system couples the Weber-Resonance wave equation to a position-dependent',
    # equation 24h — starts with partial derivative symbol
    '∂²Φ/∂t² = ∇·[c²(x,t)∇Φ]',
    # equation 24i
    'c(x,t) = c₀(1 − β_c Φ²)\t(24i)',
    # equation 24j
    'dc̅/dt = (c_inst − c̅) / τ_relax\t(24j)',
    # explanatory text
    'where c_inst = ⟨c₀(1 − β_c Φ²)⟩ is the instantaneous spatial mean',
    # equation 24k
    'G_eff(k,t) = G_k × exp[−(δc · |k| / σ_ω)²]\t(24k)',
    # trailing explanation
    'where δc = c₀ − c̅(t) is the mean c-depletion. This is the dominant saturation',
]
for target in targets_331:
    if remove_para(body, target):
        removed += 1; print(f'  Removed §3.3.1 para: "{target[:50]}"')

# Insert replacement single paragraph after §3.3.1 heading
# Find the §3.3.1 heading
insert_after = None
for el in body:
    if get_style(el) == 'Heading3' and '3.3.1' in get_text(el):
        insert_after = el
        break
if insert_after is not None:
    idx = list(body).index(insert_after)
    # Build a simple Normal paragraph
    new_p = etree.Element(W('p'))
    r = etree.SubElement(new_p, W('r'))
    t = etree.SubElement(r, W('t'))
    t.set(f'{{{XNS}}}space', 'preserve')
    t.text = (
        "The governing equations — wave equation for Φ with spatially varying c(x,t), "
        "c-depletion relation, mean relaxation, and frequency-sensitive gain G_eff(k,t) — "
        "are those of §4.1 (eqs.\u202f13b–13d), integrated on a 24³ periodic cube using "
        "fourth-order Runge-Kutta at dt\u202f=\u202f0.003 with 2/3-rule dealiasing."
    )
    body.insert(idx + 1, new_p)
    print('  Inserted §3.3.1 replacement paragraph')
else:
    print('  WARNING: §3.3.1 heading not found')

# --- §3.3.2: edit intro para, remove derivation steps (eqs 24l–24n) ------
p = find_para(body, 'As derived in §4.2 (eq. 13e), at the fixed point (dΦ/dt = 0')
if p:
    set_text(p,
        "The Stuart-Landau fixed point (§4.2, eq.\u202f13e) predicts the following "
        "equilibrium values for the simulation parameters "
        "B\u202f=\u202f0.50, \u03b1\u202f=\u202f0.21, \u03b2_c\u202f=\u202f0.50, "
        "Q(12)\u202f=\u202f62.4:"
    )
    edited += 1; print('  Edited §3.3.2 intro para')

# Remove the derivation steps
targets_332 = [
    'G_k × exp[−(δc* · k₁₂ / σ_ω)²] = α\t(24l)',
    'Solving for the equilibrium c-depletion δc* = c₀ − c*:',
    'δc* = (σ_ω / k₁₂) × √[ln(G_k/α)]\t(24m)',
    'The equilibrium RMS amplitude A* is set by requiring c_inst',
    'A* = √(δc* / β_c)\t(24n)',
]
for target in targets_332:
    if remove_para(body, target):
        removed += 1; print(f'  Removed §3.3.2 derivation: "{target[:50]}"')

# "With the simulation parameters..." becomes the table intro — edit it
p = find_para(body, 'With the simulation parameters B = 0.50')
if p:
    # Already fine as context sentence before Table 3d — just keep it
    pass

# --- §4.2 para 202: shorten confirmation sentence ------------------------
p = find_para(body, 'This value has been confirmed numerically by a 3D pseudospectral simulation on a 24³')
if p:
    set_text(p,
        "Confirmed by the 3D pseudospectral simulation of §3.3 (Table\u202f3e): "
        "the mean c̅(t) converges to c* from above in all three independent runs, "
        "with mode selection exact and c-depletion still increasing at T\u202f=\u202f18."
    )
    edited += 1; print('  Shortened §4.2 confirmation para')

# --- §5.3 para 236: trim verbose restatement of c* -----------------------
p = find_para(body, 'That question — what is the self-consistent equilibrium value of the mean speed')
if p:
    set_text(p,
        "The coupled simulation of §3.3 answers this: c̅(t) converges to c* "
        "(eq.\u202f13f), a 1.49\u202f% depletion set entirely by Q(12)\u202f=\u202f62.4. "
        "The bare speed c\u2080 characterises the hypothetical vacuum with no resonance "
        "field; the physical vacuum has the P₁₂ ground state permanently established, "
        "so the observed speed of light is c*."
    )
    edited += 1; print('  Shortened §5.3 para 236')

# ═══════════════════════════════════════════════════════════════════════
# SAVE
# ═══════════════════════════════════════════════════════════════════════
after = len(list(body))
print(f'\nParagraphs before: {before}')
print(f'Paragraphs after:  {after}  (net change {after - before})')
print(f'Edited:  {edited}  paragraphs')
print(f'Removed: {removed}  paragraphs')

tree.write('article_unpacked/word/document.xml',
           xml_declaration=True, encoding='UTF-8', standalone=True)
print('Saved document.xml')
