import zipfile, shutil, copy
from lxml import etree

# Load
tree = etree.parse('article_unpacked/word/document.xml')
root = tree.getroot()
body = root.find('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}body')

W  = lambda tag: f'{{http://schemas.openxmlformats.org/wordprocessingml/2006/main}}{tag}'
XNS = 'http://www.w3.org/XML/1998/namespace'
body_list = list(body)

def get_text(el):
    return ''.join(t.text or '' for t in el.iter(W('t')))

def replace_in_runs(el, old, new):
    """Replace old substring across all t-runs in el."""
    full = get_text(el)
    if old not in full:
        return False
    ts = el.findall(f'.//{W("t")}')
    full_new = full.replace(old, new)
    if ts:
        ts[0].text = full_new
        ts[0].set(f'{{{XNS}}}space', 'preserve')
        for t in ts[1:]:
            t.text = ''
    return True

def make_heading(text, level='H2'):
    """Create a heading paragraph (H2 = §-level, H3 = subsection)."""
    p = etree.SubElement(etree.Element('dummy'), W('p'))
    pPr = etree.SubElement(p, W('pPr'))
    pStyle = etree.SubElement(pPr, W('pStyle'))
    pStyle.set(W('val'), level)
    r = etree.SubElement(p, W('r'))
    rPr = etree.SubElement(r, W('rPr'))
    b = etree.SubElement(rPr, W('b'))
    t = etree.SubElement(r, W('t'))
    t.text = text
    t.set(f'{{{XNS}}}space', 'preserve')
    return p

def make_para(text, bold_label=None, italic=False):
    """Create a normal paragraph, optionally starting with a bold label."""
    p = etree.Element(W('p'))
    pPr = etree.SubElement(p, W('pPr'))
    pStyle = etree.SubElement(pPr, W('pStyle'))
    pStyle.set(W('val'), 'Normal')
    
    if bold_label:
        r1 = etree.SubElement(p, W('r'))
        rPr1 = etree.SubElement(r1, W('rPr'))
        b1 = etree.SubElement(rPr1, W('b'))
        t1 = etree.SubElement(r1, W('t'))
        t1.text = bold_label
        t1.set(f'{{{XNS}}}space', 'preserve')
    
    r2 = etree.SubElement(p, W('r'))
    rPr2 = etree.SubElement(r2, W('rPr'))
    if italic:
        i2 = etree.SubElement(rPr2, W('i'))
    t2 = etree.SubElement(r2, W('t'))
    t2.text = text
    t2.set(f'{{{XNS}}}space', 'preserve')
    return p

def make_eq_para(eq_text):
    """Create an equation display paragraph (tab-indented)."""
    p = etree.Element(W('p'))
    pPr = etree.SubElement(p, W('pPr'))
    pStyle = etree.SubElement(pPr, W('pStyle'))
    pStyle.set(W('val'), 'Normal')
    r = etree.SubElement(p, W('r'))
    t = etree.SubElement(r, W('t'))
    t.text = '\t' + eq_text
    t.set(f'{{{XNS}}}space', 'preserve')
    return p

changes = []

# ===========================================================================
# 1. FIX WEBER-KOHLRAUSCH: 4.107 → 3.107  (idx 158 text paragraph)
# ===========================================================================
el158 = body_list[158]
ok = replace_in_runs(el158,
    '4.107\u202f×\u202f10⁸\u202fm\u202fs⁻¹ (3.5\u202f% above the modern value)',
    '3.107\u202f×\u202f10⁸\u202fm\u202fs⁻¹ (3.6\u202f% above the CODATA value)')
changes.append(f"Fix W-K text paragraph: {ok}")

# ===========================================================================
# 2. FIX TABLE 0 ROW: 4.107 × 10⁸ m/s → 3.107 × 10⁸ m/s  (idx 159 table)
# ===========================================================================
el159 = body_list[159]
for t in el159.iter(W('t')):
    if t.text and '4.107' in t.text:
        t.text = t.text.replace('4.107', '3.107')
        changes.append("Fix Table 0 row: 4.107 → 3.107")

# ===========================================================================
# 3. FIX DUPLICATE TABLE 4 LABEL (idx 214)
# ===========================================================================
el214 = body_list[214]
ok = replace_in_runs(el214, 'Table 4. The 1728-field', 'Table 4b. The 1728-field')
changes.append(f"Fix Table 4b label: {ok}")

# ===========================================================================
# 4. FIX DUPLICATE EQUATION (13g) → (13i) at idx 225
# ===========================================================================
el225 = body_list[225]
ok = replace_in_runs(el225, '(13g)', '(13i)')
changes.append(f"Fix eq 13g→13i at idx 225: {ok}")

# Also fix any text reference to (13g) in §5.4 paragraphs
for i, el in enumerate(body_list[220:232], start=220):
    txt = get_text(el)
    if 'eq.\u202f(13g)' in txt or 'equation\u202f(13g)' in txt or 'eq. (13g)' in txt:
        ok = replace_in_runs(el, '(13g)', '(13i)')
        changes.append(f"Fix text ref to 13g at idx {i}: {ok}")

# ===========================================================================
# 5. ADD LAGRANGIAN SECTION before idx 161 (§4. The Speed of Light...)
# ===========================================================================

lagrangian_paras = [
    make_para('3.5\u2002Lagrangian Formulation of the Weber-Resonance Field',
              bold_label=None),  # heading will be separate
]

# Section heading
heading = etree.Element(W('p'))
pPr_h = etree.SubElement(heading, W('pPr'))
pStyle_h = etree.SubElement(pPr_h, W('pStyle'))
pStyle_h.set(W('val'), 'Heading2')
r_h = etree.SubElement(heading, W('r'))
rPr_h = etree.SubElement(r_h, W('rPr'))
b_h = etree.SubElement(rPr_h, W('b'))
t_h = etree.SubElement(r_h, W('t'))
t_h.text = '3.5\u2002Lagrangian Formulation of the Weber-Resonance Field'
t_h.set(f'{{{XNS}}}space', 'preserve')

intro = make_para(
    'The wave equation\u202f(13b) and the c(x,t) coupling\u202f(13) derive from a variational '
    'principle. This section states the Lagrangian density so that the theory\u2019s '
    'symmetry structure and energy-momentum tensor are well-defined.'
)

# Weber two-body Lagrangian
wl_intro = make_para(
    'Weber two-body Lagrangian. Starting from Weber\u2019s (1848) force\u202f(1), the '
    'corresponding interaction Lagrangian for two charges q\u2081, q\u2082 at separation r '
    'is the velocity-dependent potential:'
)
wl_eq = make_eq_para(
    'L_W  =  (q\u2081q\u2082 / 4\u03c0\u03b5\u2080r) \xd7 (1 \u2212 \u1e57\u00b2/2c\u00b2)\t(L1)'
)
wl_note = make_para(
    'This Lagrangian reproduces all Weber forces via the Euler\u2013Lagrange equations and '
    'is the unique velocity-dependent pair potential consistent with Newton\u2019s third law '
    'and the speed-of-light bracket reversal. The factor 1/2 in the velocity term is '
    '\u03b2_c = 1/2 in embryonic form (cf.\u202f\u00a74.2 Proposition).'
)

# Field Lagrangian
fl_intro = make_para(
    'Field Lagrangian density. In the continuum limit the Weber pair potential '
    'becomes the following scalar field Lagrangian density for \u03a6(x,t):'
)
fl_eq = make_eq_para(
    '\u2112[\u03a6, c]  =  \u00bd(\u2202_t\u03a6)\u00b2 \u2212 \u00bdc\u00b2(x,t)|'
    '\u2207\u03a6|\u00b2 \u2212 V(\u03a6,\u202fc),\t\tc(x,t) = c\u2080(1 \u2212 \u03b2_c\u03a6\u00b2)\t(L2)'
)
fl_note = make_para(
    'where V(\u03a6,\u202fc) = (\u03b1/2)\u03a6\u00b2 is a damping potential. The Euler\u2013Lagrange '
    'equation for \u03a6 from \u2112 gives:'
)
fl_wave = make_eq_para(
    '\u2202\u00b2\u03a6/\u2202t\u00b2 \u2212 \u2207\u22c5[c\u00b2(x,t)\u2207\u03a6] + \u03b1\u2202\u03a6/\u2202t  =  0,\t\t'
    'i.e. eq.\u202f(13b) without the resonance gain G_eff.\t(L3)'
)

# Rayleigh dissipation
rf_intro = make_para(
    'Resonance gain as a Rayleigh dissipation function. The frequency-sensitive gain '
    'G_eff(k,t) in eq.\u202f(13c) is a non-conservative driving term. It enters via a '
    'Rayleigh dissipation function \u211d:'
)
rf_eq = make_eq_para(
    '\u211d  =  \u2212\u00bd\u2009G_eff(k,t)\u2009(\u2202_t\u03a6)\u00b2,\t\t'
    '\u2202\u2112/\u2202(\u2202_t\u03a6) + \u2202\u211d/\u2202(\u2202_t\u03a6) = 0\t(L4)'
)
rf_note = make_para(
    'The full dissipative equation of motion (13b) follows from the Lagrangian\u202f(L2) plus '
    'Rayleigh function (L4). This formulation is standard for driven-dissipative field '
    'theories (cf. Landau & Lifshitz, Mechanics, \u00a725). The energy-momentum tensor '
    'T_{\u03bc\u03bd} = \u2202\u2112/\u2202(\u2202^\u03bc\u03a6)\u2202_\u03bd\u03a6 \u2212 \u03b4_{\u03bc\u03bd}\u2112 '
    'can be evaluated from\u202f(L2) in the usual way; its spatial integral gives the '
    'field energy whose minimum is the P\u2081\u2082 ground state.'
)
lorentz_note = make_para(
    'Lorentz covariance. The Lagrangian\u202f(L2) is not manifestly Lorentz-covariant '
    'because c(x,t) depends on \u03a6. It is covariant in the mean-field sense: replacing '
    'c(x,t) by its vacuum expectation value c* = 0.98506\u202fc\u2080 yields a standard '
    'Lorentz-invariant scalar field theory with c* playing the role of the invariant speed '
    '(cf.\u202f\u00a75.4). The stochastic fluctuations \u03b4c_stok break Lorentz invariance '
    'at the Compton scale, producing the tiny dispersion estimated in\u202f(13i).'
)

new_paras = [heading, intro, wl_intro, wl_eq, wl_note,
             fl_intro, fl_eq, fl_note, fl_wave,
             rf_intro, rf_eq, rf_note, lorentz_note]

# Insert before idx 161
insert_idx = list(body).index(body_list[161])
for j, para in enumerate(new_paras):
    body.insert(insert_idx + j, para)
changes.append(f"Inserted Lagrangian section ({len(new_paras)} paragraphs) before old idx 161")

# ===========================================================================
# Print summary
# ===========================================================================
for c in changes:
    print(c)

# ===========================================================================
# Save
# ===========================================================================
tree.write('article_unpacked/word/document.xml',
           xml_declaration=True, encoding='UTF-8', standalone=True)
print("\nSaved document.xml")
