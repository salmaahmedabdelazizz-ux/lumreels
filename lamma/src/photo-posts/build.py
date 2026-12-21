"""LAMMA — photo posts built on real generated plate photography (Canva AI, exported at full res).
Arabic on the plates is typeset (never AI-generated) and blended into the glaze."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "html"); os.makedirs(OUT, exist_ok=True)
PH = "../../../01_products/photos/"
NAVY = "#21385C"; GOLD = "#B88B2E"; CREAM = "#F5EFE3"; INK = "#26344A"; MUTED = "#7C7466"; GREEN = "#183A2A"

CSS = f"""@import url('../../fonts/fonts.local.css');
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:{CREAM};color:{INK};direction:rtl;font-family:'Amiri',serif;position:relative;-webkit-font-smoothing:antialiased}}
.abs{{position:absolute}}
.kick{{font-family:'Reem Kufi';font-size:23px;color:{GOLD};display:flex;gap:14px;align-items:center;justify-content:center}}
.kick .en{{font-family:'Cinzel';font-size:15px;letter-spacing:.34em;direction:ltr}}
.kick i{{width:6px;height:6px;background:{GOLD};transform:rotate(45deg);display:inline-block}}
.h{{font-family:'Aref Ruqaa';font-weight:700;color:{NAVY};line-height:1.35}}
.cta{{display:inline-block;font-family:'Reem Kufi';font-size:25px;color:{CREAM};background:{NAVY};padding:11px 36px 15px;border-radius:40px;word-spacing:.3em}}
.step{{font-family:'Reem Kufi';font-size:25px;color:{NAVY};border:1.5px solid {GOLD};border-radius:30px;padding:6px 24px 10px;background:rgba(245,239,227,.9)}}
.gold{{background:linear-gradient(170deg,#7A5518 0%,#C99A3E 28%,#F3DA92 46%,#B8852C 62%,#8E6421 82%,#D6AE57 100%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 1px 0 rgba(255,250,235,.55)) drop-shadow(0 2px 2px rgba(60,40,10,.35))}}
"""

def page(name, body):
    html = f'<!doctype html><html lang="ar"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'
    open(os.path.join(OUT, f"{name}.html"), "w", encoding="utf-8").write(html)

def kick(ar, en):
    return f'<span>{ar}</span><i></i><span class="en">{en}</span>'

# ----------------------------------------------------------------- 01 · Heritage, renewed (Tanoura)
page("post-01-heritage-renewed", f"""
<img class="abs" src="{PH}tanoura-plate.png" style="left:0;top:330px;width:1080px;height:1080px;object-fit:cover;">
<div class="abs" style="left:0;right:0;top:0;height:420px;background:linear-gradient({CREAM} 72%, rgba(245,239,227,0));"></div>
<div class="abs kick" style="left:0;right:0;top:70px;">{kick("حكاياتنا", "STORIES OF HERITAGE")}</div>
<div class="abs h" style="left:60px;right:60px;top:118px;text-align:center;font-size:70px;">من جمال هويتنا العربية<br><span style="color:{GOLD}">استوحينا تصميماتنا</span></div>
<div class="abs" style="left:0;right:0;bottom:0;height:200px;background:linear-gradient(rgba(33,56,92,0),rgba(24,38,64,.82));"></div>
<div class="abs" style="right:64px;bottom:62px;font-family:'Aref Ruqaa';font-size:38px;color:{CREAM};">تراث متجدد على سفرتك</div>
<div class="abs" style="left:64px;bottom:58px;"><span class="cta" style="background:{CREAM};color:{NAVY};">اكتشفوا تصميماتنا ←</span></div>
<img class="abs" src="../../../00_brand/lamma-wordmark-cream.png" style="right:66px;bottom:120px;height:18px;">
""")

# ----------------------------------------------------------------- 02 · Customise your set (navy plate)
# photo is 1638x2048 = exactly 4:5 -> plate centre (541,642) r≈392 in post coords
CX, CY = 541, 642
page("post-02-customise", f"""
<img class="abs" src="{PH}navy-rim-plate-linen.png" style="left:0;top:0;width:1080px;height:1350px;">
<div class="abs gold" style="left:{CX-260}px;width:520px;top:{CY-118}px;text-align:center;font-family:'Aref Ruqaa';font-weight:700;font-size:118px;line-height:1.05;">بيت<br>العيلة</div>
<div class="abs" style="left:{CX-28}px;top:{CY+150}px;width:56px;text-align:center;"><svg width="56" height="22"><polygon points="28,1 31,8 38,5 35,12 42,15 35,18 38,25 31,22 28,29 25,22 18,25 21,18 14,15 21,12 18,5 25,8" transform="scale(.75) translate(9,-2)" fill="#C99A3E"/></svg></div>
<div class="abs" style="left:0;right:0;top:0;height:250px;background:linear-gradient(rgba(245,239,227,.92) 55%, rgba(245,239,227,0));"></div>
<div class="abs kick" style="left:0;right:0;top:60px;">{kick("صمّم طقمك", "CUSTOMISE")}</div>
<div class="abs h" style="left:60px;right:60px;top:100px;text-align:center;font-size:64px;">خصّص طقمك… <span style="color:{GOLD}">وخلّيه يشبهك</span></div>
<div class="abs" style="left:0;right:0;bottom:0;height:330px;background:linear-gradient(rgba(245,239,227,0),rgba(245,239,227,.96) 38%);"></div>
<div class="abs" style="left:0;right:0;bottom:220px;display:flex;justify-content:center;gap:16px;">
  <span class="step">١&nbsp; اختار الإطار</span><span class="step">٢&nbsp; اختار النقشة</span><span class="step">٣&nbsp; اكتب كلمتك</span>
</div>
<div class="abs" style="left:60px;right:60px;bottom:150px;text-align:center;font-size:31px;color:{INK};">لأن سفرتك تستاهل تكون مختلفة… وتشبهك</div>
<div class="abs" style="left:0;right:0;bottom:62px;display:flex;justify-content:center;align-items:center;gap:30px;direction:ltr;">
  <img src="../../../00_brand/lamma-wordmark-navy.png" style="height:18px">
  <span style="font-family:'Cormorant Garamond';font-style:italic;font-size:24px;color:{MUTED}">A Heritage of Your Own</span>
  <span class="cta" style="direction:rtl">صمّم طقمك ←</span>
</div>
""")

# ----------------------------------------------------------------- 03 · Arabic words (terrazzo plate)
# 4:5 photo -> plate centre (534,636) r≈369
X, Y = 534, 636
page("post-03-arabic-words", f"""
<img class="abs" src="{PH}blank-plate-terrazzo.png" style="left:0;top:0;width:1080px;height:1350px;">
<div class="abs" style="left:{X-230}px;width:460px;top:{Y-150}px;text-align:center;font-family:'Aref Ruqaa';font-weight:700;font-size:112px;line-height:1.12;color:{GREEN};mix-blend-mode:multiply;opacity:.93;filter:blur(.35px);">بالهنا<br>والشفا</div>
<div class="abs" style="left:0;right:0;bottom:0;height:300px;background:{CREAM};"></div>
<div class="abs kick" style="left:0;right:0;bottom:232px;">{kick("كلام على طبق", "ARABIC WORDS")}</div>
<div class="abs h" style="left:60px;right:60px;bottom:140px;text-align:center;font-size:58px;">كل طبق ليه حكاية… <span style="color:{GOLD}">وكل كلمة ليها طعم</span></div>
<div class="abs" style="left:0;right:0;bottom:52px;display:flex;justify-content:center;align-items:center;gap:30px;direction:ltr;">
  <img src="../../../00_brand/lamma-wordmark-navy.png" style="height:18px">
  <span class="cta" style="direction:rtl">اكتشفوا كلام على طبق ←</span>
</div>
""")
print("ok")
