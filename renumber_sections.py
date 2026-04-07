"""
renumber_sections.py
Full sequential renumbering of sections to match document reading order.

Document order:  §1  §2  §9  §3  §4  §5  §6  §7  §10  §8  §12  §13
Sequential new:  §1  §2  §3  §4  §5  §6  §7  §8  §9   §10 §11  §12

Specific mappings
-----------------
§9   → §3   (Standard Model Content)
§9.1.x → §3.1.x
§9.3.x → §3.3.x
§11.3  → §3.4   (Particle Mass Spectrum — in same Part II block)
§3   → §4   (Speed of Light)
§3.x → §4.x
§4   → §5   (Fundamental Constants)
§4.x → §5.x
§5   → §6   (e as Foundation)
§6   → §7   (Fine-Structure Constant)
§7   → §8   (Unification)
§7.x → §8.x
§10  → §9   (Dirac LNH)
§10.x → §9.x
§8   → §10  (QM replacements)
§8.x → §10.x
§12  → §11  (Master Summary)
§13  → §12  (Conclusions)
"""
import re
from lxml import etree

XML_PATH = 'article_unpacked/word/document.xml'
NS  = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
W   = lambda tag: f'{{{NS}}}{tag}'
XMLSP = 'http://www.w3.org/XML/1998/namespace'

tree = etree.parse(XML_PATH)
root = tree.getroot()

# ─────────────────────────────────────────────────────────────────────────────
# Step 1: collect all w:t text nodes
# ─────────────────────────────────────────────────────────────────────────────
all_t_nodes = root.findall(f'.//{W("t")}')
total_changes = 0

# ─────────────────────────────────────────────────────────────────────────────
# Step 2: define placeholder-based replacement on a single string
# ─────────────────────────────────────────────────────────────────────────────
# We replace old strings → TEMP tokens → new strings.
# Order matters: replace LONGEST/most specific first to avoid partial hits.

def make_replacements():
    """Return list of (old, TEMP_placeholder, new) triples, ordered longest-first."""
    r = []

    # ── §11.3 → §3.4 (before §11 which doesn't otherwise appear, special case)
    old_113 = ['11.3 The Particle Mass Spectrum',
               '§\u202f11.3', '§11.3', 'Section\u202f11.3', 'Section 11.3',
               '11.3']
    # We'll do §11.3 → TEMP113 → 3.4 carefully so standalone "11" elsewhere is unaffected

    # Build mapping: (old, new)
    pairs_heading = [
        # §9.x.y → §3.x.y  (heading text, longest first)
        ('9.1.5', 'TSEC3P1P5'),
        ('9.1.4', 'TSEC3P1P4'),
        ('9.1.3', 'TSEC3P1P3'),
        ('9.1.2', 'TSEC3P1P2'),
        ('9.1.1', 'TSEC3P1P1'),
        ('9.3.5', 'TSEC3P3P5'),
        ('9.3.4', 'TSEC3P3P4'),
        ('9.3.3', 'TSEC3P3P3'),
        ('9.3.2', 'TSEC3P3P2'),
        ('9.3.1', 'TSEC3P3P1'),
        ('9.3',   'TSEC3P3'),
        ('9.1',   'TSEC3P1'),
        ('11.3',  'TSEC3P4'),   # § 11.3 → §3.4
        # §10.x → §9.x  (before §10 → §9)
        ('10.1.3', 'TSEC9P1P3'),
        ('10.1.2', 'TSEC9P1P2'),
        ('10.1.1', 'TSEC9P1P1'),
        ('10.1',  'TSEC9P1'),
        # §8.x → §10.x  (before §8 → §10)
        ('8.5.1', 'TSEC10P5P1'),
        ('8.4.1', 'TSEC10P4P1'),
        ('8.3.1', 'TSEC10P3P1'),
        ('8.2.1', 'TSEC10P2P1'),
        ('8.1.1', 'TSEC10P1P1'),
        ('8.5',   'TSEC10P5'),
        ('8.4',   'TSEC10P4'),
        ('8.3',   'TSEC10P3'),
        ('8.2',   'TSEC10P2'),
        ('8.1',   'TSEC10P1'),
        # §7.x → §8.x  (before §7 → §8)
        ('7.5',   'TSEC8P5'),
        ('7.4',   'TSEC8P4'),
        ('7.3',   'TSEC8P3'),
        ('7.2',   'TSEC8P2'),
        ('7.1',   'TSEC8P1'),
        # §4.x → §5.x  (before §4 → §5)
        ('4.4',   'TSEC5P4'),
        ('4.3',   'TSEC5P3'),
        ('4.2',   'TSEC5P2'),
        ('4.1',   'TSEC5P1'),
        # §3.x → §4.x  (before §3 → §4, after §9.x already replaced)
        ('3.2',   'TSEC4P2'),
        ('3.1',   'TSEC4P1'),
    ]

    final_pairs = [
        ('TSEC3P1P5', '3.1.5'),
        ('TSEC3P1P4', '3.1.4'),
        ('TSEC3P1P3', '3.1.3'),
        ('TSEC3P1P2', '3.1.2'),
        ('TSEC3P1P1', '3.1.1'),
        ('TSEC3P3P5', '3.3.5'),
        ('TSEC3P3P4', '3.3.4'),
        ('TSEC3P3P3', '3.3.3'),
        ('TSEC3P3P2', '3.3.2'),
        ('TSEC3P3P1', '3.3.1'),
        ('TSEC3P3',   '3.3'),
        ('TSEC3P1',   '3.1'),
        ('TSEC3P4',   '3.4'),
        ('TSEC9P1P3', '9.1.3'),
        ('TSEC9P1P2', '9.1.2'),
        ('TSEC9P1P1', '9.1.1'),
        ('TSEC9P1',   '9.1'),
        ('TSEC10P5P1','10.5.1'),
        ('TSEC10P4P1','10.4.1'),
        ('TSEC10P3P1','10.3.1'),
        ('TSEC10P2P1','10.2.1'),
        ('TSEC10P1P1','10.1.1'),
        ('TSEC10P5',  '10.5'),
        ('TSEC10P4',  '10.4'),
        ('TSEC10P3',  '10.3'),
        ('TSEC10P2',  '10.2'),
        ('TSEC10P1',  '10.1'),
        ('TSEC8P5',   '8.5'),
        ('TSEC8P4',   '8.4'),
        ('TSEC8P3',   '8.3'),
        ('TSEC8P2',   '8.2'),
        ('TSEC8P1',   '8.1'),
        ('TSEC5P4',   '5.4'),
        ('TSEC5P3',   '5.3'),
        ('TSEC5P2',   '5.2'),
        ('TSEC5P1',   '5.1'),
        ('TSEC4P2',   '4.2'),
        ('TSEC4P1',   '4.1'),
    ]
    return pairs_heading, final_pairs


PAIRS_HEADING, FINAL_PAIRS = make_replacements()

# Top-level section-number mapping (applied after subsection pass)
# Applied to whole-section numbers only (with word boundaries via lookbehind/lookahead)
TOP_LEVEL_MAP = {
    '9':  'TTOP3',
    '3':  'TTOP4',
    '4':  'TTOP5',
    '5':  'TTOP6',
    '6':  'TTOP7',
    '7':  'TTOP8',
    '10': 'TTOP9',
    '8':  'TTOP10',
    '12': 'TTOP11',
    '13': 'TTOP12',
}
TOP_LEVEL_FINAL = {v: k2 for k2, v in [
    ('3',  'TTOP3'),  ('4',  'TTOP4'),  ('5',  'TTOP5'),  ('6',  'TTOP6'),
    ('7',  'TTOP7'),  ('8',  'TTOP8'),  ('9',  'TTOP9'),  ('10', 'TTOP10'),
    ('11', 'TTOP11'), ('12', 'TTOP12'),
]}

# Table label mapping: "Table Xz" / "table Xz"
TABLE_PAIRS_OLD = [
    ('Table 9e', 'TTBL3E'),('Table 9d', 'TTBL3D'),('Table 9c', 'TTBL3C'),
    ('Table 9b', 'TTBL3B'),('Table 9a', 'TTBL3A'),
    ('Table 8d', 'TTBL10D'),('Table 8c', 'TTBL10C'),
    ('Table 8b', 'TTBL10B'),('Table 8a', 'TTBL10A'),
    ('table 3',  'TTBL4LC'),  # lowercase
    ('Table 3',  'TTBL4'),
    ('Table 9',  'TTBL3'),    # bare Table 9 (summary table in §9 context)
    ('Table 8',  'TTBL10'),   # bare Table 8 (master summary in §12 context)
]
TABLE_PAIRS_NEW = {
    'TTBL3E': 'Table 3e', 'TTBL3D': 'Table 3d', 'TTBL3C': 'Table 3c',
    'TTBL3B': 'Table 3b', 'TTBL3A': 'Table 3a',
    'TTBL10D': 'Table 10d','TTBL10C': 'Table 10c',
    'TTBL10B': 'Table 10b','TTBL10A': 'Table 10a',
    'TTBL4LC': 'table 4',  'TTBL4':  'Table 4',
    'TTBL3':  'Table 3',   'TTBL10': 'Table 10',
}


def renumber_text(txt: str) -> str:
    """Apply all renumbering to a single text string."""
    if not txt:
        return txt
    s = txt

    # ── Pass A: subsection numbers (longest first)
    for old, temp in PAIRS_HEADING:
        s = s.replace(old, temp)

    # ── Pass B: top-level section numbers in section-reference contexts
    # Only replace when preceded by §, §\u202f, "Section ", "section " etc.
    # Use regex to be safe
    def replace_top(m):
        num = m.group('num')
        if num in TOP_LEVEL_MAP:
            return m.group(0).replace(num, TOP_LEVEL_MAP[num], 1)
        return m.group(0)

    # Match "§ N", "§N", "§\u202fN", "Section N", "section N" where N is a top-level number
    nums_sorted = sorted(TOP_LEVEL_MAP.keys(), key=lambda x: -len(x))  # longest first
    nums_pat = '|'.join(re.escape(n) for n in nums_sorted)
    # Only match at section-reference positions
    s = re.sub(
        r'(?:§[\u202f\xa0 ]?)(?P<num>' + nums_pat + r')(?!\d|\.\d)',
        replace_top, s
    )
    s = re.sub(
        r'(?:[Ss]ection[\u202f\xa0 ])(?P<num>' + nums_pat + r')(?!\d|\.\d)',
        replace_top, s
    )
    # Also handle heading text: "N. Title" at start of string
    s = re.sub(
        r'^(?P<num>' + nums_pat + r')(?=\. )',
        lambda m: TOP_LEVEL_MAP.get(m.group('num'), m.group('num')),
        s
    )
    # Handle "N.M" at start of string (heading like "9.1 ...")
    # already handled by subsection pass above

    # ── Pass C: table labels (longest first)
    for old, temp in TABLE_PAIRS_OLD:
        s = s.replace(old, temp)

    # ── Pass D: finalise temp tokens → new values
    for temp, new in FINAL_PAIRS:
        s = s.replace(temp, new)
    for temp, new in TOP_LEVEL_FINAL.items():
        s = s.replace(temp, new)
    for temp, new in TABLE_PAIRS_NEW.items():
        s = s.replace(temp, new)

    return s

# ─────────────────────────────────────────────────────────────────────────────
# Step 3: apply to every w:t node
# ─────────────────────────────────────────────────────────────────────────────
for t_el in all_t_nodes:
    if t_el.text:
        new_text = renumber_text(t_el.text)
        if new_text != t_el.text:
            t_el.text = new_text
            total_changes += 1
            if new_text and (new_text[0] == ' ' or new_text[-1] == ' '):
                t_el.set(f'{{{XMLSP}}}space', 'preserve')

print(f"Text nodes modified: {total_changes}")

# ─────────────────────────────────────────────────────────────────────────────
# Step 4: verify headings
# ─────────────────────────────────────────────────────────────────────────────
ns = {'w': NS}
paras = root.findall(f'.//{W("p")}')

def ptext(p):
    return ''.join(t.text or '' for t in p.findall(f'.//{W("t")}'))

def get_style(p):
    pPr = p.find(f'{W("pPr")}')
    if pPr is not None:
        pStyle = pPr.find(f'{W("pStyle")}')
        if pStyle is not None:
            return pStyle.get(f'{{{NS}}}val', '')
    return ''

print("\n=== Heading1 sections after renumbering ===")
for p in paras:
    if get_style(p) == 'Heading1':
        t = ptext(p)
        if not t.startswith('Abstract') and not t.startswith('References') and not t.startswith('Appendix'):
            print(f"  {t[:70]}")

# ─────────────────────────────────────────────────────────────────────────────
# Step 5: save
# ─────────────────────────────────────────────────────────────────────────────
tree.write(XML_PATH, xml_declaration=True, encoding='UTF-8', standalone=True)
print(f"\nSaved. Total changes: {total_changes}")
