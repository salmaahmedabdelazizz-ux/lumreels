"""LAMMA — minimal «حسبة العزومة» carousel. One idea per slide, framed in an Arabic arch."""
import math, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "html"); os.makedirs(OUT, exist_ok=True)
NAVY = "#21385C"; GOLD = "#B88B2E"; CREAM = "#F5EFE3"; INK = "#26344A"; MUTED = "#8A8172"
TOTAL = 6

def star8(cx, cy, r, fill):
    pts = []
    for i in range(16):
        a = math.radians(i * 22.5 - 90); rr = r if i % 2 == 0 else r * 0.62
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'

def arch(x0, x1, top, spring, bottom, r):
    mid = (x0 + x1) / 2
    return (f"M{x0},{bottom} L{x0},{spring} A{r},{r} 0 0 1 {mid},{top} "
            f"A{r},{r} 0 0 1 {x1},{spring} L{x1},{bottom}")

def frame(color_line, color_gold):
    outer = arch(140, 940, 150, 520, 1160, 640)
    inner = arch(158, 922, 176, 528, 1160, 622)
    return (f'<svg width="1080" height="1350" style="position:absolute;inset:0" xmlns="http://www.w3.org/2000/svg">'
            f'<path d="{outer}" fill="none" stroke="{color_line}" stroke-width="2.2"/>'
            f'<path d="{inner}" fill="none" stroke="{color_gold}" stroke-width="1.2"/>'
            f'<line x1="110" y1="1160" x2="970" y2="1160" stroke="{color_line}" stroke-width="2.2"/>'
            f'{star8(540, 150, 15, color_gold)}</svg>')

CSS = f"""@import url('../../fonts/fonts.local.css');
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:{CREAM};color:{INK};direction:rtl;font-family:'Amiri',serif;position:relative;-webkit-font-smoothing:antialiased}}
.grain{{position:absolute;inset:0;opacity:.18;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .45 0 0 0 0 .4 0 0 0 0 .3 0 0 0 .3 0'/></filter><rect width='160' height='160' filter='url(%23n)'/></svg>")}}
.c{{position:absolute;left:200px;right:200px;text-align:center}}
.kick{{font-family:'Reem Kufi';font-weight:400;font-size:24px;color:{GOLD};letter-spacing:.02em}}
.big{{font-family:'Amiri';font-weight:700;color:{NAVY};line-height:1}}
.body{{font-size:36px;line-height:1.65;color:{INK}}}
.foot{{position:absolute;bottom:70px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:26px;direction:ltr}}
.foot img{{height:20px}} .foot span{{font-family:'Cormorant Garamond';font-size:22px;color:{MUTED};letter-spacing:.12em}}
"""

def page(n, inner, dark=False):
    bg = f"body{{background:{NAVY};color:{CREAM}}} .big{{color:{CREAM}}} .body{{color:#E6DECF}} .foot span{{color:#9FB0C8}}" if dark else ""
    wm = "lamma-wordmark-cream.png" if dark else "lamma-wordmark-navy.png"
    line = "#C9D2E0" if dark else NAVY
    return (f'<!doctype html><html lang="ar"><head><meta charset="utf-8"><style>{CSS}{bg}</style></head><body>'
            f'{frame(line, GOLD)}{inner}'
            f'<div class="foot"><img src="../../../00_brand/{wm}"><span>{n:02d} / {TOTAL:02d}</span></div>'
            f'<div class="grain"></div></body></html>')

def write(n, html):
    open(os.path.join(OUT, f"slide-{n:02d}.html"), "w", encoding="utf-8").write(html)

# 1 — hook
write(1, page(1, f"""
<div class="c kick" style="top:300px;">حسبة العزومة · من لَمّة</div>
<div class="c" style="top:390px;font-family:'Aref Ruqaa';font-weight:700;font-size:100px;line-height:1.45;color:{NAVY};">
  نصّ أكل العزومة<br>بيفضل…<br><span style="color:{GOLD}">والسبب الحسبة</span></div>
<div class="c body" style="top:950px;font-size:32px;color:{MUTED};">الحسبة الصح في ٤ أرقام ←</div>
"""))

def number_slide(n, kick, big, big_size, line1, line2):
    return page(n, f"""
<div class="c kick" style="top:330px;">{kick}</div>
<div class="c big" style="top:440px;font-size:{big_size}px;">{big}</div>
<div class="c" style="top:742px;height:2px;"><div style="width:60px;height:2px;background:{GOLD};margin:0 auto;"></div></div>
<div class="c body" style="top:790px;">{line1}<br><span style="color:{MUTED};font-size:31px;">{line2}</span></div>
""")

write(2, number_slide(2, "١ · البروتين", "٢٠٠ <span style='font-size:90px'>جم</span>", 230,
      "للضيف… على كل الأصناف مع بعض", "مش ٢٠٠ جم لكل صنف"))
write(3, number_slide(3, "٢ · الرز", "تُلت <span style='font-size:110px'>كوباية</span>", 190,
      "رز ني للضيف", "وأقل لو على السفرة محشي أو مكرونة"))
write(4, number_slide(4, "٣ · الزيادة", "١٠٪", 230,
      "زيادة أمان بس… مش الضعف", "كفاية للي هياخد تاني"))
write(5, number_slide(5, "٤ · بعد السفرة", "ساعتين", 200,
      "وبعدها الأكل يدخل التلاجة", "والرز خلال ساعة"))


def plate_svg(cx, cy, r):
    g = [f'<circle cx="{cx+6}" cy="{cy+10}" r="{r}" fill="#000" opacity=".25" filter="url(#b)"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FBF7EE"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r*0.96}" fill="none" stroke="{NAVY}" stroke-width="{r*0.03}"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r*0.74}" fill="none" stroke="{GOLD}" stroke-width="1.5"/>']
    for i in range(12):
        an = math.radians(i*30-90)
        g.append(star8(cx + r*0.85*math.cos(an), cy + r*0.85*math.sin(an), r*0.055, NAVY))
        an2 = math.radians(i*30+15-90)
        g.append(f'<circle cx="{cx + r*0.85*math.cos(an2):.1f}" cy="{cy + r*0.85*math.sin(an2):.1f}" r="{r*0.014}" fill="{GOLD}"/>')
    g.append(f'<ellipse cx="{cx-r*0.3}" cy="{cy-r*0.35}" rx="{r*0.3}" ry="{r*0.1}" fill="#fff" opacity=".5" transform="rotate(-35 {cx-r*0.3} {cy-r*0.35})"/>')
    return ('<svg width="1080" height="1350" style="position:absolute;inset:0" xmlns="http://www.w3.org/2000/svg">'
            '<defs><filter id="b"><feGaussianBlur stdDeviation="12"/></filter></defs>' + "".join(g) + '</svg>')

# 6 — closing (outbound: product + shop CTA)
write(6, page(6, plate_svg(540, 440, 175) + f"""
<img src="../../../00_brand/lamma-monogram-navy.png" style="position:absolute;top:372px;left:472px;width:136px;">
<div class="c" style="top:660px;font-family:'Aref Ruqaa';font-size:62px;line-height:1.6;color:{CREAM};">
  على قد المحبة يحلى الأكل<br><span style="color:#E2C36B">وعلى قد الحسبة ميترميش</span></div>
<div class="c" style="top:930px;"><span style="display:inline-block;border:1.5px solid #E2C36B;color:{CREAM};font-family:'Reem Kufi';font-size:30px;padding:12px 40px 16px;border-radius:40px;">اكتشفوا أطباق لَمّة ←</span></div>
<div class="c" style="top:1020px;font-family:'Cormorant Garamond';font-style:italic;font-size:26px;color:#9FB0C8;direction:ltr;">Bring your story to the table</div>
""", dark=True))
print("ok")
