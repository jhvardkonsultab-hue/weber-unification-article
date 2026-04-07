"""
insert_duality.py
Inserts §4.3 Weber-Metric Duality section before the §5 heading.
"""
import copy
from lxml import etree

XML_PATH = 'article_unpacked/word/document.xml'
NS   = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
W    = lambda tag: f'{{{NS}}}{tag}'
XMLSP = 'http://www.w3.org/XML/1998/namespace'
PRESERVE = f'{{{XMLSP}}}space'

tree = etree.parse(XML_PATH)
root = tree.getroot()
body = root.find(W('body'))

def ptext(el):
    return ''.join(t.text or '' for t in el.iter(W('t')))

# ── helpers to build paragraphs ───────────────────────────────────────────────

def make_h2(text):
    p = etree.Element(W('p'))
    pPr = etree.SubElement(p, W('pPr'))
    pStyle = etree.SubElement(pPr, W('pStyle'))
    pStyle.set(W('val'), 'Heading2')
    sp = etree.SubElement(pPr, W('spacing'))
    sp.set(W('before'), '280')
    sp.set(W('after'), '160')
    r = etree.SubElement(p, W('r'))
    rPr = etree.SubElement(r, W('rPr'))
    for tag in ['b', 'bCs']:
        etree.SubElement(rPr, W(tag))
    sz = etree.SubElement(rPr, W('sz'));   sz.set(W('val'), '28')
    szc= etree.SubElement(rPr, W('szCs')); szc.set(W('val'),'28')
    t = etree.SubElement(r, W('t'))
    t.text = text
    if text and (text[0]==' ' or text[-1]==' '):
        t.set(PRESERVE, 'preserve')
    return p

def make_h3(text):
    p = etree.Element(W('p'))
    pPr = etree.SubElement(p, W('pPr'))
    pStyle = etree.SubElement(pPr, W('pStyle'))
    pStyle.set(W('val'), 'Heading3')
    sp = etree.SubElement(pPr, W('spacing'))
    sp.set(W('before'), '200')
    sp.set(W('after'), '120')
    r = etree.SubElement(p, W('r'))
    rPr = etree.SubElement(r, W('rPr'))
    for tag in ['b', 'bCs']:
        etree.SubElement(rPr, W(tag))
    sz = etree.SubElement(rPr, W('sz'));   sz.set(W('val'), '24')
    szc= etree.SubElement(rPr, W('szCs')); szc.set(W('val'),'24')
    t = etree.SubElement(r, W('t'))
    t.text = text
    if text and (text[0]==' ' or text[-1]==' '):
        t.set(PRESERVE, 'preserve')
    return p

def make_body(text):
    p = etree.Element(W('p'))
    pPr = etree.SubElement(p, W('pPr'))
    sp = etree.SubElement(pPr, W('spacing'))
    sp.set(W('before'), '80')
    sp.set(W('after'), '80')
    r = etree.SubElement(p, W('r'))
    t = etree.SubElement(r, W('t'))
    t.text = text
    t.set(PRESERVE, 'preserve')
    return p

def make_display(text):
    """Indented display equation / formula paragraph."""
    p = etree.Element(W('p'))
    pPr = etree.SubElement(p, W('pPr'))
    sp = etree.SubElement(pPr, W('spacing'))
    sp.set(W('before'), '60')
    sp.set(W('after'), '60')
    ind = etree.SubElement(pPr, W('ind'))
    ind.set(W('left'), '720')
    r = etree.SubElement(p, W('r'))
    rPr = etree.SubElement(r, W('rPr'))
    # italic for math
    etree.SubElement(rPr, W('i'))
    etree.SubElement(rPr, W('iCs'))
    t = etree.SubElement(r, W('t'))
    t.text = text
    t.set(PRESERVE, 'preserve')
    return p

# ── content paragraphs ────────────────────────────────────────────────────────

new_paras = [
    make_h2('4.3\u2002The Weber-Metric Duality: Two Complementary Interpretations of c(x,t)'),

    make_body(
        'The framework of §\u202f4.1–4.2 rests on a variable local speed of light c(x,t) = c₀(1\u202f−\u202fβ_c\u202fΦ²)\u202f+\u202fδc_stok. '
        'This raises a natural question: is the variability of c a property of a dynamical field propagating through flat spacetime, '
        'or can it be equivalently recast as a constant c₀ with a curved background metric? '
        'Both representations appear in classical and semiclassical physics. This section demonstrates their mathematical equivalence '
        'for the main predictions, identifies the one experimental signature that can distinguish them, and argues that the helium '
        'perturbation mechanism provides a physical reason to favour the field interpretation.'
    ),

    make_h3('4.3.1\u2002Mathematical Equivalence'),

    make_body(
        'A spatially varying speed of light c(x,t) induces an effective Lorentzian metric on flat spacetime. '
        'Defining the conformal factor n²(x,t)\u202f=\u202fc₀²/c²(x,t), the effective metric seen by electromagnetic waves is'
    ),
    make_display('g_μν^eff  =  diag(−c²(x,t),  1,  1,  1)  =  n²(x,t) × diag(−c₀²,  n⁻²,  n⁻²,  n⁻²),\t(13g)'),
    make_body(
        'so that null geodesics in the c(x,t) field coincide, to first order in Φ², with geodesics in a curved background with '
        'metric g_μν = diag(−1, n²(x,t), n²(x,t), n²(x,t)). The two descriptions are therefore dual: they yield '
        'identical eigenmode spectra (§\u202f3.1), the same physical constants (μ, α, r_p; §\u202f2), the same flat galaxy '
        'rotation curves (§\u202f8.5), and the same Dirac Large Number (§\u202f9) expressed either as a field-theoretic '
        'balance or as a ratio of curvature scales. The numerical predictions of this paper are independent of which '
        'interpretation is adopted.'
    ),

    make_h3('4.3.2\u2002Wave-Particle Duality as Field Resonance'),

    make_body(
        'In the field interpretation a particle is a localised, phase-stabilised concentration of the Weber-Resonance '
        'field Φ — a non-linear soliton (or "breather") in which the depletion term −β_c\u202fΦ² creates a local potential '
        'well trapping energy against dispersal:'
    ),
    make_display('c_local  =  c₀(1 − β_c Φ_node²)  <  c₀     ⟹     group velocity ≠ phase velocity.'),
    make_body(
        'The wave nature of the particle is the global P₁₂-projected field envelope; the particle nature is the '
        'non-linear self-trapping at the field node. Wave-particle duality is thereby a classical consequence of the '
        'non-linear wave equation (13b) rather than a quantum postulate. '
        'In the geometric interpretation the same localisation corresponds to a region of enhanced metric curvature '
        'whose size is fixed by the P₁₂ resonance radius. Both descriptions assign the same mass to the node and the '
        'same scattering cross-section, so no measurement internal to the node can distinguish them.'
    ),
    make_body(
        'Crucially, because the helium fraction Y_p modulates the medium\'s effective coupling β_c — it acts as '
        'a "dopant" that shifts the local stiffness of the wave-carrying medium — it alters the equilibrium size '
        'and binding energy of each breather node. This is why the helium correction enters the mass ratio μ '
        'multiplicatively (§\u202f2.4) rather than additively: in the field picture it changes the medium, not the mode '
        'count; in the geometric picture it shifts the conformal factor n² uniformly, renormalising both μ and α by '
        'the same helium-fraction prefactor.'
    ),

    make_h3('4.3.3\u2002The Distinguishing Signature: The Drift Ratio −18'),

    make_body(
        'Although the two interpretations are numerically equivalent for static predictions, they differ for cosmological '
        'drift. A generic conformal rescaling of the metric couples all dimensionless constants through a single conformal '
        'factor. Under a shift δc₀/c₀ in the vacuum speed, dimensional analysis gives'
    ),
    make_display('δμ/μ  ≈  +δα/α     (geometric / conformal rescaling),'),
    make_body(
        'a positive unit correlation. The Weber-Resonance field equation predicts instead (§\u202f1.3)'
    ),
    make_display('Δμ/μ  =  −18 × Δα/α.     (13h)'),
    make_body(
        'The factor −18 is not a free parameter. It arises from the specific weight ratio of the acceleration '
        'bracket to the velocity bracket in Weber\'s force law (eq.\u202f1): the inertia kernel (responsible for μ via the '
        'three-dimensional mode volume 12³) scales with the accelerative term +ü·r/c², while the fine-structure '
        'coupling (responsible for α via the one-dimensional mode density) scales with the velocity term −ṙ²/(2c²). '
        'When the background c-field drifts, these two kernels respond with opposite signs and an amplitude ratio of '
        'approximately 2\u202f×\u202f12³/(4π)\u202f≈\u202f18. A generic metric rescaling cannot reproduce this specific sign '
        'and magnitude without additional tunable parameters.'
    ),
    make_body(
        'The drift ratio −18 is therefore a unique signature of the Weber acceleration structure. Its measurement '
        'by the ESPRESSO spectrograph or the Extremely Large Telescope (ELT) will definitively distinguish the '
        'two interpretations: confirmation of the anticorrelation at factor 18 falsifies every conformal-rescaling '
        'model and confirms the Weber-field origin of the constants.'
    ),
    make_body(
        'A second distinguishing test is photon dispersion. The stochastic field δc_stok produces a minute, '
        'energy-dependent phase-velocity variance σ_c² ~ 10⁻⁸\u202fc₀², which would manifest as a Lorentz-invariance '
        'violation (LIV) of order (E/E_Pl)² in gamma-ray burst arrival times. The geometric interpretation '
        'predicts no such dispersion, since locally c is always c₀. Current Fermi-LAT constraints on LIV are '
        'compatible with σ_c ~ 10⁻⁴\u202fc₀ at the Compton scale (§\u202f5.4), leaving the field interpretation viable '
        'but testable with next-generation gamma-ray observatories.'
    ),
]

# ── find the §5 heading and insert before it ──────────────────────────────────
children = list(body)
insert_idx = None
for i, el in enumerate(children):
    txt = ptext(el)
    if '5. Fundamental Constants as Emergent Field Properties' in txt:
        insert_idx = i
        break

if insert_idx is None:
    raise RuntimeError("Could not find §5 heading")

print(f"Inserting {len(new_paras)} elements before body child index {insert_idx}")

for j, para in enumerate(reversed(new_paras)):
    body.insert(insert_idx, para)

# ── save ──────────────────────────────────────────────────────────────────────
tree.write(XML_PATH, xml_declaration=True, encoding='UTF-8', standalone=True)
print("Saved.")

# ── quick verification ────────────────────────────────────────────────────────
tree2 = etree.parse(XML_PATH)
body2 = tree2.getroot().find(W('body'))
children2 = list(body2)
print("\n=== Verification: paragraphs around insertion point ===")
for el in children2[insert_idx-2 : insert_idx + len(new_paras) + 2]:
    print(f"  {ptext(el)[:80]}")
