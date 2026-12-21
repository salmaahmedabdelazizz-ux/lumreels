"""LAMMA carousel «حسبة العزومة» — generates 7 HTML slides (1080x1350).
Rendered to PNG by render.js (Chromium, proper Arabic shaping)."""
import math, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "html")
os.makedirs(OUT, exist_ok=True)

NAVY = "#21385C"; NAVY_D = "#182A46"; GOLD = "#BC9234"; CREAM = "#F6F0E4"
PAPER = "#FBF7EE"; INK = "#1E2A3A"; TERRA = "#B5573A"; OLIVE = "#6E7B3B"; MUTED = "#7C7466"
FOOD = {"protein": "#B5573A", "starch": "#E2C36B", "veg": "#7E8C45"}

TOTAL = 7

# ---------------------------------------------------------------- SVG helpers
def star8(cx, cy, r, fill, rot=0):
    pts = []
    for i in range(16):
        a = math.radians(rot + i * 22.5 - 90)
        rr = r if i % 2 == 0 else r * 0.62
        pts.append(f"{cx + rr*math.cos(a):.2f},{cy + rr*math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'

def wedge(cx, cy, r, a0, a1, fill, extra=""):
    a0r, a1r = math.radians(a0 - 90), math.radians(a1 - 90)
    x0, y0 = cx + r*math.cos(a0r), cy + r*math.sin(a0r)
    x1, y1 = cx + r*math.cos(a1r), cy + r*math.sin(a1r)
    large = 1 if a1 - a0 > 180 else 0
    return (f'<path d="M{cx},{cy} L{x0:.2f},{y0:.2f} A{r},{r} 0 {large} 1 {x1:.2f},{y1:.2f} Z" '
            f'fill="{fill}" {extra}/>')

def food_texture(pid, color, kind):
    """Pattern fills so portions read as food, not flat pie charts."""
    if kind == "starch":   # grains of rice
        return (f'<pattern id="{pid}" width="22" height="18" patternUnits="userSpaceOnUse">'
                f'<rect width="22" height="18" fill="{color}"/>'
                f'<ellipse cx="6" cy="5" rx="4" ry="1.6" fill="#F7E9BE" transform="rotate(25 6 5)"/>'
                f'<ellipse cx="16" cy="12" rx="4" ry="1.6" fill="#F7E9BE" transform="rotate(-30 16 12)"/>'
                f'<ellipse cx="4" cy="14" rx="3" ry="1.3" fill="#CFAE55" transform="rotate(60 4 14)"/></pattern>')
    if kind == "veg":      # leaves
        return (f'<pattern id="{pid}" width="30" height="30" patternUnits="userSpaceOnUse">'
                f'<rect width="30" height="30" fill="{color}"/>'
                f'<path d="M4 20 q8 -14 20 -10 q-6 12 -20 10z" fill="#98A75A"/>'
                f'<circle cx="22" cy="24" r="3" fill="#C7533B"/>'
                f'<path d="M2 6 q6 -4 10 2" stroke="#5E6B30" stroke-width="2" fill="none"/></pattern>')
    # protein: grill marks
    return (f'<pattern id="{pid}" width="26" height="26" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">'
            f'<rect width="26" height="26" fill="{color}"/>'
            f'<rect y="0" width="26" height="5" fill="#8E3F27"/>'
            f'<circle cx="8" cy="16" r="2" fill="#C9724F"/></pattern>')

def plate(cx, cy, r, sectors=None, uid="p", stars=16, medallion=True, shadow=True, center_fill=None):
    """A LAMMA star-border plate seen from above.
    sectors: list of (fraction, kind) drawn inside the well."""
    g = []
    defs = []
    if shadow:
        g.append(f'<ellipse cx="{cx+r*0.05}" cy="{cy+r*0.07}" rx="{r*1.0}" ry="{r*1.0}" fill="#000" opacity="0.10" filter="url(#blur)"/>')
    defs.append(f'<radialGradient id="{uid}g" cx="42%" cy="38%" r="70%"><stop offset="0" stop-color="#FFFDF8"/>'
                f'<stop offset="0.7" stop-color="{PAPER}"/><stop offset="1" stop-color="#E9DFCB"/></radialGradient>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{uid}g)" stroke="#D8CCB3" stroke-width="{max(1.5, r*0.006)}"/>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.965}" fill="none" stroke="{NAVY}" stroke-width="{r*0.022}"/>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.79}" fill="none" stroke="{NAVY}" stroke-width="{r*0.008}"/>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.755}" fill="none" stroke="{GOLD}" stroke-width="{r*0.006}"/>')
    for i in range(stars):
        a = math.radians(i * 360 / stars - 90)
        x, y = cx + r*0.877*math.cos(a), cy + r*0.877*math.sin(a)
        g.append(star8(x, y, r*0.052, NAVY, rot=i*360/stars))
        a2 = math.radians((i + 0.5) * 360 / stars - 90)
        g.append(f'<circle cx="{cx + r*0.877*math.cos(a2):.2f}" cy="{cy + r*0.877*math.sin(a2):.2f}" r="{r*0.011}" fill="{GOLD}"/>')
    # inner glaze highlight
    g.append(f'<ellipse cx="{cx-r*0.28}" cy="{cy-r*0.32}" rx="{r*0.32}" ry="{r*0.12}" fill="#fff" opacity="0.28" transform="rotate(-35 {cx-r*0.28} {cy-r*0.32})"/>')
    if sectors:
        a = 0
        rr = r * 0.66
        for k, (frac, kind) in enumerate(sectors):
            pid = f"{uid}f{k}"
            defs.append(food_texture(pid, FOOD[kind], kind))
            if frac >= 0.999:
                g.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="url(#{pid})"/>'); continue
            a1 = a + frac * 360
            g.append(wedge(cx, cy, rr, a + 1.2, a1 - 1.2, f"url(#{pid})", 'stroke="#FBF7EE" stroke-width="3"'))
            a = a1
    elif center_fill:
        g.append(center_fill)
    elif medallion:
        g.append(star8(cx, cy, r*0.12, GOLD))
        g.append(star8(cx, cy, r*0.06, PAPER, rot=22.5))
    return "".join(defs), "".join(g)

def svg(w, h, defs, body, cls="", style=""):
    return (f'<svg class="{cls}" style="{style}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><filter id="blur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14"/></filter>{defs}</defs>'
            f'{body}</svg>')

def border_band(w, n=9, color=NAVY, y=0, h=34, bg=None):
    """Thin LAMMA star frieze used as a structural rule."""
    parts = []
    if bg: parts.append(f'<rect x="0" y="{y}" width="{w}" height="{h}" fill="{bg}"/>')
    step = w / n
    for i in range(n):
        x = step * (i + 0.5)
        parts.append(star8(x, y + h/2, h*0.32, color, rot=0))
        parts.append(f'<circle cx="{x+step/2:.1f}" cy="{y+h/2}" r="2.6" fill="{GOLD}"/>')
    return "".join(parts)

# ---------------------------------------------------------------- page shell
CSS = f"""
@import url('../../fonts/fonts.local.css');
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ width:1080px; height:1350px; overflow:hidden; }}
body {{ background:{CREAM}; color:{INK}; font-family:'Noto Naskh Arabic', serif; direction:rtl; position:relative;
  -webkit-font-smoothing:antialiased; }}
.paper {{ position:absolute; inset:0; background:
  radial-gradient(1200px 900px at 80% 0%, rgba(255,255,255,.55), transparent 60%),
  radial-gradient(900px 700px at 0% 100%, rgba(188,146,52,.07), transparent 60%); }}
.grain {{ position:absolute; inset:0; opacity:.22; mix-blend-mode:multiply; pointer-events:none;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .45 0 0 0 0 .4 0 0 0 0 .3 0 0 0 .35 0'/></filter><rect width='160' height='160' filter='url(%23n)'/></svg>"); }}
.top {{ position:absolute; top:58px; right:72px; left:72px; display:flex; justify-content:space-between; align-items:center; }}
.kicker {{ font-family:'Reem Kufi'; font-weight:600; font-size:26px; color:{GOLD}; letter-spacing:0; display:flex; gap:14px; align-items:center; }}
.kicker .en {{ font-family:'Cinzel'; font-size:18px; letter-spacing:.32em; color:{GOLD}; direction:ltr; }}
.kicker .dot {{ width:7px; height:7px; background:{GOLD}; transform:rotate(45deg); }}
.pg {{ font-family:'Cormorant Garamond'; font-size:26px; color:{MUTED}; direction:ltr; letter-spacing:.08em; }}
.pg b {{ color:{NAVY}; font-weight:600; }}
h1 {{ font-family:'Reem Kufi'; font-weight:600; color:{NAVY}; line-height:1.28; letter-spacing:0; }}
.lead {{ font-size:34px; line-height:1.6; color:{INK}; }}
.foot {{ position:absolute; bottom:52px; right:72px; left:72px; display:flex; justify-content:space-between; align-items:center; }}
.foot .wm {{ height:24px; }}
.foot .note {{ font-size:20px; color:{MUTED}; }}
.num {{ font-family:'Reem Kufi'; font-weight:600; }}
.tag {{ display:inline-block; font-family:'Reem Kufi'; font-weight:600; font-size:24px; padding:6px 18px 8px; border-radius:40px; }}
"""

def page(n, body, kicker_ar, kicker_en="", dark=False, foot_note="", extra_css=""):
    bg_override = f".paper{{background:radial-gradient(900px 700px at 100% 0%, rgba(188,146,52,.16), transparent 60%),radial-gradient(900px 900px at 0% 100%, rgba(10,20,40,.45), transparent 60%) !important;}} body{{background:{NAVY};color:{CREAM};}} h1{{color:{CREAM};}} .pg{{color:#9FB0C8}} .pg b{{color:{CREAM}}} .foot .note{{color:#B9C3D2}}" if dark else ""
    wm = "lamma-wordmark-cream.png" if dark else "lamma-wordmark-navy.png"
    en = f'<span class="en">{kicker_en}</span><span class="dot"></span>' if kicker_en else ""
    return f"""<!doctype html><html lang="ar"><head><meta charset="utf-8"><style>{CSS}{bg_override}{extra_css}</style></head>
<body><div class="paper"></div>
<div class="top"><div class="kicker">{en}<span>{kicker_ar}</span></div><div class="pg"><b>{n:02d}</b> / {TOTAL:02d}</div></div>
{body}
<div class="foot"><div class="note">{foot_note}</div><img class="wm" src="../../../00_brand/{wm}"></div>
<div class="grain"></div></body></html>"""

def write(n, html):
    with open(os.path.join(OUT, f"slide-{n:02d}.html"), "w", encoding="utf-8") as f:
        f.write(html)

# ================================================================ SLIDE 01 — HOOK
d, p = plate(540, 1270, 540, uid="s1", stars=24, medallion=False,
             center_fill="")
# one modest portion on the huge plate: protein slices + note
portion_defs = food_texture("s1pr", FOOD["protein"], "protein")
portion = (f'<g transform="translate(540 1080)">'
           f'<ellipse cx="6" cy="14" rx="118" ry="70" fill="#000" opacity=".10" filter="url(#blur)"/>'
           f'<path d="M-110 10 C-100 -55 20 -70 105 -30 C130 -10 120 40 70 55 C0 80 -95 65 -110 10Z" fill="url(#s1pr)"/>'
           f'<path d="M-70 -20 C-20 -45 40 -45 80 -20" stroke="#E7A07C" stroke-width="5" fill="none" opacity=".6"/>'
           f'</g>')
annot = (f'<g font-family="Reem Kufi" text-anchor="middle">'
         f'<path d="M455 1040 C400 960 330 860 300 790" stroke="{NAVY}" stroke-width="2.5" fill="none" stroke-dasharray="7 7"/>'
         f'<circle cx="455" cy="1040" r="8" fill="{NAVY}"/></g>')
s1 = page(1, f"""
<div style="position:absolute;top:170px;right:72px;left:72px;">
  <h1 style="font-size:96px;">ليه أكل العزومة<br>دايمًا بيفضل <span style="color:{TERRA}">نصّه؟</span></h1>
  <p class="lead" style="margin-top:34px;max-width:860px;">مش عشان إحنا كرما زيادة…<br>عشان <b style="color:{NAVY}">بنحسب غلط.</b> تعالوا نحسبها بالجرام.</p>
</div>
{svg(1080, 1350, d + portion_defs, p + portion + annot, style="position:absolute;left:0;top:0;")}
<div style="position:absolute;top:600px;left:80px;width:420px;text-align:left;">
  <div class="num" style="font-size:88px;color:{NAVY};line-height:1;">٢٠٠ <span style="font-size:44px">جم</span></div>
  <div style="font-size:27px;line-height:1.5;margin-top:10px;color:{INK};text-align:left;">ده نصيب الضيف من البروتين.<br><b style="color:{TERRA}">كله.</b> مش من كل صنف.</div>
</div>
<div style="position:absolute;bottom:56px;right:72px;z-index:4;" class="tag" >
  <span style="background:{NAVY};color:{CREAM};padding:12px 26px 14px;border-radius:40px;font-family:'Reem Kufi';font-size:26px;">اسحبوا عشان الحسبة كاملة ←</span></div>
""", "حسبة العزومة", "HOSTING MATH", extra_css=".foot{z-index:3} .foot .wm{background:#F6F0E4;padding:12px 20px;box-sizing:content-box;border-radius:30px;box-shadow:0 6px 18px -8px rgba(0,0,0,.25)}")
write(1, s1)

# ================================================================ SLIDE 02 — THE MISTAKE
def small_plate(cx, cy, r, uid, kind, label):
    d, g = plate(cx, cy, r, sectors=[(1.0, kind)], uid=uid, stars=12)
    t = f'<text x="{cx}" y="{cy + r + 46}" text-anchor="middle" font-family="Reem Kufi" font-weight="600" font-size="28" fill="{INK}">{label}</text>'
    return d, g + t

defs2, body2 = "", ""
for i, (lab, uid) in enumerate([("فراخ ٢٠٠", "a"), ("كفتة ٢٠٠", "b"), ("لحمة ٢٠٠", "c")]):
    dd, gg = small_plate(830, 545 + i * 165, 66, "s2" + uid, "protein", "")
    defs2 += dd; body2 += gg
dd, gg = plate(270, 735, 205, sectors=[(1/3, "protein"), (1/3, "protein"), (1/3, "protein")], uid="s2d", stars=18)
defs2 += dd; body2 += gg
# labels inside split plate
for k, lab in enumerate(["فراخ", "كفتة", "لحمة"]):
    a = math.radians(k * 120 + 60 - 90)
    x, y = 270 + 88*math.cos(a), 735 + 88*math.sin(a)
    body2 += (f'<text x="{x:.0f}" y="{y+10:.0f}" text-anchor="middle" font-family="Reem Kufi" font-weight="600" font-size="30" '
              f'fill="#FFF8EC" style="paint-order:stroke" stroke="#8E3F27" stroke-width="5">{lab}</text>')
s2 = page(2, f"""
<div style="position:absolute;top:150px;right:72px;left:72px;">
  <h1 style="font-size:66px;">الغلطة: بنحسب كل صنف<br>كأنه لوحده على السفرة</h1>
</div>
<div style="position:absolute;top:385px;right:60px;width:470px;height:690px;border-radius:28px;background:rgba(181,87,58,.07);border:2px solid rgba(181,87,58,.35);"></div>
<div style="position:absolute;top:385px;left:60px;width:470px;height:690px;border-radius:28px;background:rgba(110,123,59,.08);border:2px solid rgba(110,123,59,.4);"></div>
{svg(1080, 1350, defs2, body2, style="position:absolute;left:0;top:0;")}
<div style="position:absolute;top:410px;right:90px;" class="tag"><span style="color:{TERRA};font-size:30px;">✕ اللي بنعمله</span></div>
<div style="position:absolute;top:410px;left:90px;width:410px;text-align:right;" class="tag"><span style="color:{OLIVE};font-size:30px;">✓ الحسبة الصح</span></div>
<div style="position:absolute;top:505px;right:290px;width:200px;text-align:center;font-size:24px;line-height:1.3;color:{INK};">
  <div style="height:165px;"><b class="num" style="font-size:34px">فراخ</b><br>٢٠٠ جم</div>
  <div style="height:165px;"><b class="num" style="font-size:34px">كفتة</b><br>٢٠٠ جم</div>
  <div><b class="num" style="font-size:34px">لحمة</b><br>٢٠٠ جم</div>
</div>
<div style="position:absolute;top:603px;right:120px;font-family:'Reem Kufi';font-weight:600;font-size:40px;color:{TERRA};">+</div>
<div style="position:absolute;top:768px;right:120px;font-family:'Reem Kufi';font-weight:600;font-size:40px;color:{TERRA};">+</div>
<div style="position:absolute;top:975px;right:90px;width:410px;text-align:center;">
  <div class="num" style="font-size:52px;color:{TERRA};">= ٦٠٠ جم للضيف</div>
</div>
<div style="position:absolute;top:975px;left:90px;width:410px;text-align:center;">
  <div class="num" style="font-size:52px;color:{OLIVE};">= ٢٠٠ جم للضيف</div>
</div>
<p class="lead" style="position:absolute;top:1105px;right:72px;left:72px;font-size:31px;">
  الضيف معدته واحدة مهما كان عدد الأصناف.<br>عندكم ٣ بروتينات؟ الـ٢٠٠ جم <b style="color:{NAVY}">بتتقسم عليهم… مش بتتضرب في ٣.</b></p>
""", "الغلطة الأولى", "MISTAKE", foot_note="")
write(2, s2)

# ================================================================ SLIDE 03 — THE METHOD (PLATE DIAGRAM)
dd, gg = plate(540, 770, 330, sectors=[(0.40, "protein"), (0.30, "starch"), (0.30, "veg")], uid="s3", stars=20)
# leader lines (angles: protein 0-144 centre 72; starch 144-252 centre 198; veg 252-360 centre 306)
def leader(angle, r0, x1, y1, x2):
    a = math.radians(angle - 90)
    sx, sy = 540 + r0*math.cos(a), 770 + r0*math.sin(a)
    return (f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="8" fill="{NAVY}" stroke="#fff" stroke-width="3"/>'
            f'<polyline points="{sx:.0f},{sy:.0f} {x1},{y1} {x2},{y1}" fill="none" stroke="{NAVY}" stroke-width="2.5"/>')
lines = leader(60, 150, 760, 585, 1040) + leader(205, 150, 340, 1068, 40) + leader(305, 150, 320, 585, 40)
s3 = page(3, f"""
<div style="position:absolute;top:150px;right:72px;left:72px;">
  <h1 style="font-size:68px;">نصيب الضيف الواحد<br><span style="color:{GOLD};font-size:46px;">طبق واحد… فيه الحسبة كلها</span></h1>
</div>
{svg(1080, 1350, dd, gg + lines, style="position:absolute;left:0;top:0;")}
<div style="position:absolute;top:350px;right:40px;width:300px;text-align:right;">
  <div class="tag" style="background:{FOOD['protein']};color:#fff;">بروتين</div>
  <div class="num" style="font-size:50px;color:{NAVY};margin-top:6px;">١٥٠–٢٠٠ جم</div>
  <div style="font-size:23px;line-height:1.45;color:{MUTED};">مطبوخ ومن غير عضم<br>إجمالي كل الأصناف</div>
</div>
<div style="position:absolute;top:350px;left:40px;width:300px;text-align:left;direction:rtl;">
  <div style="text-align:left"><span class="tag" style="background:{FOOD['veg']};color:#fff;">خضار وسلطات</span></div>
  <div class="num" style="font-size:50px;color:{NAVY};margin-top:6px;text-align:left;">١٠٠–١٥٠ جم</div>
  <div style="font-size:23px;line-height:1.45;color:{MUTED};text-align:left;">سلطة، خضار سوتيه،<br>أو طاجن خضار</div>
</div>
<div style="position:absolute;top:1080px;left:40px;width:340px;text-align:left;">
  <div style="text-align:left"><span class="tag" style="background:{FOOD['starch']};color:{INK};">نشويات</span></div>
  <div class="num" style="font-size:50px;color:{NAVY};margin-top:6px;text-align:left;">⅓ كوباية رز ني</div>
  <div style="font-size:23px;line-height:1.45;color:{MUTED};text-align:left;">حوالي ٦٠–٧٠ جم للفرد</div>
</div>
<div style="position:absolute;top:1095px;right:72px;width:500px;font-size:25px;line-height:1.55;color:{INK};
     border-right:4px solid {GOLD};padding-right:20px;">
  عندكم محشي أو مكرونة بشاميل؟<br>دول <b style="color:{NAVY}">نشويات برضه</b> — قللوا الرز على قدهم.</div>
""", "الطريقة", "THE METHOD",
foot_note="للأكلة الرئيسية لشخص بالغ · نقطة بداية من أدلة التموين، مش قانون")
write(3, s3)

# ================================================================ SLIDE 04 — RAW vs COOKED
def bar(y, label_r, w_full, w_part, col_full, col_part, txt_full, txt_part, note):
    return f"""
<div style="position:absolute;top:{y}px;right:72px;left:72px;">
  <div style="font-family:'Reem Kufi';font-weight:600;font-size:34px;color:{NAVY};margin-bottom:22px;">{label_r}</div>
  <div style="position:relative;height:96px;width:{w_full}px;border-radius:14px;background:{col_full};overflow:hidden;margin-right:0;">
    <div style="position:absolute;right:0;top:0;bottom:0;width:{w_part}px;background:{col_part};"></div>
    <div style="position:absolute;right:24px;top:22px;color:#fff;font-family:'Reem Kufi';font-weight:600;font-size:36px;">{txt_part}</div>
    <div style="position:absolute;left:24px;top:22px;color:#fff;font-family:'Reem Kufi';font-weight:600;font-size:30px;opacity:.95">{txt_full}</div>
  </div>
  <div style="font-size:27px;line-height:1.55;margin-top:18px;color:{INK};max-width:900px;">{note}</div>
</div>"""
hatch = "repeating-linear-gradient(135deg,#C9BBA0 0 14px,#D9CDB6 14px 28px)"
s4 = page(4, f"""
<div style="position:absolute;top:150px;right:72px;left:72px;">
  <h1 style="font-size:70px;">اللي بتشتروه ني<br><span style="color:{TERRA}">غير</span> اللي بيوصل الطبق</h1>
</div>
{bar(450, "١ · اللحمة بتخس وهي بتتطبخ", 936, 702, hatch, FOOD['protein'], "مية ودهون", "٢٠٠ جم مطبوخ",
     "علشان ٢٠٠ جم مطبوخ، اشتروا حوالي <b class='num' style='color:"+NAVY+"'>٢٧٠ جم ني</b> من غير عضم.<br>اللحمة بتفقد في المتوسط حوالي <b>ربع</b> وزنها — وأكتر في الشوي.")}
{bar(800, "٢ · وكمان العضم ليه وزن", 936, 468, "repeating-linear-gradient(135deg,#E9E0CF 0 14px,#F4EEE2 14px 28px)", FOOD['protein'], "<span style='color:"+MUTED+"'>عضم</span>", "لحم بيتاكل",
     "في الفراخ والقطعيات بالعضم، العضم ممكن ياخد <b>لحد نص الوزن</b>.<br>يعني بالعضم محتاجين تقريبًا <b class='num' style='color:"+NAVY+"'>الضعف</b> — حوالي ٤٥٠–٥٠٠ جم للضيف.")}
<div style="position:absolute;top:1145px;right:72px;left:72px;font-size:24px;color:{MUTED};line-height:1.5;">
  الأرقام تقريبية وبتختلف حسب القطعية وطريقة الطبخ — بس كفاية إنها تنقذكم من «هات ٣ كيلو وخلاص».</div>
""", "سر الميزان", "RAW VS COOKED")
write(4, s4)

# ================================================================ SLIDE 05 — WORKED EXAMPLE
step = lambda n, t, s: f"""
<div style="display:flex;gap:22px;align-items:flex-start;margin-bottom:30px;">
  <div style="flex:0 0 58px;height:58px;border-radius:50%;background:{GOLD};color:#fff;font-family:'Reem Kufi';font-weight:600;font-size:30px;display:flex;align-items:center;justify-content:center;">{n}</div>
  <div><div style="font-family:'Reem Kufi';font-weight:600;font-size:33px;color:{NAVY};line-height:1.3">{t}</div>
  <div style="font-size:25px;color:{INK};line-height:1.5;margin-top:4px;">{s}</div></div></div>"""
row = lambda a, b: f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:15px 0;border-bottom:1.5px dashed #CDBF9F;"><span>{a}</span><span class="num" style="color:{NAVY};direction:rtl;">{b}</span></div>'
s5 = page(5, f"""
<div style="position:absolute;top:150px;right:72px;left:72px;">
  <h1 style="font-size:64px;">مثال: عزومة ٨ أشخاص<br><span style="color:{GOLD};font-size:44px;">فراخ · كفتة · لحمة</span></h1>
</div>
<div style="position:absolute;top:410px;right:72px;width:520px;">
  {step("١", "٨ × ٢٠٠ جم = ١,٦ كجم", "بروتين مطبوخ — للتلات أصناف مع بعض")}
  {step("٢", "+١٠٪ أمان ← ١,٧٥ كجم", "زيادة صغيرة للي هياخد تاني… مش الضعف")}
  {step("٣", "قسّموها على الأصناف", "فراخ ٦٠٠ · كفتة ٦٠٠ · لحمة ٥٥٠ جم مطبوخ")}
  {step("٤", "رز: ٨ × ⅓ كوباية", "حوالي ٣ كوبايات رز ني (٦٠٠ جم تقريبًا)")}
</div>
<div style="position:absolute;top:400px;left:60px;width:400px;background:{PAPER};border-radius:6px;padding:40px 36px 30px;
     box-shadow:0 30px 60px -25px rgba(33,56,92,.35), 0 0 0 1px #E4D8C0;transform:rotate(-2.2deg);">
  <div style="position:absolute;top:-16px;left:50%;margin-left:-60px;width:120px;height:32px;background:rgba(188,146,52,.45);transform:rotate(2deg);"></div>
  <div style="font-family:'Reem Kufi';font-weight:600;font-size:34px;color:{TERRA};text-align:center;">ورقة الطلبات</div>
  <div style="text-align:center;font-family:'Cormorant Garamond';font-style:italic;font-size:22px;color:{MUTED};margin-bottom:10px;direction:ltr">shopping list · 8 guests</div>
  <div style="font-size:24px;color:{INK};">
    {row("فرخة كبيرة بالعضم", "١,٦ كجم")}
    {row("لحمة مفرومة للكفتة", "٨٠٠ جم")}
    {row("لحمة من غير عضم", "٧٥٠ جم")}
    {row("رز", "٦٠٠ جم")}
    {row("خضار السلطة", "١ كجم")}
  </div>
  <div style="font-size:20px;color:{MUTED};margin-top:14px;line-height:1.45;">الأوزان ني · محسوبة من الشريحة اللي فاتت</div>
</div>
<div style="position:absolute;top:1120px;right:72px;left:72px;background:{NAVY};color:{CREAM};border-radius:22px;padding:26px 36px;font-size:29px;line-height:1.5;">
  قارنوا الورقة دي باللي بيتشترى عادة لعزومة ٨…<br><b style="color:#E2C36B;font-family:'Reem Kufi'">الفرق ده هو اللي كان بيترمي.</b></div>
""", "مثال عملي", "WORKED EXAMPLE")
write(5, s5)

# ================================================================ SLIDE 06 — LEFTOVERS SAFETY
clock = []
cx, cy, R = 300, 0, 0
s6_svg_defs = ""
# timeline bar svg
tl = []
x0, x1 = 90, 990; y = 650
seg = (x1 - x0) / 4  # 0..4 hours
tl.append(f'<rect x="{x0}" y="{y-16}" width="{seg*2+16}" height="32" rx="16" fill="{TERRA}"/>')
tl.append(f'<rect x="{x1-seg*2}" y="{y-16}" width="{seg*2}" height="32" rx="16" fill="{OLIVE}"/>')
tl.append(f'<rect x="{x1-seg*1-6}" y="{y-16}" width="12" height="32" fill="#E2C36B"/>')
for i in range(5):
    xx = x1 - seg * i
    tl.append(f'<line x1="{xx}" y1="{y+24}" x2="{xx}" y2="{y+40}" stroke="{NAVY}" stroke-width="3"/>')
    lab = ["٠", "ساعة", "ساعتين", "٣ ساعات", "طول الليل"][i]
    tl.append(f'<text x="{xx}" y="{y+80}" text-anchor="middle" font-family="Reem Kufi" font-weight="600" font-size="27" fill="{NAVY}">{lab}</text>')
# markers (RTL reading: we place timeline left->right in time; arrow labels handle)
tl.append(f'<path d="M{x1-seg*2} {y-40} l0 -60" stroke="{TERRA}" stroke-width="3" stroke-dasharray="6 6"/>')
tl.append(f'<path d="M{x1-seg*1} {y-40} l0 -60" stroke="#C9A33E" stroke-width="3" stroke-dasharray="6 6"/>')
s6 = page(6, f"""
<div style="position:absolute;top:150px;right:72px;left:72px;">
  <h1 style="font-size:70px;">الحلّة اللي بتبات<br>على البوتاجاز؟ <span style="color:{TERRA}">لأ.</span></h1>
</div>
<div style="position:absolute;top:410px;right:72px;left:72px;font-size:29px;line-height:1.5;">
  الأكل المطبوخ ليه <b style="color:{NAVY}">ساعتين بس</b> بره التلاجة بعد السفرة.</div>
<div style="position:absolute;top:500px;left:765px;font-size:22px;color:#9C7B26;font-family:'Reem Kufi';font-weight:600;text-align:center;width:280px;margin-left:-140px;">لو الجو فوق ٣٢° ← ساعة واحدة</div>
<div style="position:absolute;top:500px;right:528px;text-align:right;font-size:22px;color:{TERRA};font-family:'Reem Kufi';font-weight:600;">بعد الساعتين: مكانه مش على السفرة ←</div>
{svg(1080, 1350, "", "".join(tl), style="position:absolute;left:0;top:0;direction:ltr;")}
<div style="position:absolute;top:800px;right:72px;left:72px;background:{PAPER};border:2px solid {NAVY};border-radius:26px;padding:34px 40px 30px;">
  <div style="display:flex;justify-content:space-between;align-items:center;">
    <div style="font-family:'Reem Kufi';font-weight:600;font-size:38px;color:{NAVY};">الرز ليه حكاية لوحده</div>
    <div style="font-family:'Cormorant Garamond';font-style:italic;font-size:24px;color:{MUTED};direction:ltr;">Bacillus cereus</div>
  </div>
  <div style="font-size:25px;line-height:1.55;margin-top:10px;color:{INK};">
    فيه بكتيريا جراثيمها بتستحمل الطبخ. لو الرز قعد في حرارة الأوضة بتعمل سموم —<br>و<b>التسخين مش بيشيلها.</b></div>
  <div style="display:flex;gap:18px;margin-top:22px;">
    <div style="flex:1;background:{NAVY};color:{CREAM};border-radius:16px;padding:16px 14px;text-align:center;font-size:23px;line-height:1.35;"><b class="num" style="font-size:34px;color:#E2C36B">ساعة</b><br>يبرد ويدخل التلاجة</div>
    <div style="flex:1;background:{NAVY};color:{CREAM};border-radius:16px;padding:16px 14px;text-align:center;font-size:23px;line-height:1.35;"><b class="num" style="font-size:34px;color:#E2C36B">٢٤ ساعة</b><br>يتاكل خلالهم</div>
    <div style="flex:1;background:{NAVY};color:{CREAM};border-radius:16px;padding:16px 14px;text-align:center;font-size:23px;line-height:1.35;"><b class="num" style="font-size:34px;color:#E2C36B">مرة واحدة</b><br>يتسخن وبس</div>
  </div>
</div>
""", "بعد العزومة", "LEFTOVERS",
foot_note="المصادر: وزارة الزراعة الأمريكية (USDA) · هيئة الصحة البريطانية (NHS)")
write(6, s6)

# ================================================================ SLIDE 07 — TAKEAWAY + CTA
item = lambda big, small: f"""<div style="display:flex;align-items:center;gap:26px;padding:22px 0;border-bottom:1px solid rgba(246,240,228,.18);">
  <div class="num" style="flex:0 0 250px;font-size:48px;color:#E2C36B;text-align:center;">{big}</div>
  <div style="font-size:27px;line-height:1.45;color:{CREAM};">{small}</div></div>"""
s7 = page(7, f"""
<div style="position:absolute;top:150px;right:72px;left:72px;">
  <h1 style="font-size:58px;line-height:1.35;">الكرم إن كل ضيف ياكل أحلى أكل…<br><span style="color:#E2C36B">مش إن الأكل يفضل.</span></h1>
</div>
<div style="position:absolute;top:420px;right:72px;left:72px;border:1.5px solid rgba(226,195,107,.6);border-radius:30px;padding:30px 44px 18px;background:rgba(255,255,255,.04);">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
    <div style="font-family:'Reem Kufi';font-weight:600;font-size:30px;color:{CREAM};">كارت العزومة</div>
    <div style="font-family:'Cinzel';font-size:16px;letter-spacing:.3em;color:#E2C36B;direction:ltr;">SAVE THIS</div>
  </div>
  {item("٢٠٠ جم", "بروتين مطبوخ للضيف<br>على كل الأصناف مع بعض")}
  {item("⅓ كوباية", "رز ني للضيف — وأقل لو فيه محشي")}
  {item("+١٠٪", "زيادة أمان… مش الضعف")}
  <div style="display:flex;align-items:center;gap:26px;padding:22px 0 10px;">
    <div class="num" style="flex:0 0 250px;font-size:48px;color:#E2C36B;text-align:center;">ساعتين</div>
    <div style="font-size:27px;line-height:1.45;color:{CREAM};">وبعدها التلاجة — والرز خلال ساعة</div></div>
</div>
<div style="position:absolute;top:1060px;right:72px;left:300px;font-size:28px;line-height:1.55;color:{CREAM};">
  <b style="font-family:'Reem Kufi';color:#fff;">احفظوا البوست قبل العزومة الجاية،</b><br>وابعتوه للي دايمًا بيطبخ لجيش.</div>
<img src="../../../00_brand/lamma-emblem.png" style="position:absolute;top:1040px;left:72px;width:190px;">
<div style="position:absolute;bottom:56px;right:72px;font-family:'Aref Ruqaa';font-size:31px;color:#E2C36B;">على قد المحبة يحلى الأكل… وعلى قد الحسبة ميترميش</div>
""", "الخلاصة", "TAKEAWAY", dark=True, extra_css=".foot .wm{display:none}")
write(7, s7)
print("ok")
