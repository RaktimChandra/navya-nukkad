"""Build the vortexxx Round 2 deck on HPCL's official template.
Slide 1 = HPCL cover art + our title block; slides 2-3 = HPCL content master + our content."""
import qrcode, io, sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

PROTO_URL = sys.argv[1] if len(sys.argv) > 1 else "https://raktimchandra.github.io/navya-nukkad/"
OUT = sys.argv[2] if len(sys.argv) > 2 else "vortexxx_HP-NAVYA_Round2.pptx"
TWO = "--two" in sys.argv

INK = RGBColor(0x0E, 0x1B, 0x2C); INK2 = RGBColor(0x3C, 0x4A, 0x5C); INK3 = RGBColor(0x6B, 0x76, 0x84)
RED = RGBColor(0xC8, 0x1F, 0x26); BLUE = RGBColor(0x1F, 0x4F, 0xA8); GAS = RGBColor(0xE8, 0x96, 0x1E)
PANEL = RGBColor(0xF2, 0xF4, 0xF7); BLUEP = RGBColor(0xE6, 0xED, 0xF8); GASP = RGBColor(0xFD, 0xF1, 0xDD)
WHITE = RGBColor(0xFF, 0xFF, 0xFF); RULE = RGBColor(0xD5, 0xDA, 0xE1)
FONT = "Calibri"

prs = Presentation("base3.pptx")
S1, S2, S3 = prs.slides

def box(sl, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06, name=None):
    s = sl.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    if fill is None: s.fill.background()
    else:
        s.fill.solid(); s.fill.fore_color.rgb = fill
    if line is None: s.line.fill.background()
    else:
        s.line.color.rgb = line; s.line.width = Pt(0.75)
    s.shadow.inherit = False
    if name: s.name = name
    s.text_frame.text = ""
    return s

def set_alpha(shape, alpha_pct):
    """alpha_pct = opacity 0-100 on a solid fill"""
    srgb = shape.fill._xPr.find(qn("a:solidFill")).find(qn("a:srgbClr"))
    a = etree.SubElement(srgb, qn("a:alpha")); a.set("val", str(int(alpha_pct * 1000)))

def text(sl, x, y, w, h, paras, anchor="top", name=None, margin=0.0):
    """paras: list of paragraphs; each paragraph = list of runs (text, size, bold, color) or dict with 'runs' and 'align','space_after'"""
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name: tb.name = name
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin); tf.margin_top = tf.margin_bottom = Inches(0)
    tf.vertical_anchor = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE, "bottom": MSO_ANCHOR.BOTTOM}[anchor]
    bodyPr = tf._txBody.find(qn("a:bodyPr"))
    for c in list(bodyPr): bodyPr.remove(c)
    etree.SubElement(bodyPr, qn("a:noAutofit"))
    first = True
    for p in paras:
        if isinstance(p, dict): runs, align, sa, sb = p["runs"], p.get("align"), p.get("after", 0), p.get("before", 0)
        else: runs, align, sa, sb = p, None, 0, 0
        para = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
        if align == "center": para.alignment = PP_ALIGN.CENTER
        elif align == "right": para.alignment = PP_ALIGN.RIGHT
        para.space_after = Pt(sa); para.space_before = Pt(sb)
        para.line_spacing = 1.0
        for (t, size, bold, color) in runs:
            r = para.add_run(); r.text = t
            f = r.font; f.name = FONT; f.size = Pt(size); f.bold = bold; f.color.rgb = color
    return tb

def R(t, size=10, bold=False, color=INK): return (t, size, bold, color)

def bullet_paras(items, size=9.5, color=INK2, after=2.5):
    out = []
    for it in items:
        if isinstance(it, tuple):  # (bold lead, rest)
            out.append({"runs": [R("■  ", size - 3.5, False, GAS), R(it[0], size, True, INK), R(it[1], size, False, color)], "after": after})
        else:
            out.append({"runs": [R("■  ", size - 3.5, False, GAS), R(it, size, False, color)], "after": after})
    return out

def arrow(sl, x1, y1, x2, y2, color=INK3):
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = color; c.line.width = Pt(1.25)
    ln = c.line._get_or_add_ln(); te = etree.SubElement(ln, qn("a:tailEnd")); te.set("type", "triangle"); te.set("w", "med"); te.set("len", "med")
    return c

# ---------------------------------------------------------------- SLIDE 1 (cover)
pan = box(S1, 2.62, 3.62, 4.76, 1.62, fill=RGBColor(0x06, 0x12, 0x33), radius=0.08, name="Title panel")
set_alpha(pan, 72)
text(S1, 2.82, 3.72, 4.36, 1.44, [
    {"runs": [R("Track: HP NAVYA, The 100X Growth Challenge", 9.5, False, RGBColor(0xBF, 0xD3, 0xF2))], "align": "center", "after": 3},
    {"runs": [R("Navya Nukkad", 26, True, WHITE)], "align": "center", "after": 1},
    {"runs": [R("Khaali do, bhara lo. ", 11.5, True, RGBColor(0xFF, 0xC2, 0x6B)), R("A 2-minute swap at the corner, so the second refill is as easy as the first sale.", 11.5, False, WHITE)], "align": "center", "after": 5},
    {"runs": [R("Team vortexxx  ·  Raktim Chandra (lead), Nipun Dewangan, Pronov Mazumdar  ·  SRM Institute of Science and Technology", 8.5, False, RGBColor(0xBF, 0xD3, 0xF2))], "align": "center"},
], name="Cover title")

# ---------------------------------------------------------------- SLIDE 2 (problem)
L = 0.42; W = 9.16
text(S2, L, 0.80, W, 0.40, [[R("Navya's 100X breaks at the second refill, not the first sale", 21, True, INK)]], name="Title")
text(S2, L, 1.20, W, 0.36, [[R("Getting a cylinder into a kitchen is the first step. As a family's main cylinder, a 10 kg Navya needs 6.7 to 9.9 refills a year, and Navya refills today are delivery-led. Rivals are racing to own that refill habit.", 10.5, False, INK2)]], name="Subtitle")

cw = 2.96; gap = 0.14; cy = 1.64; ch = 2.26
cols = [
    dict(fill=BLUEP, head="1  The door is open", big="≈3.1 crore",
         cap="consumers lacked biometric Aadhaar authentication on 19 Sep 2026. Subsidised refills need it from 1 Oct; market-priced 5/10 kg cylinders stay open.",
         items=[("17.25 lakh ", "5 kg free-trade cylinders, ID only, sold by public-sector oil companies in 26 days (23 Mar to 18 Apr)."),
                ("New domestic connections were paused ", "in the crisis. Navya needs only an ID, no address proof.")]),
    dict(fill=PANEL, head="2  The cylinder is no longer the moat", big="₹2,700 + GST",
         cap="IOCL's XTRALITE NOW (25 Jul 2026): a comparable 10 kg composite at a comparable price (Navya: ₹3,186).",
         items=[("Refills at select IOCL outlets, kiranas and supermarkets; ", "4-hour delivery, WhatsApp booking."),
                ("42,000+ IOCL outlets ", "vs HPCL's 25,245. A race on outlet count favours IOCL.")]),
    dict(fill=GASP, head="3  Walk-in exists, yet stays small", big="≈52 lakh",
         cap="5 kg cylinders IOCL had sold by Dec 2020; 5 kg at petrol pumps is allowed since Nov 2013. Our hypotheses, to field-test:",
         items=[("Stock is invisible: ", "no way to see which outlet has a full one."),
                ("100 kg licence-free cap ", "per sales room (≈10 Navyas); no restock trigger."),
                ("Distributors earn on delivery, ", "so a walk-in swap may cost them income.")]),
]
for i, c in enumerate(cols):
    x = L + i * (cw + gap)
    box(S2, x, cy, cw, ch, fill=c["fill"], radius=0.05, name=f"Panel {i+1}")
    text(S2, x + 0.14, cy + 0.10, cw - 0.28, 0.22, [[R(c["head"], 10.5, True, INK)]])
    text(S2, x + 0.14, cy + 0.34, cw - 0.28, 0.40, [[R(c["big"], 22, True, RED if i != 1 else BLUE)]])
    text(S2, x + 0.14, cy + 0.74, cw - 0.28, 0.50, [[R(c["cap"], 9, False, INK2)]])
    text(S2, x + 0.14, cy + 1.25, cw - 0.28, ch - 1.30, bullet_paras(c["items"], 9, INK2, 2))

# bottom band: why it matters
by = 4.02; bh = 1.07
box(S2, L, by, W, bh, fill=INK, radius=0.05, name="Why it matters")
text(S2, L + 0.18, by + 0.10, 2.0, 0.24, [[R("Why it matters to HPCL now", 10.5, True, RGBColor(0xFF, 0xC2, 0x6B))]])
tiles = [
    ("1.8 to 2.7 lakh refills a day", "at 1 crore kitchens refilling 6.7 to 9.9 times a year: 16 to 24% of HPCL's domestic deliveries (≈11.4 lakh a day, May–Jun 2026), if all are home-delivered."),
    ("No under-recovery", "Navya is free-trade gas, sold at market price. Regulated domestic LPG carried an under-recovery of ₹510 a cylinder for HPCL in Q1 FY27; a Navya refill carries none."),
    ("Whoever owns the refill owns the kitchen", "Every refill is a fresh choice. HPCL already holds the pieces of an effortless loop: HP Pay, the Instamart tie-up and 6,394 distributors."),
]
tw = (W - 0.36 - 0.36) / 3
for i, (h1, b1) in enumerate(tiles):
    tx = L + 0.18 + i * (tw + 0.18)
    text(S2, tx, by + 0.34, tw, 0.70, [[R(h1, 11, True, WHITE)], {"runs": [R(b1, 8.8, False, RGBColor(0xC9, 0xD3, 0xDF))], "before": 2}])

text(S2, L, 5.13, W, 0.30, [[R("Sources: HPCL Navya page (updated 10 Sep 2026); PTI/ThePrint, 19 Sep 2026 (27.43 crore authenticated, 89.9%); Tribune/ANI, 18 Apr 2026; Business Today, 25 Sep 2026; IOCL XTRALITE NOW page and release, 25 Jul 2026; IndianOil AR 2025-26; HPCL Q2 FY27 release (25,245 outlets, 6,394 distributors); Business Standard/PTI, 4 Nov 2013; IOCL release, Dec 2020; Gas Cylinders Rules, 2016, r.44(c); PSU Watch, 8 Jun and 29 Jul 2026. Refills: Lok Sabha reply via ThePrint, 24 Jul 2026 (Ujjwala homes 4.71 × 14.2 kg a year) and Crisil via IANS, 26 Nov 2025 (others 6–7), in 10 kg terms.", 6.8, False, INK3)]], name="Sources")

# ---------------------------------------------------------------- SLIDE 3 (direction)
text(S3, L, 0.80, W, 0.40, [[R("Navya Nukkad: make every HP outlet a 2-minute swap, paid to the distributor", 20, True, INK)]], name="Title")
text(S3, L, 1.20, W, 0.36, [[R("Khaali do, bhara lo. ", 10.5, True, RED), R("Reserve in HP Pay or on Instamart, swap your empty for a sealed, plant-filled Navya at the nearest HP outlet, and the territory distributor earns on every swap, walk-in or delivered.", 10.5, False, INK2)]], name="Subtitle")

# flow
fy = 1.66; fh = 0.78; fw = 1.66; fg = 0.215
steps = [("Refill Radar", "predicts the empty day from HP Pay refill history and the see-through wall"),
         ("Reserve", "a full Navya at the nearest nukkad, with live stock per outlet"),
         ("Swap in ~2 min", "4 scans: pickup code, empty's QR + seal, tare weight, full out"),
         ("Distributor paid", "every swap in a territory is credited to its distributor of record"),
         ("Milk-run restock", "rack falls to 4 full, the distributor's van tops it up to 10")]
for i, (a, b) in enumerate(steps):
    x = L + i * (fw + fg)
    box(S3, x, fy, fw, fh, fill=WHITE, line=RULE, radius=0.12, name=f"Step {i+1}")
    text(S3, x + 0.10, fy + 0.07, fw - 0.2, 0.22, [[R(a, 10.5, True, BLUE if i != 2 else RED)]])
    text(S3, x + 0.10, fy + 0.30, fw - 0.2, 0.46, [[R(b, 8.6, False, INK2)]])
    if i < 4:
        arrow(S3, x + fw + 0.02, fy + fh / 2, x + fw + fg - 0.02, fy + fh / 2)

# building blocks 2x2 (left)
gy = 2.58; gw = 2.62; gh = 0.98; gg = 0.12
blocks = [
    ("Nukkad network", "HP fuel outlets and HP Gas showrooms first (31,639 points), ≈10 full Navyas each within the 100 kg sales-room limit. Then appointed kiranas, as with HP Appu."),
    ("Distributor of record", "The distributor keeps earning on every Navya kitchen in his territory, so walk-in swaps stop taking his delivery income. He becomes the restocker."),
    ("Order anywhere, collect at the corner", "HP Pay and Instamart become the front door; the nukkad is the 2-minute pickup. It scales the Pick & Go that HPCL's Navya page already lists, network-wide."),
    ("Loop control tower", "QR identity per cylinder, seal and tare checks at the counter, milk-run planner, and flags for tampering or diversion to commercial use."),
]
for i, (a, b) in enumerate(blocks):
    x = L + (i % 2) * (gw + gg); y = gy + (i // 2) * (gh + gg)
    box(S3, x, y, gw, gh, fill=PANEL, radius=0.06, name=f"Block {i+1}")
    text(S3, x + 0.13, y + 0.09, gw - 0.26, 0.22, [[R(a, 10.5, True, INK)]])
    text(S3, x + 0.13, y + 0.32, gw - 0.26, gh - 0.36, [[R(b, 8.7, False, INK2)]])

# right column: does it fit + QR
rx = L + 2 * gw + gg + 0.16; rw = L + W - rx; ry = gy; rh = 2 * gh + gg
box(S3, rx, ry, rw, rh, fill=INK, radius=0.05, name="Fit panel")
text(S3, rx + 0.16, ry + 0.10, rw - 0.32, 0.22, [[R("Does it fit? Yes, in today's network", 10.5, True, RGBColor(0xFF, 0xC2, 0x6B))]])
text(S3, rx + 0.16, ry + 0.34, rw - 0.32, 0.40, [[R("≈45% walk-in", 22, True, WHITE)]])
text(S3, rx + 0.16, ry + 0.76, 2.02, 1.20, [
    {"runs": [R("of refills could be counter swaps at 1 crore kitchens × 6.7 refills a year, if HPCL's 31,639 points each do 2.6 swaps a day: the pace distributorships ran in the April 2026 5 kg rush.", 8.4, False, RGBColor(0xC9, 0xD3, 0xDF))], "after": 4},
    {"runs": [R("₹51 a swap ", 9.5, True, WHITE), R("to the distributor: the regulated ₹73.08 per 14.2 kg, pro-rated to 10 kg.", 8.4, False, RGBColor(0xC9, 0xD3, 0xDF))]},
])
# QR
qr = qrcode.QRCode(border=1, box_size=10, error_correction=qrcode.constants.ERROR_CORRECT_M)
qr.add_data(PROTO_URL); qr.make(fit=True)
img = qr.make_image(fill_color="#0E1B2C", back_color="white"); buf = io.BytesIO(); img.save(buf, format="PNG"); buf.seek(0)
qs = 0.92
pic = S3.shapes.add_picture(buf, Inches(rx + rw - qs - 0.14), Inches(ry + 0.80), Inches(qs), Inches(qs)); pic.name = "Prototype QR"
text(S3, rx + rw - 1.32, ry + 1.75, 1.20, 0.30, [{"runs": [R("Try the working prototype", 7.8, True, WHITE)], "align": "center"}])

# pilot band
py = 4.80; ph = 0.38
box(S3, L, py, W, ph, fill=BLUEP, radius=0.12, name="Pilot band")
text(S3, L + 0.15, py + 0.03, W - 0.3, ph - 0.06, [[
    R("90-day pilot, Chennai OMR–GST corridor ", 9.2, True, BLUE),
    R("(IT parks, colleges, migrant workers): 50 HP outlets, 10 distributors, 20 appointed kiranas.  ", 8.6, False, INK2),
    R("KPIs: ", 9.0, True, INK), R("refills per Navya per quarter, walk-in share, median swap time, stock-out minutes, distributor income per kitchen.", 8.6, False, INK2)]],
    anchor="middle", name="Pilot")
text(S3, L, 5.22, W, 0.22, [[R("Guardrails: PESO clearance per outlet; kiranas only as HPCL-appointed points; the counter only exchanges sealed cylinders. Walk-in demand is not yet measured; the pilot tracks it. Sources: HPCL Navya page; HPCL Q2 FY27 release; ThePrint, 24 Jul 2026; MoPNG via ANI, 18 Apr 2026 (17.25 lakh in 26 days) ÷ 25,605 distributorships (IANS, 16 Mar 2026); PPAC (₹73.08 since 4 Oct 2023).", 6.8, False, INK3)]], name="Footnote")

if TWO:
    # strict reading of "two-slide": drop the cover, carry team + track in each slide's header
    for sl in (S2, S3):
        text(sl, 1.35, 0.30, 7.3, 0.22, [{"runs": [R("Team vortexxx  ·  Raktim Chandra (lead), Nipun Dewangan, Pronov Mazumdar  ·  SRMIST    |    Track: HP NAVYA, The 100X Growth Challenge", 8, False, INK3)], "align": "center"}], name="Team line")
    sldIdLst = prs.slides._sldIdLst; first = sldIdLst[0]
    prs.part.drop_rel(first.get(qn("r:id"))); sldIdLst.remove(first)
prs.save(OUT)
print("saved", OUT)
