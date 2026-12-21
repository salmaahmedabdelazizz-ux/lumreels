"""LAMMA — batch 3: more outbound identity content on real photos.
Singles: hospitality set, coffee cup, pattern detail, collections grid.
Carousel: «صمّم طقمك في ٣ خطوات» (5 slides)."""
from build import CSS, page, kick, NAVY, GOLD, CREAM, INK, MUTED, PH, GREEN

WM_N = "../../../00_brand/lamma-wordmark-navy.png"
WM_C = "../../../00_brand/lamma-wordmark-cream.png"

def gold_word(txt, cx, cy, w, size, extra=""):
    return (f'<div class="abs gold" style="left:{cx-w//2}px;width:{w}px;top:{cy-size*0.62:.0f}px;text-align:center;'
            f"font-family:'Aref Ruqaa';font-weight:700;font-size:{size}px;line-height:1.05;{extra}\">{txt}</div>")

def footer(cta, dark=False):
    wm = WM_C if dark else WM_N
    return f'''<div class="abs" style="right:64px;left:64px;bottom:52px;display:flex;justify-content:space-between;align-items:center;">
  <span class="cta" {'style="background:'+CREAM+';color:'+NAVY+'"' if dark else ''}>{cta} ←</span>
  <img src="{wm}" style="height:18px">
</div>'''

# ---------------------------------------------------------------- 04 · Hospitality — the full set
page("post-04-the-set", f"""
<img class="abs" src="{PH}place-setting-linen.png" style="left:0;top:60px;width:1080px;height:1350px;">
{gold_word("نوّرتونا", 592, 740, 320, 78)}
<div class="abs" style="left:0;right:0;top:0;height:330px;background:linear-gradient({CREAM} 62%, rgba(245,239,227,0));"></div>
<div class="abs kick" style="left:0;right:0;top:64px;">{kick("سفرة العزومة", "THE FULL SET")}</div>
<div class="abs h" style="left:60px;right:60px;top:108px;text-align:center;font-size:66px;">طقم كامل.. <span style="color:{GOLD}">بيستقبل ضيوفك بالنيابة عنك</span></div>
<div class="abs" style="left:0;right:0;bottom:0;height:230px;background:linear-gradient(rgba(245,239,227,0),{CREAM} 45%);"></div>
<div class="abs" style="left:0;right:0;bottom:140px;text-align:center;font-size:29px;color:{INK};">طبق تقديم · طبق عشا · كلمة ترحيب بخطك المفضّل</div>
{footer("اطلبوا الطقم كامل")}
""")

# ---------------------------------------------------------------- 05 · Coffee cup — Arabic Words on porcelain
page("post-05-coffee-cup", f"""
<img class="abs" src="{PH}coffee-cup-dallah.png" style="left:0;top:0;width:1080px;height:1350px;">
{gold_word("صباح الفل", 452, 800, 280, 52, "font-family:Amiri;opacity:.95;")}
<div class="abs" style="left:0;right:0;top:0;height:360px;background:linear-gradient(rgba(245,239,227,.94) 55%, rgba(245,239,227,0));"></div>
<div class="abs kick" style="left:0;right:0;top:64px;">{kick("كلام على طبق", "ARABIC WORDS")}</div>
<div class="abs h" style="left:60px;right:60px;top:108px;text-align:center;font-size:68px;">حتى فنجانك.. <span style="color:{GOLD}">ليه كلمة</span></div>
<div class="abs" style="left:0;right:0;top:218px;text-align:center;font-size:29px;color:{INK};">فناجين بخط عربي أصيل.. اختار كلمتك وإحنا نكتبها بالدهب</div>
<div class="abs" style="left:0;right:0;bottom:0;height:200px;background:linear-gradient(rgba(30,24,14,0),rgba(30,24,14,.55));"></div>
{footer("اختار كلمتك", dark=True)}
""")

# ---------------------------------------------------------------- 06 · Pattern detail — the 8-point star
page("post-06-the-star", f"""
<div class="abs" style="inset:0;background:{NAVY};"></div>
<div class="abs" style="left:160px;top:270px;width:760px;height:760px;border-radius:50%;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.35);border:3px solid {GOLD};">
  <img class="abs" src="{PH}pattern-plate-oak.png" style="left:-1080px;top:-1420px;width:2920px;height:3650px;">
</div>
<div class="abs kick" style="left:0;right:0;top:70px;">{kick("نقوشنا", "HERITAGE PATTERNS")}</div>
<div class="abs h" style="left:60px;right:60px;top:112px;text-align:center;font-size:68px;color:{CREAM};">النجمة الثمانية.. <span style="color:#D9B25A">توقيع الفن العربي</span></div>
<div class="abs" style="left:100px;right:100px;top:1150px;text-align:center;font-size:28px;color:{CREAM};opacity:.85;">نقشة عاشت قرون على الجوامع والمشربيات.. ودلوقتي على سفرتك</div>
{footer("اكتشفوا نقوشنا", dark=True)}
""")

# ---------------------------------------------------------------- 07 · Collections grid
cells = [
    ("pattern-plate-oak.png", 1080, 1350, -150, -170, "نقوشنا", "HERITAGE PATTERNS"),
    ("navy-rim-plate-linen.png", 1080, 1350, -170, -170, "خصّص طقمك", "PERSONALISED"),
    ("tanoura-plate.png", 1080, 1080, -170, -60, "حكاياتنا", "STORIES OF HERITAGE"),
    ("blank-plate-terrazzo.png", 1080, 1350, -170, -170, "كلام على طبق", "ARABIC WORDS"),
]
grid = ""
for i, (ph, w, h, l, t, ar, en) in enumerate(cells):
    x = 93 + (i % 2) * 454
    y = 270 + (i // 2) * 454
    extra = ""
    if ph.startswith("navy"):
        extra = gold_word("بيت<br>العيلة", 541 + l, 642 + t, 400, 92)
    if ph.startswith("blank"):
        extra = (f'<div class="abs" style="left:{534+l-200}px;width:400px;top:{636+t-110}px;text-align:center;font-family:\'Aref Ruqaa\';'
                 f'font-weight:700;font-size:92px;line-height:1.1;color:{GREEN};mix-blend-mode:multiply;">بالهنا<br>والشفا</div>')
    grid += f'''<div class="abs" style="left:{x}px;top:{y}px;width:440px;height:440px;overflow:hidden;">
  <div class="abs" style="left:0;top:0;width:1080px;height:1350px;transform:scale(.575);transform-origin:0 0;">
    <img class="abs" src="{PH}{ph}" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;">{extra}
  </div>
  <div class="abs" style="left:0;right:0;bottom:0;padding:40px 0 16px;text-align:center;background:linear-gradient(rgba(20,30,50,0),rgba(20,30,50,.75));">
    <div style="font-family:'Aref Ruqaa';font-weight:700;font-size:38px;color:{CREAM};line-height:1.1">{ar}</div>
    <div style="font-family:'Cinzel';font-size:13px;letter-spacing:.28em;color:#E3C479;direction:ltr">{en}</div>
  </div>
</div>'''
page("post-07-collections", f"""
<div class="abs kick" style="left:0;right:0;top:80px;">{kick("تشكيلة لمّة", "THE COLLECTIONS")}</div>
<div class="abs h" style="left:60px;right:60px;top:124px;text-align:center;font-size:64px;">أربع حكايات.. <span style="color:{GOLD}">اختار اللي تشبهك</span></div>
{grid}
{footer("تسوقوا التشكيلة")}
""")

# ---------------------------------------------------------------- Carousel · صمّم طقمك في ٣ خطوات
NAVY_CX, NAVY_CY = 541, 642
def slide(n, body):
    page(f"carousel-custom-{n:02d}", body + f'''<div class="abs" style="left:64px;top:56px;font-family:Cinzel;font-size:18px;letter-spacing:.2em;color:{MUTED};direction:ltr">{n:02d} / 05</div>''')

slide(1, f"""
<img class="abs" src="{PH}navy-rim-plate-linen.png" style="left:0;top:110px;width:1080px;height:1350px;">
<div class="abs" style="left:0;right:0;top:0;height:400px;background:linear-gradient({CREAM} 65%, rgba(245,239,227,0));"></div>
<div class="abs kick" style="left:0;right:0;top:96px;">{kick("صمّم طقمك", "A HERITAGE OF YOUR OWN")}</div>
<div class="abs h" style="left:60px;right:60px;top:140px;text-align:center;font-size:80px;line-height:1.25;">طقمك على ذوقك<br><span style="color:{GOLD}">في ٣ خطوات</span></div>
<div class="abs" style="left:0;right:0;bottom:70px;text-align:center;font-family:'Reem Kufi';font-size:26px;color:{NAVY};">اسحب ←</div>
""")

def step_slide(n, num, title, sub, photo_html, options):
    opts = "".join(f'<span class="step">{o}</span>' for o in options)
    slide(n, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:860px;overflow:hidden;">{photo_html}</div>
<div class="abs" style="left:0;right:0;top:860px;height:3px;background:{GOLD};"></div>
<div class="abs" style="right:64px;top:900px;font-family:'Aref Ruqaa';font-weight:700;font-size:120px;line-height:1;color:{GOLD};">{num}</div>
<div class="abs h" style="right:180px;left:64px;top:912px;font-size:62px;line-height:1.2;">{title}</div>
<div class="abs" style="right:180px;left:64px;top:1000px;font-size:28px;color:{INK};">{sub}</div>
<div class="abs" style="right:64px;left:64px;top:1110px;display:flex;gap:14px;flex-wrap:wrap;">{opts}</div>
""")

step_slide(2, "١", "اختار الإطار", "لون الحافة ونقشتها.. من الكحلي والدهبي للتراكوتا والزيتي",
           f'<img class="abs" src="{PH}place-setting-linen.png" style="left:-270px;top:-420px;width:1620px;height:2025px;">',
           ["كحلي ودهبي", "تراكوتا", "زيتي", "دهبي رفيع"])
step_slide(3, "٢", "اختار النقشة", "نقوش عربية وإسلامية، أو رسومات من تراثنا المصري",
           f'<img class="abs" src="{PH}pattern-plate-oak.png" style="left:-120px;top:-330px;width:1320px;height:1650px;">',
           ["النجمة الثمانية", "الأرابيسك", "التنورة", "اللوتس"])
step_slide(4, "٣", "اكتب كلمتك", "اسم العيلة، دعوة حلوة، أو كلمة من لهجتنا.. بخط عربي أصيل",
           f'<img class="abs" src="{PH}navy-rim-plate-linen.png" style="left:-120px;top:-340px;width:1320px;height:1650px;">'
           + gold_word("بيت<br>العيلة", int(541*1320/1080) - 120, int(642*1320/1080) - 340, 600, 130),
           ["رقعة", "ثلث", "كوفي", "نسخ"])

slide(5, f"""
<div class="abs" style="inset:0;background:{NAVY};"></div>
<div class="abs" style="left:240px;top:250px;width:600px;height:600px;border-radius:50%;overflow:hidden;border:3px solid {GOLD};">
  <img class="abs" src="{PH}navy-rim-plate-linen.png" style="left:-155px;top:-240px;width:909px;height:1136px;">
  {gold_word("بيت<br>العيلة", 300, 300, 400, 92)}
</div>
<div class="abs h" style="left:60px;right:60px;top:920px;text-align:center;font-size:70px;color:{CREAM};">سفرتك تستاهل تشبهك</div>
<div class="abs" style="left:0;right:0;top:1030px;text-align:center;font-family:'Cormorant Garamond';font-style:italic;font-size:30px;color:#D9B25A;">LAMMA — A Heritage of Your Own</div>
<div class="abs" style="left:0;right:0;top:1120px;text-align:center;"><span class="cta" style="background:{CREAM};color:{NAVY};">ابعتلنا رسالة وصمّم طقمك ←</span></div>
""".replace(f'color:{MUTED}', 'color:#B9B2A3'))
print("batch3 ok")
