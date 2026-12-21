"""LAMMA — minimal identity posts. Each post = one LAMMA plate design + one line + one CTA."""
import math, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "html"); os.makedirs(OUT, exist_ok=True)

NAVY = "#21385C"; NAVY_D = "#192C49"; GOLD = "#B88B2E"; GOLD_L = "#D9B35A"; CREAM = "#F5EFE3"
INK = "#26344A"; MUTED = "#8A8172"; TERRA = "#B4563A"; OLIVE = "#6E7B3B"; GREEN = "#1F4A35"

_uid = [0]
def uid():
    _uid[0] += 1; return f"u{_uid[0]}"

def star8(cx, cy, r, fill, rot=0, extra=""):
    pts = []
    for i in range(16):
        a = math.radians(rot + i * 22.5 - 90); rr = r if i % 2 == 0 else r * 0.62
        pts.append(f"{cx + rr*math.cos(a):.2f},{cy + rr*math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" {extra}/>'

# ------------------------------------------------------------------ ceramic plate
def plate(cx, cy, r, art, glaze=("#FFFDF8", "#F7F1E5", "#E6DCC8"), dark=False):
    """Top-down ceramic plate: shadow, glazed body, rim lip, well, artwork, glaze highlight."""
    i = uid()
    g0, g1, g2 = glaze
    hl = 0.55 if not dark else 0.22
    return f"""
<defs>
 <radialGradient id="{i}b" cx="45%" cy="40%" r="62%"><stop offset="0" stop-color="{g0}"/><stop offset=".78" stop-color="{g1}"/><stop offset="1" stop-color="{g2}"/></radialGradient>
 <radialGradient id="{i}w" cx="50%" cy="50%" r="50%"><stop offset=".86" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{.10 if not dark else .25}"/></radialGradient>
 <linearGradient id="{i}h" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="{hl}"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <filter id="{i}s" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="{r*0.045:.1f}"/></filter>
 <filter id="{i}s2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="{r*0.012:.1f}"/></filter>
 <clipPath id="{i}c"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>
</defs>
<ellipse cx="{cx + r*0.05:.1f}" cy="{cy + r*0.09:.1f}" rx="{r*0.99:.1f}" ry="{r*0.97:.1f}" fill="#2a1e0e" opacity=".22" filter="url(#{i}s)"/>
<ellipse cx="{cx + r*0.015:.1f}" cy="{cy + r*0.03:.1f}" rx="{r:.1f}" ry="{r:.1f}" fill="#2a1e0e" opacity=".18" filter="url(#{i}s2)"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{i}b)"/>
<g clip-path="url(#{i}c)">{art}</g>
<circle cx="{cx}" cy="{cy}" r="{r*0.76:.1f}" fill="url(#{i}w)"/>
<circle cx="{cx}" cy="{cy}" r="{r*0.765:.1f}" fill="none" stroke="#000" stroke-opacity="{.05 if not dark else .18}" stroke-width="{r*0.012:.1f}"/>
<circle cx="{cx}" cy="{cy}" r="{r*0.755:.1f}" fill="none" stroke="#fff" stroke-opacity="{.5 if not dark else .12}" stroke-width="{r*0.006:.1f}"/>
<circle cx="{cx}" cy="{cy}" r="{r-1:.1f}" fill="none" stroke="#000" stroke-opacity=".10" stroke-width="2"/>
<path d="M{cx - r*0.93:.1f},{cy - r*0.05:.1f} A{r*0.93:.1f},{r*0.93:.1f} 0 0 1 {cx - r*0.05:.1f},{cy - r*0.93:.1f}" fill="none" stroke="url(#{i}h)" stroke-width="{r*0.07:.1f}" stroke-linecap="round" opacity=".9"/>
<ellipse cx="{cx - r*0.25:.1f}" cy="{cy - r*0.3:.1f}" rx="{r*0.28:.1f}" ry="{r*0.08:.1f}" fill="#fff" opacity="{.16 if not dark else .06}" transform="rotate(-40 {cx - r*0.25:.1f} {cy - r*0.3:.1f})"/>
"""

def ring(cx, cy, rr, color, w, op=1):
    return f'<circle cx="{cx}" cy="{cy}" r="{rr:.1f}" fill="none" stroke="{color}" stroke-width="{w}" opacity="{op}"/>'

# ------------------------------------------------------------------ plate artworks
def art_words_hana(cx, cy, r):
    """كلام على طبق — white plate, green rim line, بالهنا والشفا in Ruqaa (homage to the reference)."""
    return (ring(cx, cy, r*0.975, GREEN, r*0.016) +
            f'<g font-family="Aref Ruqaa" font-weight="700" fill="{GREEN}" text-anchor="middle" opacity=".93">'
            f'<text x="{cx + r*0.12:.0f}" y="{cy - r*0.06:.0f}" font-size="{r*0.30:.0f}">بالهنا</text>'
            f'<text x="{cx - r*0.05:.0f}" y="{cy + r*0.30:.0f}" font-size="{r*0.30:.0f}">والشفا</text></g>'
            + star8(cx + r*0.44, cy + r*0.40, r*0.035, GOLD))

def art_words_lamma(cx, cy, r):
    """كلام على طبق — cream plate, navy rim band, لَمّة as the only artwork."""
    return (ring(cx, cy, r*0.955, NAVY, r*0.07) + ring(cx, cy, r*0.89, GOLD, r*0.008) +
            star8(cx, cy - r*0.42, r*0.06, GOLD) +
            f'<text x="{cx}" y="{cy + r*0.17:.0f}" text-anchor="middle" font-family="Aref Ruqaa" font-weight="700" font-size="{r*0.50:.0f}" fill="{NAVY}">لَمّة</text>'
            f'<text x="{cx}" y="{cy + r*0.48:.0f}" text-anchor="middle" font-family="Amiri" font-size="{r*0.09:.0f}" fill="{GOLD}">حلوة اللمّة</text>')

def art_pattern_star(cx, cy, r):
    """نقوشنا — navy glaze, gold 16-fold star lattice."""
    g = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{NAVY}"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#navyglow)"/>']
    R = r * 0.62
    pts = [(cx + R*math.cos(math.radians(k*22.5 - 90)), cy + R*math.sin(math.radians(k*22.5 - 90))) for k in range(16)]
    for k in range(16):
        x0, y0 = pts[k]; x1, y1 = pts[(k + 6) % 16]
        g.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{GOLD_L}" stroke-width="{r*0.009:.1f}"/>')
    g.append(ring(cx, cy, R, GOLD_L, r*0.009))
    g.append(star8(cx, cy, r*0.17, GOLD_L))
    g.append(star8(cx, cy, r*0.085, NAVY, rot=22.5))
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.03:.1f}" fill="{GOLD_L}"/>')
    for k in range(16):
        a = math.radians(k*22.5 - 90)
        g.append(star8(cx + r*0.78*math.cos(a), cy + r*0.78*math.sin(a), r*0.04, GOLD_L, rot=k*22.5))
        a2 = math.radians(k*22.5 + 11.25 - 90)
        g.append(f'<circle cx="{cx + r*0.78*math.cos(a2):.1f}" cy="{cy + r*0.78*math.sin(a2):.1f}" r="{r*0.009:.1f}" fill="{GOLD_L}"/>')
    g.append(ring(cx, cy, r*0.70, GOLD_L, r*0.006, .8))
    g.append(ring(cx, cy, r*0.87, GOLD_L, r*0.006, .8))
    g.append(ring(cx, cy, r*0.965, GOLD_L, r*0.012))
    return "".join(g)

def art_pattern_rosette(cx, cy, r):
    """نقوشنا — cream plate, terracotta rosette, olive scalloped border."""
    g = []
    for k in range(16):
        a = k * 22.5
        g.append(f'<ellipse cx="{cx}" cy="{cy - r*0.27:.1f}" rx="{r*0.065:.1f}" ry="{r*0.20:.1f}" fill="{TERRA}" opacity=".92" transform="rotate({a} {cx} {cy})"/>')
    for k in range(16):
        a = k * 22.5 + 11.25
        g.append(f'<ellipse cx="{cx}" cy="{cy - r*0.22:.1f}" rx="{r*0.035:.1f}" ry="{r*0.11:.1f}" fill="{GOLD}" opacity=".9" transform="rotate({a} {cx} {cy})"/>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.10:.1f}" fill="{OLIVE}"/>')
    g.append(star8(cx, cy, r*0.07, "#F7F1E5"))
    g.append(ring(cx, cy, r*0.54, TERRA, r*0.01))
    # ring of small arches (mihrab motif)
    n = 24
    for k in range(n):
        a = k * 360 / n
        g.append(f'<path d="M{cx - r*0.04:.1f},{cy - r*0.56:.1f} L{cx - r*0.04:.1f},{cy - r*0.62:.1f} Q{cx:.1f},{cy - r*0.70:.1f} {cx + r*0.04:.1f},{cy - r*0.62:.1f} L{cx + r*0.04:.1f},{cy - r*0.56:.1f}" '
                 f'fill="none" stroke="{TERRA}" stroke-width="{r*0.008:.1f}" transform="rotate({a} {cx} {cy})"/>')
    # olive rim band + scalloped lace edge
    g.append(ring(cx, cy, r*0.945, OLIVE, r*0.07))
    g.append(ring(cx, cy, r*0.895, GOLD, r*0.006))
    n = 36
    for k in range(n):
        a0 = math.radians(k * 360 / n - 90); a1 = math.radians((k + 1) * 360 / n - 90)
        x0, y0 = cx + r*0.86*math.cos(a0), cy + r*0.86*math.sin(a0)
        x1, y1 = cx + r*0.86*math.cos(a1), cy + r*0.86*math.sin(a1)
        g.append(f'<path d="M{x0:.1f},{y0:.1f} A{r*0.075:.1f},{r*0.075:.1f} 0 0 0 {x1:.1f},{y1:.1f}" fill="none" stroke="{OLIVE}" stroke-width="{r*0.008:.1f}"/>')
        am = math.radians((k + 0.5) * 360 / n - 90)
        g.append(f'<circle cx="{cx + r*0.80*math.cos(am):.1f}" cy="{cy + r*0.80*math.sin(am):.1f}" r="{r*0.008:.1f}" fill="{TERRA}"/>')
    return "".join(g)

def art_tanoura(cx, cy, r, line_only=False):
    """حكاياتنا — Tanoura dancer, contemporary folk illustration."""
    s = r / 300.0
    T = f'transform="translate({cx} {cy + r*0.05:.1f}) scale({s:.4f})"'
    colors = [NAVY, TERRA, GOLD, OLIVE, "#C98B8B", NAVY]
    skirt = "M-34,-6 C-90,40 -150,95 -182,150 C-60,188 60,188 182,150 C150,95 90,40 34,-6 Z"
    parts = [f'<g {T}>']
    # motion arcs
    for k, (rad, op) in enumerate([(205, .55), (228, .35)]):
        parts.append(f'<path d="M{-rad},60 A{rad},{rad*0.55} 0 0 0 {rad*0.2},{60 + rad*0.53}" fill="none" stroke="{NAVY}" stroke-width="3" opacity="{op}" stroke-linecap="round"/>')
        parts.append(f'<path d="M{rad},30 A{rad},{rad*0.5} 0 0 1 {rad*0.55},{30 + rad*0.42}" fill="none" stroke="{GOLD}" stroke-width="3" opacity="{op}" stroke-linecap="round"/>')
    # nested skirt bands (scaled from the waist)
    for k, sc in enumerate([1.0, 0.86, 0.72, 0.58, 0.44, 0.30]):
        parts.append(f'<path d="{skirt}" fill="{colors[k]}" transform="translate(0 -6) scale({sc}) translate(0 6)"/>')
        if k < 5:
            hem_y = 150 * sc + 25 * sc
            for d in range(-5, 6):
                x = d * 30 * sc
                parts.append(f'<circle cx="{x:.1f}" cy="{(150*sc + 27*sc*(1-(d/6)**2) - 6*(1-sc)):.1f}" r="{2.6:.1f}" fill="#F7F1E5" opacity=".85"/>')
    # torso: shirt + vest
    parts.append('<path d="M-26,-92 L26,-92 L36,-4 L-36,-4 Z" fill="#F7F1E5" stroke="#21385C" stroke-width="2.5"/>')
    parts.append(f'<path d="M-26,-92 L-6,-92 L-10,-4 L-36,-4 Z" fill="{NAVY}"/><path d="M26,-92 L6,-92 L10,-4 L36,-4 Z" fill="{NAVY}"/>')
    parts.append(f'<rect x="-38" y="-12" width="76" height="12" rx="4" fill="{GOLD}"/>')
    # arms
    parts.append(f'<path d="M22,-84 C48,-110 62,-140 70,-176" fill="none" stroke="{NAVY}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M22,-84 C48,-110 62,-140 70,-176" fill="none" stroke="#F7F1E5" stroke-width="10" stroke-linecap="round"/>'
                 f'<circle cx="71" cy="-182" r="8" fill="#D7A07A"/>')
    parts.append(f'<path d="M-22,-84 C-55,-80 -82,-70 -104,-92" fill="none" stroke="{NAVY}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-22,-84 C-55,-80 -82,-70 -104,-92" fill="none" stroke="#F7F1E5" stroke-width="10" stroke-linecap="round"/>'
                 f'<circle cx="-109" cy="-96" r="8" fill="#D7A07A"/>')
    # head + tall hat
    parts.append('<rect x="-7" y="-104" width="14" height="14" fill="#D7A07A"/>')
    parts.append('<circle cx="0" cy="-118" r="20" fill="#D7A07A"/>')
    parts.append(f'<path d="M-15,-134 L-12,-190 Q0,-196 12,-190 L15,-134 Z" fill="{TERRA}"/>'
                 f'<rect x="-16" y="-140" width="32" height="7" rx="2" fill="{NAVY}"/>')
    parts.append('</g>')
    return (ring(cx, cy, r*0.965, NAVY, r*0.018) + ring(cx, cy, r*0.93, GOLD, r*0.005) +
            "".join(parts))

# ------------------------------------------------------------------ page shell
CSS = f"""@import url('../../fonts/fonts.local.css');
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:{CREAM};color:{INK};direction:rtl;font-family:'Amiri',serif;position:relative;-webkit-font-smoothing:antialiased}}
.grain{{position:absolute;inset:0;opacity:.16;mix-blend-mode:multiply;pointer-events:none;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .45 0 0 0 0 .4 0 0 0 0 .3 0 0 0 .3 0'/></filter><rect width='160' height='160' filter='url(%23n)'/></svg>")}}
.c{{position:absolute;left:90px;right:90px;text-align:center}}
.kick{{font-family:'Reem Kufi';font-size:24px;color:{GOLD};display:flex;justify-content:center;align-items:center;gap:16px}}
.kick .en{{font-family:'Cinzel';font-size:16px;letter-spacing:.34em;direction:ltr}}
.kick i{{width:6px;height:6px;background:{GOLD};transform:rotate(45deg);display:inline-block}}
.h{{font-family:'Aref Ruqaa';font-weight:700;color:{NAVY};line-height:1.35}}
.cta{{display:inline-block;font-family:'Reem Kufi';font-size:27px;color:{NAVY};border:1.5px solid {NAVY};padding:10px 38px 14px;border-radius:40px}}
.wm{{position:absolute;bottom:62px;left:0;right:0;text-align:center}} .wm img{{height:19px}}
svg.art{{position:absolute;inset:0}}
"""

def page(name, body, svgbody, bg=CREAM, dark=False, extra=""):
    darkcss = (f"body{{background:{bg}}} .h{{color:{CREAM}}} .cta{{color:{CREAM};border-color:{GOLD_L}}} .kick{{color:{GOLD_L}}} .kick i{{background:{GOLD_L}}}"
               if dark else f"body{{background:{bg}}}")
    wm = "lamma-wordmark-cream.png" if dark else "lamma-wordmark-navy.png"
    html = (f'<!doctype html><html lang="ar"><head><meta charset="utf-8"><style>{CSS}{darkcss}{extra}</style></head><body>'
            f'<svg class="art" width="1080" height="1350" viewBox="0 0 1080 1350" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><radialGradient id="navyglow" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#2E4C78" stop-opacity=".9"/><stop offset="1" stop-color="#2E4C78" stop-opacity="0"/></radialGradient></defs>'
            f'{svgbody}</svg>{body}<div class="wm"><img src="../../../00_brand/{wm}"></div><div class="grain"></div></body></html>')
    open(os.path.join(OUT, f"{name}.html"), "w", encoding="utf-8").write(html)

def kick(ar, en):
    return f'<span>{ar}</span><i></i><span class="en">{en}</span>'

# ================================================================ POSTS
# 01 — Brand intro: three collections, three plates
p1 = (plate(300, 790, 205, art_words_lamma(300, 790, 205)) +
      plate(780, 790, 205, art_tanoura(780, 790, 205)) +
      plate(540, 850, 225, art_pattern_star(540, 850, 225), dark=True))
page("post-01-lamma", f"""
<div class="c kick" style="top:120px;">{kick("لَمّة", "LAMMA")}</div>
<div class="c h" style="top:180px;font-size:84px;">حكايتنا على طبق</div>
<div class="c" style="top:340px;font-size:30px;color:{MUTED};">كلامنا · حكاياتنا · نقوشنا</div>
<div class="c" style="top:1150px;"><span class="cta">اكتشفوا لَمّة ←</span></div>
""", p1)

# 02 — Arabic Words: بالهنا والشفا
page("post-02-arabic-words-hana", f"""
<div class="c kick" style="top:120px;">{kick("كلام على طبق", "ARABIC WORDS")}</div>
<div class="c h" style="top:180px;font-size:76px;">أحلى كلامنا… على سفرتكم</div>
<div class="c" style="top:1150px;"><span class="cta">اكتشفوا مجموعة كلام على طبق ←</span></div>
""", plate(540, 720, 345, art_words_hana(540, 720, 345), glaze=("#FFFFFF", "#FAF8F3", "#E7E2D6")),
    bg="#EAE3D6")

# 03 — Arabic Words: لَمّة
page("post-03-arabic-words-lamma", f"""
<div class="c kick" style="top:120px;">{kick("كلام على طبق", "ARABIC WORDS")}</div>
<div class="c h" style="top:180px;font-size:76px;">الكلمة اللي بتجمعنا</div>
<div class="c" style="top:1150px;"><span class="cta">اطلبوا طبق «لَمّة» ←</span></div>
""", plate(540, 720, 345, art_words_lamma(540, 720, 345)))

# 04 — Heritage Patterns: navy & gold star
page("post-04-patterns-star", f"""
<div class="c kick" style="top:120px;">{kick("نقوشنا", "HERITAGE PATTERNS")}</div>
<div class="c h" style="top:180px;font-size:76px;">هندسة فنّنا… بخيط دهب</div>
<div class="c" style="top:1150px;"><span class="cta">اكتشفوا نقوشنا ←</span></div>
""", plate(540, 720, 345, art_pattern_star(540, 720, 345), dark=True), bg="#EFE7D8")

# 05 — Stories of Heritage: Tanoura
page("post-05-stories-tanoura", f"""
<div class="c kick" style="top:120px;">{kick("حكاياتنا", "STORIES OF HERITAGE")}</div>
<div class="c h" style="top:180px;font-size:76px;">التنورة بتلف… على طبق</div>
<div class="c" style="top:1150px;"><span class="cta">اكتشفوا حكاياتنا ←</span></div>
""", plate(540, 720, 345, art_tanoura(540, 720, 345)), bg=NAVY, dark=True)

# 06 — Heritage Patterns: terracotta rosette
page("post-06-patterns-rosette", f"""
<div class="c kick" style="top:120px;">{kick("نقوشنا", "HERITAGE PATTERNS")}</div>
<div class="c h" style="top:180px;font-size:76px;">من بلاط بيوتنا القديمة</div>
<div class="c" style="top:1150px;"><span class="cta">تسوّقوا المجموعة ←</span></div>
""", plate(540, 720, 345, art_pattern_rosette(540, 720, 345)), bg="#E9DCCB")
print("ok")
