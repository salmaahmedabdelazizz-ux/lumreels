"""LAMMA — brand-pillar series (3 posts). Real plate photo on top, cream panel with
bilingual pillar title + one line + CTA. Same template for all three so they read as a set."""
from build import CSS, page, NAVY, GOLD, CREAM, INK, MUTED, PH

PANEL = 380          # cream panel height
PHOTO_H = 1350 - PANEL

PILLARS = [
    dict(name="pillar-01-arab-identity", n="01", photo="pattern-plate-oak.png", ph_w=1080, ph_h=1350, top=-190,
         ar="الهوية العربية", en="ARAB IDENTITY",
         line="نقوش وتفاصيل مستوحاة من جمال وتنوّع ثقافاتنا العربية.. بتصميم عصري يحتفي بتراثنا المشترك",
         cta="اكتشفوا نقوشنا"),
    dict(name="pillar-02-personalization", n="02", photo="navy-rim-plate-linen.png", ph_w=1080, ph_h=1350, top=-190,
         ar="التخصيص حسب ذوقك", en="PERSONALIZATION",
         line="ذوقك، أسلوبك، سفرتك.. اختار التصميم والتفاصيل اللي تعبّر عن شخصيتك",
         cta="صمّم طقمك",
         overlay=True),
    dict(name="pillar-03-egyptian-heritage", n="03", photo="tanoura-plate.png", ph_w=1080, ph_h=1080, top=-40,
         ar="التراث المصري الأصيل", en="EGYPTIAN HERITAGE",
         line="فن تراثنا المصري الأصيل بروح معاصرة.. حتة من ثقافتنا في كل بيت",
         cta="اكتشفوا حكاياتنا"),
]

for p in PILLARS:
    over = ""
    if p.get("overlay"):
        # navy plate: centre (541,642) in a 1080x1350 render, shifted by `top`
        cx, cy = 541, 642 + p["top"]
        over = (f'<div class="abs gold" style="left:{cx-250}px;width:500px;top:{cy-112}px;text-align:center;'
                f"font-family:'Aref Ruqaa';font-weight:700;font-size:108px;line-height:1.05;\">بيت<br>العيلة</div>")
    body = f"""
<div class="abs" style="left:0;top:0;width:1080px;height:{PHOTO_H}px;overflow:hidden;">
  <img class="abs" src="{PH}{p['photo']}" style="left:0;top:{p['top']}px;width:{p['ph_w']}px;height:{p['ph_h']}px;">
  {over}
  <div class="abs" style="left:0;right:0;top:0;height:150px;background:linear-gradient(rgba(20,30,50,.38),rgba(20,30,50,0));"></div>
  <img class="abs" src="../../../00_brand/lamma-wordmark-cream.png" style="left:56px;top:52px;height:18px;">
  <div class="abs" style="right:56px;top:42px;font-family:'Cinzel';font-size:20px;letter-spacing:.2em;color:{CREAM};direction:ltr;">{p['n']} <span style="opacity:.6">/ 03</span></div>
</div>
<div class="abs" style="left:0;right:0;top:{PHOTO_H}px;height:3px;background:{GOLD};"></div>
<div class="abs" style="left:64px;right:64px;top:{PHOTO_H+44}px;display:flex;justify-content:space-between;align-items:baseline;">
  <div class="h" style="font-size:66px;line-height:1.15;">{p['ar']}</div>
  <div style="font-family:'Cinzel';font-size:19px;letter-spacing:.3em;color:{GOLD};direction:ltr;">{p['en']}</div>
</div>
<div class="abs" style="right:64px;left:64px;top:{PHOTO_H+150}px;font-size:30px;line-height:1.6;color:{INK};">{p['line']}</div>
<div class="abs" style="right:64px;left:64px;bottom:44px;display:flex;justify-content:space-between;align-items:center;">
  <span class="cta">{p['cta']} ←</span>
  <span style="font-family:'Cormorant Garamond';font-style:italic;font-size:24px;color:{MUTED};direction:ltr;">A Heritage of Your Own</span>
</div>
"""
    page(p["name"], body)
print("pillars ok")
