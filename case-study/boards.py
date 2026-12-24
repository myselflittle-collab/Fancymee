"""The 14 Fancymee Behance boards (3200 px wide): an independent fashion magazine."""
from ui import *
from data import *

CSS = f"""
.board{{width:3200px;position:relative;overflow:hidden;background:{C['paper']};color:{C['ink']}}}
.fol{{position:absolute;left:150px;right:150px;bottom:54px;display:flex;justify-content:space-between;font:600 24px Jak;letter-spacing:.06em;text-transform:uppercase;color:{C['mute']};z-index:20}}
.kick{{font:700 28px Jak;letter-spacing:.16em;text-transform:uppercase;color:{C['coral']}}}
.H{{font:800 168px/.92 Brico;letter-spacing:-.05em}}
.H2{{font:800 128px/.95 Brico;letter-spacing:-.045em}}
.txt{{font:500 40px/1.45 Jak}}
.sm{{font:500 32px/1.45 Jak;color:{C['mute']}}}
.cap{{font:600 28px/1.35 Jak}}
.cap b{{display:block;font:800 40px Brico;letter-spacing:-.02em;margin-bottom:6px}}
.vert{{position:absolute;writing-mode:vertical-rl;transform:rotate(180deg);font:700 26px Jak;letter-spacing:.3em;text-transform:uppercase;color:{C['mute']}}}
.rule{{height:3px;background:{C['ink']}}}
.ph{{position:absolute;border-radius:78px;padding:15px;background:{C['ink']};box-shadow:0 50px 100px rgba(48,35,44,.28)}}
.ph img{{display:block;border-radius:64px}}
.prod{{position:absolute;filter:drop-shadow(0 30px 34px rgba(48,35,44,.2))}}
.pt{{position:absolute;background:#fff;border-radius:999px;padding:14px 26px;font:700 28px Jak;box-shadow:0 10px 30px rgba(48,35,44,.12);white-space:nowrap}}
.pt i{{font-style:normal;color:{C['mute']};font-weight:500;margin-left:10px}}
.num{{font:800 34px Brico;color:{C['coral']}}}
"""

def ph(name, x, y, w=600, rot=0, z=2):
    h = w * 844 / 390
    return f'<div class="ph" style="left:{x}px;top:{y}px;width:{w+30}px;transform:rotate({rot}deg);z-index:{z}"><img src="out/screens/{name}.png" width="{w}" height="{h:.0f}"></div>'

def prod(k, x, y, h, rot=0, z=3):
    return f'<img class="prod" src="{cut(k)}" style="left:{x}px;top:{y}px;height:{h}px;transform:rotate({rot}deg);z-index:{z}">'

def pt(text, sub, x, y, z=6):
    return f'<div class="pt" style="left:{x}px;top:{y}px;z-index:{z}">{text}<i>{sub}</i></div>'

def board(n, h, inner, bg=None, fol_col=None):
    st = f"height:{h}px;" + (f"background:{bg};" if bg else "")
    fc = f' style="color:{fol_col}"' if fol_col else ""
    return f'<section class="board" style="{st}">{inner}<div class="fol"{fc}><span>Fancymee · Issue 01 · {n:02d}</span><span>Concept &amp; art direction: Purnananda Mishra</span></div></section>'

# 01 cover
def b01():
    return board(1, 2000, f'''
<img src="img/scene-cover.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(255,241,232,.94) 0%,rgba(255,241,232,.78) 34%,rgba(255,241,232,0) 52%)"></div>
<div style="position:absolute;left:150px;top:150px">{logo(110)}</div>
<div class="H" style="position:absolute;left:150px;top:560px;font-size:200px">Wear what<br>feels like<br><span class="co">you.</span></div>
<p class="txt" style="position:absolute;left:150px;top:1250px;width:1150px">Brand, product and interface design for a styling app that builds outfits from the clothes Indian women already own.</p>
<div style="position:absolute;left:150px;top:1500px;display:flex;gap:16px"><span class="chip" style="font-size:26px;padding:16px 28px">Self-initiated concept</span><span class="chip" style="font-size:26px;padding:16px 28px">Hand-painted characters</span><span class="chip" style="font-size:26px;padding:16px 28px">Real product photography</span></div>
{ph("S04-today", 2380, 300, 560, 4)}
<div style="position:absolute;left:2960px;top:1260px;display:flex;flex-direction:column;gap:22px;z-index:6">{"".join(f'<div style="width:170px;height:170px;border-radius:34px;background:#fff;padding:18px;box-shadow:0 20px 40px rgba(48,35,44,.18)"><img src="{cut(k)}" style="width:100%;height:100%;object-fit:contain"></div>' for k in ["trousers","tote","kolhapuri"])}</div>
{pt("Wide-leg trousers", "₹1,799", 2560, 1300)}''', fol_col=C['ink'])

# 02 problem
def b02():
    caps = [("Nothing to wear", "48 pieces in the wardrobe, and still the same three outfits every week."), ("Which one for tonight?", "Occasions in India change by the day: office, Christmas dinner, a sangeet on Saturday."), ("The bag of regret", "New clothes bought for one event, tags still on a month later.")]
    c = "".join(f'<div class="cap" style="width:860px"><b><span class="num">0{i+1}</span>&nbsp; {t}</b><span class="sm" style="font-size:30px">{d}</span></div>' for i, (t, d) in enumerate(caps))
    return board(2, 2200, f'''
<div class="kick" style="position:absolute;left:150px;top:150px">The everyday problem</div>
<div class="H2" style="position:absolute;left:150px;top:220px;width:2200px">A wardrobe full of clothes. Nothing to wear.</div>
<img src="img/scene-problems.jpg" style="position:absolute;left:150px;top:560px;width:2900px;height:1180px;object-fit:cover;border-radius:40px">
<div style="position:absolute;left:150px;top:1800px;right:150px;display:flex;justify-content:space-between">{c}</div>''')

# 03 identity
def b03():
    pal = [("Peach paper", C["paper"]), ("Editorial ink", C["ink"]), ("Cherry coral", C["coral"]), ("Powder pink", C["pink"]), ("Butter", C["butter"]), ("Soft lilac", C["lilac"])]
    sw = "".join(f'<div style="flex:1"><div style="height:{460 if i in (0,2) else 360}px;border-radius:40px;background:{c};border:2px solid {C["line"]}"></div><div style="font:800 36px Brico;margin-top:20px">{n}</div><div style="font:600 26px Jak;color:{C["mute"]}">{c.upper()}</div></div>' for i, (n, c) in enumerate(pal))
    icons = "".join(f'<div style="width:116px;height:116px;border-radius:50%;background:#fff;display:grid;place-items:center">{ic(i,54,C["ink"],1.8)}</div>' for i in ["spark", "hanger", "bag", "heart", "cam", "shuffle", "sun", "ruler", "drop", "tag"])
    return board(3, 2200, f'''
<div class="kick" style="position:absolute;left:150px;top:150px">The identity</div>
<div style="position:absolute;left:150px;top:240px;display:flex;align-items:center;gap:60px">{logo(300, word=False)}<span class="d" style="font:800 260px Brico;letter-spacing:-.06em">fancymee</span></div>
<p class="txt" style="position:absolute;left:150px;top:620px;width:1300px">An F that turns into a hanger hook, with a butter-yellow thread. Big, bouncy grotesque type replaces the luxury serif fashion apps usually reach for.</p>
<div style="position:absolute;left:1650px;top:620px;width:1400px;display:flex;gap:60px">
  <div><div class="lab" style="font-size:24px">Display · Bricolage Grotesque</div><div class="d" style="font:800 180px Brico;letter-spacing:-.05em;line-height:1">Aa</div></div>
  <div><div class="lab" style="font-size:24px">Interface · Plus Jakarta Sans</div><div style="font:600 180px Jak;line-height:1">Aa</div><div class="sm" style="font-size:28px">₹1,799 · 24° · Size M</div></div></div>
<div style="position:absolute;left:150px;right:150px;top:1060px;display:flex;gap:30px;align-items:flex-end">{sw}</div>
<div style="position:absolute;left:150px;top:1760px;display:flex;gap:24px">{icons}</div>''')

# 04 paint meets photography
def b04():
    pairs = [("look-saree", ["saree", "jhumkas", "juttis"]), ("look-kurta", ["kurta", "dupatta", "jeans"]), ("look-denim", ["white-shirt", "jeans", "sneakers"]), ("look-dress", ["dress", "cardigan", "crossbody"])]
    cols = ""
    for i, (lk, ks) in enumerate(pairs):
        x = 150 + i * 740
        cols += f'<img src="img/{lk}.png" style="position:absolute;left:{x}px;top:520px;height:1050px">'
        for j, k in enumerate(ks):
            cols += f'<div style="position:absolute;left:{x+330}px;top:{600+j*330}px;width:290px;height:290px;border-radius:36px;background:#fff;padding:26px;box-shadow:0 20px 40px rgba(48,35,44,.08)"><img src="{cut(k)}" style="width:100%;height:100%;object-fit:contain"></div>'
    return board(4, 2200, f'''
<div class="kick" style="position:absolute;left:150px;top:150px">Art direction</div>
<div class="H2" style="position:absolute;left:150px;top:220px;width:2400px">Paint for the feeling. Photographs for the facts.</div>
{cols}
<div style="position:absolute;left:150px;right:150px;top:1700px;display:grid;grid-template-columns:repeat(3,1fr);gap:80px">
  <div class="cap"><b>People are painted</b><span class="sm">Warm, hand-painted characters keep the app human and never pretend to be a fit model.</span></div>
  <div class="cap"><b>Products are photographed</b><span class="sm">Every garment is a true-colour studio photo with fabric, stitching and hardware visible.</span></div>
  <div class="cap"><b>Same piece, everywhere</b><span class="sm">The wine shirt you see painted is the exact shirt in your wardrobe and in the shop.</span></div>
</div>''')

# 05 getting to know your style
def b05():
    return board(5, 2100, f'''
<div style="position:absolute;left:0;top:0;width:1040px;height:100%;background:{C['pink']}"></div>
<div style="position:absolute;left:1040px;top:0;width:1060px;height:100%;background:{C['paper']}"></div>
<div style="position:absolute;left:2100px;top:0;right:0;height:100%;background:{C['lilac']}"></div>
<div class="kick" style="position:absolute;left:150px;top:150px;color:{C['ink']}">Onboarding</div>
<div class="H2" style="position:absolute;left:150px;top:220px;width:2600px;z-index:3">Getting to know your style, in two minutes.</div>
{ph("S01-welcome", 230, 600, 560, 0)}
{ph("S02-style-quiz", 1280, 600, 560, 0)}
{ph("S03-fit-preferences", 2340, 600, 560, 0)}
<div class="cap" style="position:absolute;left:230px;top:1880px;width:600px"><b>01 · A promise</b></div>
<div class="cap" style="position:absolute;left:1280px;top:1880px;width:600px"><b>02 · Real pieces, not mood boards</b></div>
<div class="cap" style="position:absolute;left:2340px;top:1880px;width:640px"><b>03 · Sizes, life and budget</b></div>''')

# 06 what should I wear today
def b06():
    return board(6, 1760, f'''
<div class="kick" style="position:absolute;left:150px;top:150px">Discovery</div>
<div class="H2" style="position:absolute;left:150px;top:220px;width:1300px">What should I wear today?</div>
<p class="txt" style="position:absolute;left:150px;top:560px;width:1150px">The day starts with one outfit built for Bengaluru's 24° afternoon, the office, and what is already in the wardrobe. Explore adds city and occasion collections; search knows what you own.</p>
<div style="position:absolute;left:150px;top:900px;display:flex;flex-direction:column;gap:30px;width:1100px">
  <div class="cap"><b>Weather-aware</b><span class="sm">Leather Kolhapuris swap for sneakers when Mumbai's monsoon arrives.</span></div>
  <div class="cap"><b>Occasion-aware</b><span class="sm">Office Thursday, Christmas dinner Friday, sangeet Saturday.</span></div>
  <div class="cap"><b>Wardrobe-first</b><span class="sm">Search shows "2 already yours" before anything new.</span></div>
</div>
{ph("S04-today", 1380, 300, 640, -3, 4)}
{ph("S05-explore", 2120, 380, 470, 2, 3)}
{ph("S06-search", 2660, 240, 430, -2, 5)}''')

# 07 outfit not product
def b07():
    tags = [("Linen shirt", "Owned · Kora Studio", 340, 420), ("Wide-leg trousers", "₹1,799 · Loom & Lane", 2250, 380), ("Woven jute tote", "Owned · Patang", 300, 1380), ("Kolhapuri flats", "Owned · Halfmoon", 2300, 1500)]
    return board(7, 2200, f'''
<div class="vert" style="left:80px;top:300px">An outfit, not just a product</div>
<div class="H2" style="position:absolute;left:150px;top:150px;width:3000px;text-align:center">An outfit, not just a product.</div>
{prod("shirt", 300, 520, 620, -6)}{prod("tote", 330, 1460, 480, 6)}{prod("trousers", 2260, 470, 900, 5)}{prod("kolhapuri", 2300, 1580, 330, -8)}
{"".join(pt(a, b, x, y) for a, b, x, y in tags)}
{ph("S07-outfit-detail", 1270, 420, 640, 0, 4)}
<div class="cap" style="position:absolute;left:1000px;top:1920px;width:1200px;text-align:center;z-index:6"><b>₹5,596 of clothes. You only need ₹1,799.</b></div>''', bg="#FDE7DA")

# 08 rediscover wardrobe
def b08():
    flat = [("white-shirt", 120, 160, 330, -10), ("jeans", 430, 90, 470, 4), ("kurta", 880, 120, 430, -6), ("dupatta", 200, 560, 330, 8), ("saree", 560, 600, 300, -4), ("cardigan", 900, 620, 300, 6), ("jhumkas", 1260, 380, 170, 0), ("sneakers", 1240, 640, 240, -6)]
    fl = "".join(f'<img class="prod" src="{cut(k)}" style="left:{x}px;top:{y}px;height:{h}px;transform:rotate({r}deg)">' for k, x, y, h, r in flat)
    return board(8, 2300, f'''
<div class="kick" style="position:absolute;left:150px;top:150px">My wardrobe</div>
<div class="H2" style="position:absolute;left:150px;top:220px;width:1500px">Rediscover what you already own.</div>
<div style="position:absolute;left:150px;top:560px;width:1500px;height:1000px;border-radius:50px;background:#F3DCCD">{fl}</div>
<p class="txt" style="position:absolute;left:150px;top:1640px;width:1450px">Snap a garment on the bed; the background is removed and it is tagged by type, colour, fabric and occasion. Cost per wear and a weekly planner turn a pile of clothes into a rotation.</p>
{ph("S09-wardrobe", 1760, 200, 500, 0, 3)}
{ph("S10-add-garment", 2380, 200, 500, 0, 3)}
{ph("S11-item-detail", 1760, 1300, 360, 0, 3)}
{ph("S12-planner", 2380, 1300, 360, 0, 3)}''')

# 09 styling table
def b09():
    def var(ks, title, price, x, bg):
        im = "".join(f'<img src="{cut(k)}" style="position:absolute;{p}">' for k, p in zip(ks, ["left:30px;top:40px;height:260px;transform:rotate(-5deg)", "left:260px;top:120px;height:380px;transform:rotate(4deg)", "left:20px;top:330px;height:200px", "left:300px;top:500px;height:120px"]))
        return f'<div style="position:absolute;left:{x}px;top:1420px;width:560px"><div style="position:relative;height:660px;border-radius:40px;background:{bg}">{im}</div><div class="cap" style="margin-top:20px"><b>{title}</b><span class="sm">{price}</span></div></div>'
    return board(9, 2420, f'''
<div class="kick" style="position:absolute;left:150px;top:150px">Signature feature</div>
<div class="H" style="position:absolute;left:150px;top:220px;width:1500px">The styling table.</div>
<p class="txt" style="position:absolute;left:150px;top:640px;width:1250px">Real product photos laid out like clothes on a bed. Drag a piece from the tray, swap one item, see what you own and what you would need to buy, all in under a minute.</p>
{ph("S13-style-me", 1600, 160, 600, -2, 3)}
{ph("S14-compare", 2340, 300, 520, 3, 3)}
{var(["shirt","trousers","tote","kolhapuri"], "A · Warm", "₹1,799 to buy · 3 owned", 150, '#fff')}
{var(["white-shirt","trousers","crossbody","sneakers"], "B · Crisp", "₹3,698 to buy · 2 owned", 770, C['lilac'])}
{var(["kurta","jeans","dupatta","kolhapuri"], "C · Kurta day", "₹0 · all owned", 1390, C['butter'])}''')

# 10 see yourself differently
def b10():
    return board(10, 2200, f'''
<img src="img/trio.jpg" style="position:absolute;left:0;top:0;width:1900px;height:1267px;object-fit:cover">
<div class="kick" style="position:absolute;left:150px;top:1340px">Illustrated try-on</div>
<div class="H2" style="position:absolute;left:150px;top:1410px;width:1700px">See yourself, honestly.</div>
<p class="txt" style="position:absolute;left:150px;top:1700px;width:1650px">Petite, curvy or tall: the outfit is painted on a figure close to yours to judge colour and proportion. No selfies are needed, and the app says plainly that a painting is not a fit prediction.</p>
{ph("S15-try-on-setup", 2010, 220, 520, 0, 3)}
{ph("S16-preview", 2560, 520, 520, 0, 4)}''', bg=C['paper'])

# 11 shop only what you need
def b11():
    items = [("shirt", True), ("trousers", False), ("tote", True), ("kolhapuri", True)]
    row = "".join(f'<div style="text-align:center"><div style="width:300px;height:300px;border-radius:40px;background:#fff;padding:26px;{"" if o else "outline:6px solid "+C["coral"]+";outline-offset:-6px"}"><img src="{cut(k)}" style="width:100%;height:100%;object-fit:contain"></div><div style="font:700 30px Jak;margin-top:16px">{"Owned" if o else "₹1,799 to buy"}</div></div>' for k, o in items)
    return board(11, 2200, f'''
<div class="kick" style="position:absolute;left:150px;top:150px">Shopping</div>
<div class="H2" style="position:absolute;left:150px;top:220px;width:1500px">Shop only what you need.</div>
<div style="position:absolute;left:150px;top:600px;display:flex;gap:36px">{row}</div>
<div style="position:absolute;left:150px;top:1060px;width:1420px" class="rule"></div>
<div style="position:absolute;left:150px;top:1110px;display:flex;gap:120px">
  <div><div class="sm">Full outfit, new</div><div class="d" style="font:800 120px Brico;color:{C['mute']};text-decoration:line-through">₹5,596</div></div>
  <div><div class="sm">What you actually need</div><div class="d co" style="font:800 120px Brico">₹1,799</div></div></div>
<p class="txt" style="position:absolute;left:150px;top:1420px;width:1400px">Cheaper alternatives sit next to every missing piece. Checkout happens on the retailer's own site, and the commission disclosure is written in plain words.</p>
{ph("S17-shop-the-look", 1700, 240, 440, -2, 3)}
{ph("S18-product", 2220, 160, 440, 0, 4)}
{ph("S19-shopping-list", 2700, 300, 400, 3, 3)}''', bg="#FFF6F0")

# 12 every interaction
def b12():
    return board(12, 2300, f'''
<div class="kick" style="position:absolute;left:150px;top:150px">Flow &amp; states</div>
<div class="H2" style="position:absolute;left:150px;top:220px;width:2600px">From “what do I wear?” to “done” in four taps.</div>
{ph("S04-today", 150, 560, 380)}{ph("S07-outfit-detail", 900, 560, 380)}{ph("S13-style-me", 1650, 560, 380)}{ph("S17-shop-the-look", 2400, 560, 380)}
{"".join(f'<div style="position:absolute;left:{580+i*750}px;top:930px;font:800 80px Brico;color:{C["coral"]}">→</div>' for i in range(3))}
<div style="position:absolute;left:150px;right:150px;top:1460px" class="rule"></div>
<div class="kick" style="position:absolute;left:150px;top:1510px;color:{C['ink']}">And when things are not perfect</div>
<div style="position:absolute;left:150px;top:1590px;display:flex;gap:60px">
  {''.join(f'<div style="width:660px;display:flex;gap:26px;align-items:flex-start"><img src="out/screens/{s}.png" style="width:250px;border-radius:30px;box-shadow:0 20px 40px rgba(48,35,44,.15)"><div class="cap" style="font-size:26px"><b style="font-size:34px">{t}</b><span class="sm" style="font-size:26px">{d}</span></div></div>' for s, t, d in [("S21-empty-wardrobe","Empty wardrobe","A clear first step instead of a blank grid."),("S22-upload-failed","Upload failed","Says why, and that the photo was not kept."),("S23-unavailable","Sold out","Suggests something you already own."),("S24-loading","Styling","Shows progress, not a spinner.")][:4])}
</div>''')

# 13 real world mockups
def b13():
    return board(13, 2100, f'''
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 60% 50%,#FFE3D3 0%,#F6CDBB 70%)"></div>
<div class="H" style="position:absolute;left:150px;top:150px;width:1200px;z-index:3">Made for the morning rush.</div>
<p class="txt" style="position:absolute;left:150px;top:720px;width:1000px;z-index:3">One outfit, already planned, built from what is in the cupboard. Ten seconds, then out of the door.</p>
<img src="img/meera.png" style="position:absolute;left:220px;top:1000px;height:1080px;z-index:2">
{ph("S04-today", 1300, 260, 600, -8, 4)}
{ph("S13-style-me", 2050, 340, 600, 6, 3)}
{prod("tote", 1150, 1360, 520, -10, 6)}{prod("jhumkas", 2700, 1500, 300, 8, 6)}{prod("kolhapuri", 1950, 1640, 300, 4, 6)}
<div style="position:absolute;left:2460px;top:160px;width:330px;height:210px;background:#fff;border-radius:24px;transform:rotate(8deg);box-shadow:0 20px 40px rgba(48,35,44,.15);padding:28px;z-index:5"><div style="font:800 34px Brico">fancymee</div><div style="font:600 24px Jak;color:{C['mute']};margin-top:6px">Wide-leg trousers · M</div><div style="font:800 40px Brico;color:{C['coral']};margin-top:16px">₹1,799</div></div>''')

# 14 closing
def b14():
    return board(14, 2100, f'''
<img src="img/lookbook.jpg" style="position:absolute;right:0;top:0;width:1900px;height:1267px;object-fit:cover">
<div style="position:absolute;left:150px;top:150px">{logo(110)}</div>
<div class="H" style="position:absolute;left:150px;top:450px;width:1200px">Made for everyday style.</div>
<p class="txt" style="position:absolute;left:150px;top:1060px;width:1100px">A styling companion that helps people wear more of what they own, and buy less but better.</p>
<div style="position:absolute;left:150px;top:1440px;right:150px;display:grid;grid-template-columns:repeat(4,1fr);gap:60px">
  <div class="cap"><b>24 screens</b><span class="sm">Onboarding, discovery, wardrobe, styling table, try-on, shopping, states.</span></div>
  <div class="cap"><b>16 products</b><span class="sm">Studio product photography of fictional pieces from six fictional brands.</span></div>
  <div class="cap"><b>Concept only</b><span class="sm">Fancymee, its brands, people and prices are fictional. Nothing is sold.</span></div>
  <div class="cap"><b>Type</b><span class="sm">Bricolage Grotesque and Plus Jakarta Sans (SIL Open Font License).</span></div>
</div>
<div style="position:absolute;left:150px;top:1830px;font:800 56px Brico">Concept &amp; art direction: Purnananda Mishra</div>''')

BOARDS = [("01-cover", b01), ("02-the-problem", b02), ("03-identity", b03), ("04-paint-meets-photography", b04), ("05-onboarding", b05),
          ("06-what-to-wear-today", b06), ("07-outfit-not-product", b07), ("08-wardrobe", b08), ("09-styling-table", b09), ("10-try-on", b10),
          ("11-shop-what-you-need", b11), ("12-flow-and-states", b12), ("13-morning-rush", b13), ("14-credits", b14)]
