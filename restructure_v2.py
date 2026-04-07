"""
Restructuring script for create_unified.js — five structural changes:
1. Remove §8.6 (Newton's Gravity)
2. Extract §11.3 (Particle Mass Spectrum) from after §8.6
3. Extract §9.2 (Dirac LNH) from Part II
4. Place §11.3 at end of Part II (before Part III banner)
5. Insert new Part VI (Dirac) before current Part VI (Replacing QM → Part VII)
"""

s = open('create_unified.js').read()

# ── Exact markers ─────────────────────────────────────────────────────────────
MARK_92_START = '// \u2500\u2500 9.2 Dirac'                        # incl. comment before heading
MARK_93_START = '// \u2500\u2500 9.3 Self'                        # marks start of §9.3
MARK_86_START = 'c.push(heading2("8.6 Newton'                 # §8.6 heading line
MARK_113_START = 'c.push(heading2("11.3 The Particle'          # §11.3 heading line
MARK_MASTER   = '// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\n// MASTER SUMMARY TABLE'
MARK_PART3    = '// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\n// PART III \u2014 STOCHASTIC'
MARK_PART6    = '// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\n// PART VI \u2014 REPLACING'

# Find all positions
i92   = s.index(MARK_92_START)
i93   = s.index(MARK_93_START)
i86   = s.index(MARK_86_START)
i113  = s.index(MARK_113_START)
iMast = s.index(MARK_MASTER)
iPt3  = s.index(MARK_PART3)
iPt6  = s.index(MARK_PART6)

print(f"§9.2 block:  {i92} → {i93}")
print(f"§8.6 block:  {i86} → {i113}")
print(f"§11.3 block: {i113} → {iMast}")
print(f"Part III at: {iPt3}")
print(f"Part VI  at: {iPt6}")

# ── Extract blocks ─────────────────────────────────────────────────────────────
# §9.2 block: from marker to (but not including) §9.3 marker
block_92 = s[i92:i93].rstrip()

# §11.3 block: from heading line to (but not including) MASTER SUMMARY
block_113 = s[i113:iMast].rstrip()

# ── Build new Part VI banner (Dirac) ──────────────────────────────────────────
NEW_PART6_BANNER = """// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550
// PART VI \u2014 DIRAC'S LARGE NUMBER HYPOTHESIS
// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550
c.push(pageBreak());
c.push(new Paragraph({
  alignment: AlignmentType.CENTER,
  spacing: { before: 480, after: 480 },
  children: [new TextRun({ text: "Part VI \\u2014 Dirac\\u2019s Large Number Hypothesis", font: "Times New Roman", size: 36, bold: true })]
}));
c.push(heading1("10. Dirac\\u2019s Large Number Hypothesis and Base-12"));
"""

# Convert §9.2 block for Part VI:
# The §9.2 block starts with the comment and heading2("9.2 Dirac...")
# We need to change heading2 → heading2 (keep same level but renumber)
block_92_renamed = block_92.replace(
    'heading2("9.2 Dirac\\u2019s Large Number Hypothesis and Base-12")',
    'heading2("10.1 The Dirac Coincidence")'
).replace(
    'heading3("9.2.1 Exact Identity',
    'heading3("10.1.1 Exact Identity'
).replace(
    'heading3("9.2.2 Zeroth-Order',
    'heading3("10.1.2 Zeroth-Order'
).replace(
    'heading3("9.2.3 N_D is Fixed',
    'heading3("10.1.3 N_D is Fixed'
)

# ── Old Part VI (Replacing QM) becomes Part VII ───────────────────────────────
OLD_PART6_HEADER = '// PART VI \u2014 REPLACING QUANTUM MECHANICS (EXPANDED)'
NEW_PART7_HEADER = '// PART VII \u2014 REPLACING QUANTUM MECHANICS (EXPANDED)'

# ── Assemble the new file ─────────────────────────────────────────────────────
# Segment A: Everything up to and including §9.1 (= up to §9.2 start)
seg_A = s[:i92].rstrip()

# Segment B: §9.3 through end of Part II (= from §9.3 start to Part III banner)
seg_B = s[i93:iPt3].rstrip()

# Append §11.3 (particle masses) to end of Part II
seg_B_plus_113 = seg_B + '\n\n' + '// ── 11.3 Particle Mass Spectrum (moved to Part II) ──\n' + block_113

# Segment C: Part III through end of Part V (= from Part III to Part VI)
seg_C = s[iPt3:iPt6].rstrip()

# Segment D: New Part VI (Dirac) + §9.2 content (renumbered)
seg_D = NEW_PART6_BANNER.rstrip() + '\n\n' + block_92_renamed.rstrip()

# Segment E: Old Part VI → Part VII (from Part VI banner to §8.6)
# Part VI runs from iPt6 to i86
seg_E_raw = s[iPt6:i86].rstrip()
seg_E = seg_E_raw.replace(OLD_PART6_HEADER, NEW_PART7_HEADER)

# Segment F: §8.6 is removed; §11.3 is removed too (both were between i86 and iMast)
# Everything from MASTER SUMMARY onwards:
seg_F = s[iMast:]

# Assemble
new_content = (
    seg_A + '\n\n' +
    seg_B_plus_113 + '\n\n' +
    seg_C + '\n\n' +
    seg_D + '\n\n' +
    seg_E + '\n\n' +
    seg_F
)

open('create_unified.js', 'w').write(new_content)
print(f"\nDone. New file length: {len(new_content)} chars")

# Verify key markers
for label, m in [
    ('§9.2 gone from Part II', '// \u2500\u2500 9.2 Dirac'),
    ('§8.6 removed', '8.6 Newton'),
    ('Part VI = Dirac', 'PART VI \u2014 DIRAC'),
    ('Part VII = Replacing QM', 'PART VII \u2014 REPLACING'),
    ('§11.3 in file (renamed)', '11.3 The Particle'),
    ('§11.3 in Part II', 'moved to Part II'),
]:
    idx = new_content.find(m)
    status = 'FOUND at '+str(idx) if idx>=0 else 'NOT FOUND X'
    print(f"  {label}: {status}")
