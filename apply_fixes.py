"""
apply_fixes.py
Apply all improvement-document fixes to article_unpacked/word/document.xml
"""
import re, copy
from lxml import etree

XML_PATH = 'article_unpacked/word/document.xml'
NS   = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
W    = lambda tag: f'{{{NS}}}{tag}'
ns   = {'w': NS}

tree = etree.parse(XML_PATH)
root = tree.getroot()
paras = root.findall('.//w:p', ns)

def ptext(p):
    return ''.join(t.text or '' for t in p.findall('.//w:t', ns))

def replace_in_para(p, old, new):
    """Replace substring across all w:t nodes in a paragraph (may span runs)."""
    full = ptext(p)
    if old not in full:
        return False
    # Simple case: find the w:t that contains the substring and replace
    for t_el in p.findall('.//w:t', ns):
        if t_el.text and old in t_el.text:
            t_el.text = t_el.text.replace(old, new)
            return True
    # Hard case: replacement spans multiple runs — rebuild into first run
    runs = p.findall('.//w:r', ns)
    combined = ''.join((r.find(W('t')) .text or '') if r.find(W('t')) is not None else '' for r in runs)
    if old in combined:
        new_combined = combined.replace(old, new, 1)
        # put new text in first run's w:t, clear the rest
        first_t = None
        for r in runs:
            t_el = r.find(W('t'))
            if t_el is not None:
                if first_t is None:
                    first_t = t_el
                    t_el.text = new_combined
                    if new_combined and (new_combined[0] == ' ' or new_combined[-1] == ' '):
                        t_el.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
                else:
                    t_el.text = ''
        return True
    return False

def log(msg):
    print(f"  ✓ {msg}")

# ─────────────────────────────────────────────────────────────────────────────
# 1. FIX §1 SUBSECTION ORDER: 1.5→1.2, 1.2→1.3, 1.3→1.4, 1.4→1.5
# ─────────────────────────────────────────────────────────────────────────────
print("\n=== 1. §1 Subsection order ===")

# Find the heading paragraphs by their text content
heading_fixes = {
    "1.5 How Weber": "1.2 How Weber",
    "1.2 The Retarded": "1.3 The Retarded",
    "1.3 The Phase-Resonance": "1.4 The Phase-Resonance",
    "1.4 Why This Is": "1.5 Why This Is",
}
for p in paras:
    txt = ptext(p)
    for old, new in heading_fixes.items():
        if txt.startswith(old):
            if replace_in_para(p, old, new):
                log(f"Heading renamed: '{old[:30]}' → '{new[:30]}'")

# ─────────────────────────────────────────────────────────────────────────────
# 2. APPENDIX B RENUMBER: new B.6/B.7/B.8 → B.8/B.9/B.10
# (Old B.6/B.7 stay; new Phase-7 sections come after them and get higher numbers)
# ─────────────────────────────────────────────────────────────────────────────
print("\n=== 2. Appendix B renumbering ===")
b_renames = {
    "B.6 Phase 7A:": "B.8 Phase 7A:",
    "B.7 Phase 7B:": "B.9 Phase 7B:",
    "B.8 Phase 7C:": "B.10 Phase 7C:",
}
for p in paras:
    txt = ptext(p)
    for old, new in b_renames.items():
        if old in txt:
            if replace_in_para(p, old, new):
                log(f"Appendix B heading: '{old}' → '{new}'")

# ─────────────────────────────────────────────────────────────────────────────
# 3. FIX §8.3 DEAD REFERENCE to §8.8
# ─────────────────────────────────────────────────────────────────────────────
print("\n=== 3. §8.3 dead reference ===")
dead_ref = "Fermions (odd-k coset modes; see section 8.8)"
fix_ref  = "Fermions (odd-k coset modes; see §7)"
for p in paras:
    if dead_ref in ptext(p):
        if replace_in_para(p, dead_ref, fix_ref):
            log("Replaced dead '§8.8' reference with '§7'")

# ─────────────────────────────────────────────────────────────────────────────
# 4. REMOVE NEWTON GRAVITY ROWS FROM TABLE 7
# Paras [663-666]: "Newton gravity", "F = Gm₁m₂/r²", "F = (φ₁φ₂/...", "Gravity = residual..."
# These are 4 w:p inside a table row — find and remove the entire w:tr
# ─────────────────────────────────────────────────────────────────────────────
print("\n=== 4. Remove Newton gravity table row ===")
# Walk all tables to find the row containing "Newton gravity"
for tbl in root.findall('.//w:tbl', ns):
    for tr in tbl.findall('.//w:tr', ns):
        row_text = ''.join(
            (t.text or '') for t in tr.findall('.//w:t', ns)
        )
        if 'Newton gravity' in row_text:
            tbl.remove(tr)
            log("Removed Newton gravity row from Table 7")
            break

# ─────────────────────────────────────────────────────────────────────────────
# 5. FIX Q(12) "global peak" → "local maximum" in Table 9d
# ─────────────────────────────────────────────────────────────────────────────
print("\n=== 5. Q(12) 'global peak' → 'local maximum' ===")
for p in paras:
    if '(global peak)' in ptext(p):
        if replace_in_para(p, '(global peak)', '(local max.)'):
            log("Fixed '(global peak)' → '(local max.)' in Table 9d")

# Also fix Q(12) claim in Table 9a caption (para 243)
for p in paras:
    txt = ptext(p)
    if 'Q(12) achieves the sharpest local maximum' in txt:
        log("Table 9a caption already uses 'local maximum' — OK")
        break

# ─────────────────────────────────────────────────────────────────────────────
# 6. FIX "two independent arguments" → "five independent arguments" in §9.1
# ─────────────────────────────────────────────────────────────────────────────
print("\n=== 6. §9.1 'two → five' arguments ===")
two_args = "two independent arguments: an algebraic constraint from the Standard Model, and a resonance quality factor that peaks sharply at N = 12."
five_args = ("five independent arguments: an algebraic constraint from the Standard Model, "
             "a resonance quality factor with a sharp local maximum at N\u202f=\u202f12, "
             "a Hubble cavity cutoff confirmation, a physical constants fit, "
             "and a full dynamical pseudospectral simulation on S\u00B2.")
for p in paras:
    if "two independent arguments" in ptext(p):
        if replace_in_para(p, two_args, five_args):
            log("Fixed 'two → five' independent arguments in §9.1")

# ─────────────────────────────────────────────────────────────────────────────
# 7. REDUCE c* = 0.98506 REPETITIONS
#    Keep: §3.2 eq (para 443), Table 2 (para 424), table cells (99, 309, 330)
#    Reduce: abstract para 15, paras 322, 485, 488
# ─────────────────────────────────────────────────────────────────────────────
print("\n=== 7. Reduce c* = 0.98506 repetitions ===")

reductions = [
    # (old_substring, new_substring, description)
    (
        "shows the mean speed of light converging to a fixed-point value c* = 0.98506 c₀ (Δc/c₀ = 1.49%), derived from the Stuart-Landau gain balance controlled by the Q(12) = 62.4 resonance bandwidth.",
        "confirms the mean speed of light converges to the fixed-point value c* (Δc/c₀ = 1.49%, eq.\u202f13f) determined by the P₁₂ resonance bandwidth.",
        "Abstract para 15: second c* = 0.98506"
    ),
    (
        "approaches c* = 0.98506 from above.",
        "approaches the fixed-point c* from above.",
        "Para 322: c* = 0.98506 in convergence text"
    ),
    (
        "converges to a fixed-point value c* = 0.98506 c₀, a depletion of exactly 1.49% below the bare vacuum value c₀.",
        "converges to the fixed-point value c* (eq.\u202f13f), a depletion of 1.49% below the bare vacuum value c₀.",
        "Para 485: c* = 0.98506 in §4 text"
    ),
    (
        "c* = 0.98506 c₀ (Section 3.2) and",
        "c* (Section\u202f3.2) and",
        "Para 488: c* = 0.98506 in Lorentz invariance text"
    ),
]

for old, new, desc in reductions:
    found = False
    for p in paras:
        if old in ptext(p):
            if replace_in_para(p, old, new):
                log(desc)
                found = True
                break
    if not found:
        print(f"  ! Not found: {desc[:60]}")

# ─────────────────────────────────────────────────────────────────────────────
# 8. ADD DARK MATTER FOOTNOTE NOTE AFTER TABLE CAPTION
#    Find the "Dark matter %" row formula cell "(11/12)²" and add a "†" marker
#    Then add a note after the master summary table caption
# ─────────────────────────────────────────────────────────────────────────────
print("\n=== 8. Dark matter clarification ===")

# Find paragraph containing "(11/12)²" that's a table cell formula for dark matter
# The table structure has: row = [Dark matter %, (11/12)², 84.0%, 84.3%, 0.4%, O, Confirmed]
# Add a dagger after "(11/12)²" and add a footnote marker

# Strategy: find the para "(11/12)²" near "Dark matter %" and add "†" marker
dm_formula_found = False
for i, p in enumerate(paras):
    if ptext(p).strip() == '(11/12)²':
        # Check context — previous para should be "Dark matter %"
        if i > 0 and 'Dark matter' in ptext(paras[i-1]):
            if replace_in_para(p, '(11/12)²', '(11/12)² †'):
                log("Added † marker to dark matter formula cell")
                dm_formula_found = True
                break

if not dm_formula_found:
    print("  ! Dark matter (11/12)² cell not found in expected position")

# Find the master summary table caption paragraph and add the footnote note
for p in paras:
    txt = ptext(p)
    if 'Table' in txt and 'Master' in txt and 'Summary' in txt:
        old_caption = txt
        new_addition = " † Dark matter percentage is Ω_dm/(Ω_dm + Ω_b) ≈ 84%; this is the fraction of baryonic + dark matter, not of total energy density (Planck 2018: 0.843 ± 0.004)."
        if new_addition not in txt:
            # Append to the last w:t in this para
            t_els = p.findall('.//w:t', ns)
            if t_els:
                last_t = t_els[-1]
                last_t.text = (last_t.text or '') + new_addition
                last_t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
                log("Added dark matter % footnote to master summary table caption")
        break

# ─────────────────────────────────────────────────────────────────────────────
# 9. §9.3.2 STUART-LANDAU — ADD BACK-REFERENCE TO §3.2
# ─────────────────────────────────────────────────────────────────────────────
print("\n=== 9. §9.3.2 Stuart-Landau back-reference ===")
sl_intro = "At the fixed point (dΦ/dt = 0 for the amplitude envelope), the net gain for l = 12 modes must vanish:"
sl_new   = "As derived in §3.2 (eq. 13e), at the fixed point (dΦ/dt = 0 for the amplitude envelope), the net gain for l\u202f=\u202f12 modes must vanish:"
for p in paras:
    if sl_intro in ptext(p):
        if replace_in_para(p, sl_intro, sl_new):
            log("Added §3.2 back-reference to §9.3.2 Stuart-Landau text")
        break

# ─────────────────────────────────────────────────────────────────────────────
# 10. §9 INTRO — ADD FORWARD POINTER after Z₁₂ intro paragraphs
# ─────────────────────────────────────────────────────────────────────────────
print("\n=== 10. §9 intro — compress / add forward pointer ===")
# Find the gauge bosons intro para and append a forward pointer sentence
gauge_bosons_txt = "12 gauge bosons: |Z₁₂| = 12 = 8 gluons + W± + Z + γ. The total number of gauge bosons equals the order of the group."
gauge_bosons_new = ("12 gauge bosons: |Z₁₂| = 12 = 8 gluons + W± + Z + γ. The total number of gauge bosons equals the order of the group. "
                    "The uniqueness of N = 12 — established through five independent lines of evidence — is demonstrated in §9.1.")
for p in paras:
    if gauge_bosons_txt in ptext(p):
        if replace_in_para(p, gauge_bosons_txt, gauge_bosons_new):
            log("Added 'five independent lines of evidence' forward pointer to §9 intro")
        break

# ─────────────────────────────────────────────────────────────────────────────
# 11. TABLE 7 CAPTION — UPDATE since Newton row is removed
# ─────────────────────────────────────────────────────────────────────────────
print("\n=== 11. Update Table 7 caption ===")
old_cap = "Table 7. Quantum equations — standard form versus Weber-Resonance."
new_cap = "Table 7. Quantum equations — standard form versus Weber-Resonance equivalents (five replacements)."
for p in paras:
    if old_cap in ptext(p):
        if replace_in_para(p, old_cap, new_cap):
            log("Updated Table 7 caption")
        break

# ─────────────────────────────────────────────────────────────────────────────
# SAVE
# ─────────────────────────────────────────────────────────────────────────────
print("\n=== Saving ===")
tree.write(XML_PATH, xml_declaration=True, encoding='UTF-8', standalone=True)
print("  ✓ Saved to", XML_PATH)
