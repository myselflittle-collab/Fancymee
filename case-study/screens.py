"""Fancymee app screens (390 x 844)."""
from ui import *
from data import *

def hdr(title, sub=None, left=None, right=""):
    l = f'<div class="ib">{ic(left,20)}</div>' if left else ""
    s = f'<div class="sub">{sub}</div>' if sub else ""
    return f'<div class="top"><div style="display:flex;gap:12px;align-items:center">{l}<div><h1>{title}</h1>{s}</div></div><div style="display:flex;gap:8px">{right}</div></div>'

def thumb(k, s=72, r=16, bg="#fff", pad=6, tag=None):
    t = ""
    if tag == "own": t = f'<span class="tag own" style="position:absolute;left:5px;bottom:5px;font-size:9px;padding:2px 6px">Owned</span>'
    if tag == "buy": t = f'<span class="tag buy" style="position:absolute;left:5px;bottom:5px;font-size:9px;padding:2px 6px">{inr(P[k][2])}</span>'
    return f'<div style="position:relative;width:{s}px;height:{s}px;border-radius:{r}px;background:{bg};flex:none;padding:{pad}px"><img src="{cut(k)}" style="width:100%;height:100%;object-fit:contain">{t}</div>'

def pcard(k, w=163, h=190, heart=False, own=None):
    n, b, pr, o, col, fab = P[k]
    own = o if own is None else own
    badge = f'<span class="tag own" style="position:absolute;left:10px;top:10px">In your wardrobe</span>' if own else ""
    hrt = f'<span style="position:absolute;right:10px;top:10px;width:30px;height:30px;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:0 1px 4px rgba(48,35,44,.12)">{ic("heart",16,C["coral"],2,C["coral"] if heart else "none")}</span>'
    return f'''<div style="width:{w}px"><div style="position:relative;height:{h}px;border-radius:20px;background:#fff;padding:14px"><img src="{cut(k)}" style="width:100%;height:100%;object-fit:contain">{badge}{hrt}</div>
    <div style="font:600 13px Jak;margin-top:8px;line-height:1.25">{n}</div><div class="row" style="margin-top:3px"><span class="mu" style="font-size:11.5px">{b}</span><span class="price">{inr(pr)}</span></div></div>'''

# 01 welcome
def s01():
    return screen(f'''
<div style="position:absolute;inset:0" class="paint"></div>
<div style="position:absolute;right:-30px;top:120px;width:300px;height:450px"><img src="img/meera.png" style="width:100%;height:100%;object-fit:contain;object-position:bottom"></div>
<div style="position:absolute;left:24px;top:150px;display:flex;flex-direction:column;gap:12px;z-index:2">
  {thumb("trousers",84,22,"#fff",8)}{thumb("tote",76,22,"#fff",8)}{thumb("kolhapuri",70,22,"#fff",8)}
</div>
<div style="position:relative;z-index:3;padding:10px 24px 0">{logo(34)}</div>
<div style="position:relative;z-index:3;margin-top:auto;padding:0 24px 40px;background:linear-gradient(180deg,rgba(255,241,232,0) 0%,{C['paper']} 22%)">
  <div style="height:40px"></div>
  <h1 class="d" style="font-size:44px;line-height:.98;font-weight:800;letter-spacing:-.04em">Wear what<br>feels like <span class="co">you.</span></h1>
  <p class="mu" style="font-size:14.5px;line-height:1.5;margin-top:12px">Outfit ideas from clothes you already own, for Indian weather, occasions and budgets.</p>
  <div class="btn" style="margin-top:22px">Find my style · 2 min</div>
  <div style="text-align:center;font:600 13.5px Jak;margin-top:14px">I already have an account</div>
</div>''')

# 02 style quiz
def s02():
    opts = [("kurta", True), ("white-shirt", True), ("dress", False), ("coord", True), ("saree", False), ("jeans", True)]
    def tile(k, on):
        chk = f'<span style="position:absolute;right:8px;top:8px;width:24px;height:24px;border-radius:50%;background:{C["coral"]};display:grid;place-items:center">{ic("check",14,"#fff",3)}</span>' if on else ""
        ring = f"outline:3px solid {C['coral']};outline-offset:-3px" if on else ""
        return f'<div style="position:relative;height:150px;border-radius:20px;background:#fff;padding:12px;{ring}"><img src="{cut(k)}" style="width:100%;height:100%;object-fit:contain">{chk}</div>'
    tiles = "".join(tile(k, on) for k, on in opts)
    return screen(f'''{hdr("Your style", "Question 1 of 5", "back", '<span class="mu" style="font:600 13px Jak;align-self:center">Skip</span>')}
<div class="body">
  <div style="display:flex;gap:6px">{''.join(f'<i style="flex:1;height:5px;border-radius:3px;background:{C["coral"] if i==0 else C["line"]}"></i>' for i in range(5))}</div>
  <h2 class="d" style="font-size:28px;line-height:1.05;font-weight:700">Tap the pieces you would actually wear.</h2>
  <p class="mu" style="font-size:13px;margin-top:-6px">Pick as many as you like. We learn from real clothes, not mood boards.</p>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">{tiles}</div>
  <div class="btn k" style="margin-top:auto;margin-bottom:34px">Next · 4 picked</div>
</div>''')

# 03 fit & preferences
def s03():
    def chips(xs, on): return "".join(f'<span class="chip {"on" if x in on else ""}">{x}</span>' for x in xs)
    return screen(f'''{hdr("Fit & life", "Question 4 of 5", "back")}
<div class="body" style="gap:16px">
  <div style="display:flex;gap:6px">{''.join(f'<i style="flex:1;height:5px;border-radius:3px;background:{C["coral"] if i<4 else C["line"]}"></i>' for i in range(5))}</div>
  <div class="card"><div class="lab">Usual sizes</div>
    <div class="row" style="margin-top:12px"><span style="font-size:13.5px">Tops</span><div style="display:flex;gap:6px">{chips(["XS","S","M","L","XL"],["M"])}</div></div>
    <div class="row" style="margin-top:10px"><span style="font-size:13.5px">Waist</span><div style="display:flex;gap:6px">{chips(["26","28","30","32"],["28"])}</div></div>
    <div class="row" style="margin-top:10px"><span style="font-size:13.5px">Feet (UK)</span><div style="display:flex;gap:6px">{chips(["4","5","6","7"],["5"])}</div></div></div>
  <div><div class="lab" style="margin-bottom:10px">I dress for</div><div style="display:flex;flex-wrap:wrap;gap:8px">{chips(["Office","College","Weddings","Festivals","Dates","Travel","Gym"],["Office","Weddings","Festivals","Travel"])}</div></div>
  <div class="card"><div class="row"><span class="lab">Comfortable spend per piece</span><b style="font:700 14px Jak">₹800 – ₹2,500</b></div>
    <div style="position:relative;height:30px;margin-top:8px"><i style="position:absolute;left:0;right:0;top:13px;height:4px;border-radius:2px;background:{C['line']}"></i><i style="position:absolute;left:12%;right:42%;top:13px;height:4px;background:{C['coral']}"></i><b style="position:absolute;left:12%;top:4px;width:22px;height:22px;margin-left:-11px;border-radius:50%;background:#fff;border:3px solid {C['coral']}"></b><b style="position:absolute;left:58%;top:4px;width:22px;height:22px;margin-left:-11px;border-radius:50%;background:#fff;border:3px solid {C['coral']}"></b></div></div>
  <div class="card row"><span style="display:flex;gap:10px;align-items:center">{ic('sun',20,C['coral'])}<span style="font-size:13.5px">Weather from <b>Bengaluru</b></span></span><span class="co" style="font:600 13px Jak">Change</span></div>
  <div class="btn k" style="margin-top:auto;margin-bottom:34px">Next</div>
</div>''')

# 04 today
def s04():
    L = LOOKS["commute"]
    items = "".join(thumb(k, 54, 14, "#fff", 5, "own" if P[k][3] else "buy") for k in L["items"])
    return screen(f'''{hdr("Hi, Meera", "Thursday 24 Dec · Bengaluru", None, f'<div class="ib">{ic("bell",20)}<i class="dot"></i></div>')}
<div class="body" style="gap:10px">
  <div class="seg"><span class="on">My wardrobe</span><span>+1 piece</span><span>Explore new</span></div>
  <div style="position:relative;height:300px;border-radius:28px;overflow:hidden" class="paint">
    <img src="img/meera.png" style="position:absolute;right:-6px;bottom:-6px;height:312px">
    <div style="position:absolute;left:16px;top:16px;width:190px"><div class="lab" style="color:{C['coral']}">Today's outfit</div><div class="d" style="font:700 25px/1.02 Brico;margin-top:5px">{L['name']}</div>
      <div style="display:flex;flex-direction:column;gap:4px;margin-top:9px;font:600 11.5px Jak">
        <span>{ic('sun',13,C['coral'])} Linen for 24° and sun</span><span>{ic('cal',13,C['coral'])} Office · client review</span><span>{ic('hanger',13,C['coral'])} 3 of 4 already yours</span></div></div>
    <div style="position:absolute;left:14px;bottom:14px;display:grid;grid-template-columns:54px 54px;gap:7px">{items}</div>
  </div>
  <div class="row" style="gap:8px"><div class="btn" style="flex:1;height:46px;font-size:14px">Wear this</div><div class="btn w" style="flex:1;height:46px;font-size:14px">Change occasion</div></div>
  <div class="card row" style="padding:10px 12px;gap:10px">
    <div style="display:flex">{thumb('kurta',48,12,C['paper'],4)}{thumb('dupatta',48,12,C['paper'],4)}</div>
    <div style="flex:1"><div style="font:700 13px Jak">Not worn in 34 days</div><div class="mu" style="font-size:11.5px">Sage kurta + block-print dupatta</div></div>
    <span class="tag own" style="font-size:11px">₹0 to wear</span></div>
</div>''', "Today")

# 05 explore
def s05():
    col = [("Office in Bengaluru", "Breathable layers for 24°", ["shirt", "trousers", "kolhapuri"], C["pink"]), ("Delhi winter", "Warm without bulk", ["cardigan", "jeans", "sneakers"], C["lilac"]),
           ("Mumbai monsoon", "Quick-dry, no-slip", ["coord", "kolhapuri", "tote"], C["sage"]), ("Sangeet & weddings", "Rent, re-wear or buy", ["saree", "jhumkas", "juttis"], C["butter"])]
    tiles = "".join(f'''<div style="background:{bg};border-radius:24px;padding:14px;height:196px;position:relative;overflow:hidden"><div style="font:700 16px/1.05 Brico;width:120px">{t}</div><div style="font:500 11px Jak;margin-top:4px;opacity:.75">{s}</div>
      <img src="{cut(ks[0])}" style="position:absolute;right:-8px;bottom:8px;height:110px;transform:rotate(-6deg)"><img src="{cut(ks[1])}" style="position:absolute;left:10px;bottom:10px;height:72px;transform:rotate(5deg)"><img src="{cut(ks[2])}" style="position:absolute;left:66px;bottom:6px;height:52px"></div>''' for t, s, ks, bg in col)
    return screen(f'''{hdr("Explore", None, None, f'<div class="ib">{ic("search",20)}</div>')}
<div class="body">
  <div style="display:flex;gap:8px;overflow:hidden"><span class="chip on">For you</span><span class="chip">Office</span><span class="chip">Festive</span><span class="chip">Weekend</span><span class="chip">Travel</span></div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">{tiles}</div>
  <div class="note y">{ic('drop',20)}<span><b>Monsoon tip.</b> Your tan Kolhapuris are leather. For rain days we suggest your white sneakers instead.</span></div>
</div>''', "Explore")

# 06 search results
def s06():
    ks = ["shirt", "white-shirt", "kurta", "coord"]
    grid = "".join(pcard(k, 165, 170, k == "shirt") for k in ks)
    return screen(f'''{hdr("Search", None, "back")}
<div class="body" style="gap:12px">
  <div style="height:48px;border-radius:999px;background:#fff;display:flex;align-items:center;gap:10px;padding:0 16px;font-size:14.5px">{ic('search',19,C['mute'])}<span>linen shirt</span><span style="margin-left:auto">{ic('x',17,C['mute'])}</span></div>
  <div style="display:flex;gap:8px;overflow:hidden"><span class="chip on">{ic('filter',14,'#fff')} Filters 3</span><span class="chip c">Under ₹2,000</span><span class="chip">Size M</span><span class="chip">Breathable</span></div>
  <div class="row"><span class="mu" style="font-size:12.5px">128 pieces · 2 already yours</span><span style="font:600 12.5px Jak">Best match {ic('chev',12)}</span></div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px 10px">{grid}</div>
</div>''', "Explore")

# 07 outfit detail
def s07():
    L = LOOKS["commute"]; tot = look_total("commute"); buy = sum(P[k][2] for k in look_to_buy("commute"))
    rows = "".join(f'''<div class="li">{thumb(k,56,14,C['paper'],6)}<div style="flex:1"><div style="font:600 13.5px Jak">{P[k][0]}</div><div class="mu" style="font-size:11.5px">{P[k][1]} · {P[k][4]}</div></div>
      {'<span class="tag own">Owned</span>' if P[k][3] else f'<span class="price">{inr(P[k][2])}</span>'}</div>''' for k in L["items"])
    return screen(f'''
<div style="position:relative;height:330px;flex:none" class="paint"><img src="img/meera.png" style="position:absolute;left:50%;transform:translateX(-50%);bottom:-8px;height:310px">
  <div style="position:absolute;left:20px;top:0;display:flex;gap:8px"><div class="ib">{ic('back',20)}</div></div><div style="position:absolute;right:20px;top:0;display:flex;gap:8px"><div class="ib">{ic('heart',19,C['coral'],2,C['coral'])}</div></div></div>
<div style="flex:1;background:#fff;border-radius:28px 28px 0 0;margin-top:-20px;position:relative;padding:20px 20px 0;display:flex;flex-direction:column">
  <div class="row"><div><div class="lab">{L['occ']} · {L['weather']}</div><div class="d" style="font:700 26px Brico;margin-top:4px">{L['name']}</div></div></div>
  <p class="mu" style="font-size:12.5px;line-height:1.45;margin-top:6px">Linen breathes on a warm commute; the cream trousers lift the wine shirt you already own.</p>
  <div style="margin-top:6px">{rows}</div>
  <div class="row" style="margin-top:auto;margin-bottom:34px;gap:10px"><div><div class="mu" style="font-size:11px">You only need</div><div style="font:800 20px Brico">{inr(buy)} <s class="mu" style="font:500 12px Jak">{inr(tot)} new</s></div></div><div class="btn" style="flex:1">Shop missing piece</div></div>
</div>''')

# 08 saved looks
def s08():
    def board(ks, title, bg):
        imgs = "".join(f'<img src="{cut(k)}" style="position:absolute;{pos}">' for k, pos in zip(ks, ["left:10px;top:12px;height:88px", "right:8px;top:20px;height:96px", "left:22px;bottom:30px;height:52px", "right:22px;bottom:30px;height:48px"]))
        return f'<div><div style="position:relative;height:200px;border-radius:22px;background:{bg}">{imgs}</div><div style="font:600 13px Jak;margin-top:7px">{title}</div><div class="mu" style="font-size:11.5px">{len(ks)} pieces</div></div>'
    return screen(f'''{hdr("Saved looks", "12 looks · 3 boards")}
<div class="body">
  <div class="seg"><span class="on">Looks</span><span>Pieces</span><span>Boards</span></div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px 10px">
    {board(LOOKS['commute']['items'], 'The Softer Commute', '#fff')}
    {board(LOOKS['christmas']['items'], 'Christmas dinner, easy', C['pink'])}
    {board(LOOKS['sangeet']['items']+['dupatta'], 'Sangeet, Saturday', C['butter'])}
    {board(LOOKS['kurta']['items'], 'Kurta Tuesday', C['lilac'])}
  </div>
</div>''', "Me")

# 09 wardrobe
def s09():
    own = [k for k in P if P[k][3]]
    grid = "".join(f'<div style="height:104px;border-radius:18px;background:#fff;padding:10px;position:relative"><img src="{cut(k)}" style="width:100%;height:100%;object-fit:contain"></div>' for k in own[:12])
    return screen(f'''{hdr("My wardrobe", "48 pieces · 11 worn this month", None, f'<div class="ib" style="background:{C["coral"]}">{ic("plus",20,"#fff",2.4)}</div>')}
<div class="body" style="gap:12px">
  <div style="display:flex;gap:8px;overflow:hidden"><span class="chip on">All 48</span><span class="chip">Tops 14</span><span class="chip">Bottoms 9</span><span class="chip">Ethnic 11</span><span class="chip">Shoes 7</span></div>
  <div class="card row" style="padding:12px 14px;background:{C['butter']}"><span style="font:600 13px Jak">7 pieces you haven't worn in 60 days</span><span style="font:700 12.5px Jak">Style them {ic('chev',12)}</span></div>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:9px">{grid}</div>
</div>''', "Wardrobe")

# 10 add a garment
def s10():
    return screen(f'''
<div style="position:absolute;inset:0;background:#2b2226"></div>
<div style="position:relative;display:flex;justify-content:space-between;padding:4px 20px"><div class="ib" style="background:rgba(255,255,255,.14)">{ic('x',20,'#fff')}</div><span style="color:#fff;font:700 15px Jak;align-self:center">Add to wardrobe</span><div class="ib" style="background:rgba(255,255,255,.14)">{ic('sun',19,'#fff')}</div></div>
<div style="position:relative;margin:14px 24px 0;height:420px;border-radius:26px;background:#EFE6DF;overflow:hidden">
  <img src="{img('kurta')}" style="width:100%;height:100%;object-fit:cover;transform:scale(1.05)">
  {''.join(f'<i style="position:absolute;{p};width:34px;height:34px;border:4px solid #fff;{b}"></i>' for p, b in [("left:18px;top:18px","border-right:0;border-bottom:0;border-radius:10px 0 0 0"),("right:18px;top:18px","border-left:0;border-bottom:0;border-radius:0 10px 0 0"),("left:18px;bottom:18px","border-right:0;border-top:0;border-radius:0 0 0 10px"),("right:18px;bottom:18px","border-left:0;border-top:0;border-radius:0 0 10px 0")])}
  <span class="chip" style="position:absolute;left:50%;transform:translateX(-50%);bottom:24px">{ic('check',14,C['coral'],2.6)} Garment found · background removed</span>
</div>
<div style="position:relative;margin:16px 20px 0;background:#fff;border-radius:24px;padding:14px">
  <div class="lab">We think it's</div>
  <div style="display:flex;flex-wrap:wrap;gap:7px;margin-top:10px"><span class="chip on">Kurta</span><span class="chip" style="background:{C['sage']};border-color:{C['sage']}">Sage green</span><span class="chip">Cotton</span><span class="chip">Straight fit</span><span class="chip">Office · Festive</span></div>
  <div class="btn" style="margin-top:14px;height:48px">Save to wardrobe</div>
</div>''', dark=True)

# 11 wardrobe item detail
def s11():
    pairs = "".join(thumb(k, 70, 18, C['paper'], 8) for k in ["dupatta", "jeans", "kolhapuri", "jhumkas"])
    return screen(f'''{hdr("", None, "back", f'<div class="ib">{ic("heart",19)}</div>')}
<div style="margin:-6px 20px 0;height:300px;border-radius:28px;background:#fff;padding:20px;flex:none"><img src="{cut('kurta')}" style="width:100%;height:100%;object-fit:contain"></div>
<div class="body" style="margin-top:14px;gap:12px">
  <div><div class="lab">{P['kurta'][1]} · {P['kurta'][5]}</div><div class="d" style="font:700 24px Brico;margin-top:3px">{P['kurta'][0]}</div></div>
  <div class="row" style="gap:8px">
    <div class="card" style="flex:1;padding:12px"><div class="mu" style="font-size:11px">Worn</div><div style="font:800 20px Brico">6×</div></div>
    <div class="card" style="flex:1;padding:12px"><div class="mu" style="font-size:11px">Last worn</div><div style="font:800 20px Brico">15 Dec</div></div>
    <div class="card" style="flex:1;padding:12px"><div class="mu" style="font-size:11px">Cost / wear</div><div style="font:800 20px Brico">₹275</div></div>
  </div>
  <div class="row"><b style="font:700 15px Brico">Pairs with 9 things you own</b><span class="co" style="font:600 12.5px Jak">See all</span></div>
  <div style="display:flex;gap:9px">{pairs}</div>
  <div class="note" style="background:#fff">{ic('drop',18,C['coral'])}<span>Cold hand-wash. Dry in shade so the sage colour stays soft.</span></div>
</div>''', "Wardrobe")

# 12 weekly planner
def s12():
    plan = [("Mon 21", "kurta", "Office", "23°", True), ("Tue 22", "weekend", "WFH", "24°", True), ("Wed 23", "commute", "Office", "24°", True),
            ("Thu 24", "commute", "Office", "24°", False), ("Fri 25", "christmas", "Christmas dinner", "17°", False), ("Sat 26", "sangeet", "Sangeet", "19°", False)]
    rows = "".join(f'''<div class="row" style="background:{"#fff" if not d.startswith("Thu") else C['ink']};color:{C['ink'] if not d.startswith("Thu") else "#fff"};border-radius:20px;padding:10px 12px;{"opacity:.55" if done else ""}">
      <div style="width:58px"><div style="font:800 15px Brico">{d}</div><div style="font:500 11px Jak;opacity:.7">{w}</div></div>
      <div style="flex:1"><div style="font:600 13px Jak">{LOOKS[k]['name']}</div><div style="font:500 11px Jak;opacity:.7">{o}</div></div>
      <div style="display:flex">{"".join(f'<div style="width:34px;height:34px;border-radius:10px;background:{C["paper"]};margin-left:-6px;padding:3px;border:2px solid {"#fff" if not d.startswith("Thu") else C["ink"]}"><img src="{cut(i)}" style="width:100%;height:100%;object-fit:contain"></div>' for i in LOOKS[k]['items'][:3])}</div></div>''' for d, k, o, w, done in plan)
    return screen(f'''{hdr("This week", "21 – 27 Dec", None, f'<div class="ib">{ic("cal",20)}</div>')}
<div class="body" style="gap:9px">
  {rows}
  <div class="note p">{ic('info',18)}<span>The wine shirt appears twice this week. Swap Wednesday's for the white poplin?</span></div>
</div>''', "Today")

# 13 style me canvas (signature)
def s13():
    slots = [("shirt", "left:30px;top:20px;width:170px;height:170px;transform:rotate(-4deg)"), ("trousers", "left:150px;top:150px;width:170px;height:230px;transform:rotate(3deg)"),
             ("tote", "left:18px;top:220px;width:130px;height:140px;transform:rotate(-8deg)"), ("kolhapuri", "left:210px;top:370px;width:120px;height:90px;transform:rotate(6deg)")]
    pieces = "".join(f'<div style="position:absolute;{pos}"><img src="{cut(k)}" style="width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 10px 14px rgba(48,35,44,.18))"></div>' for k, pos in slots)
    tray = "".join(thumb(k, 58, 16, "#fff", 6) for k in ["white-shirt", "kurta", "jeans", "sneakers", "crossbody"])
    return screen(f'''{hdr("Style me", "The styling table", None, f'<div class="ib">{ic("shuffle",19)}</div><div class="ib">{ic("heart",19)}</div>')}
<div style="margin:0 20px;height:476px;border-radius:30px;background:#FBE3D6;position:relative;overflow:hidden;flex:none;background-image:radial-gradient(#e9c9b8 1.2px,transparent 1.2px);background-size:18px 18px">
  {pieces}
  <div style="position:absolute;left:146px;top:136px;width:48px;height:48px;border-radius:50%;background:{C['ink']};display:grid;place-items:center">{ic('swap',20,'#fff')}</div>
  <span class="chip" style="position:absolute;right:12px;top:12px;padding:6px 10px">{ic('sun',13,C['coral'])} Works for 24°</span>
  <span class="chip c" style="position:absolute;left:12px;bottom:12px;padding:7px 11px">3 of 4 owned · ₹1,799 to complete</span><span class="chip" style="position:absolute;right:12px;bottom:12px;padding:7px 11px">{ic("back",13)} Undo</span>
</div>
<div style="padding:12px 20px 0"><div class="row"><span class="lab">Swap a piece · tops you own</span><span class="mu" style="font-size:11.5px">Drag onto table</span></div>
<div style="display:flex;gap:9px;margin-top:9px">{tray}</div></div>''', "Style me")

# 14 swap & compare
def s14():
    A = ["shirt", "trousers", "tote", "kolhapuri"]; B = ["white-shirt", "trousers", "crossbody", "sneakers"]
    def colm(ks, title, price, on):
        return f'''<div style="flex:1;background:#fff;border-radius:24px;padding:12px;{"outline:3px solid "+C['coral']+";outline-offset:-3px" if on else ""}"><div class="lab" style="color:{C['coral'] if on else C['mute']}">{title}</div>
        {"".join(f'<div style="height:96px;margin-top:8px;border-radius:14px;background:{C["paper"]};padding:8px"><img src="{cut(k)}" style="width:100%;height:100%;object-fit:contain"></div>' for k in ks)}
        <div style="font:800 17px Brico;margin-top:10px">{price}</div><div class="mu" style="font-size:11px">to spend</div></div>'''
    return screen(f'''{hdr("Compare", "Two takes on Thursday", "back")}
<div class="body" style="gap:12px">
  <div style="display:flex;gap:10px">{colm(A,'A · Warm','₹1,799',True)}{colm(B,'B · Crisp','₹3,698',False)}</div>
  <div class="note y">{ic('info',18)}<span>A uses 3 pieces you own. B needs the crossbody bag (₹1,899) and the trousers.</span></div>
  <div class="btn" style="margin-top:auto;margin-bottom:34px">Wear A on Thursday</div>
</div>''')

# 15 try-on setup
def s15():
    bodies = [("img/meera.png", "A", False), ("img/try-1.png", "B", False), ("img/try-2.png", "C", True), ("img/try-3.png", "D", False)]
    b = "".join(f'<div style="flex:1;border-radius:20px;background:#fff;height:186px;padding:8px 2px 0;text-align:center;{"outline:2px solid "+C["coral"]+";outline-offset:-2px" if on else ""}"><img src="{p}" style="height:146px;object-fit:contain"><div style="font:700 12px Jak;margin-top:4px;display:flex;justify-content:center;gap:4px;align-items:center">{ic("check",12,C["coral"],3) if on else ""}{n}</div></div>' for p, n, on in bodies)
    tones = "".join(f'<i style="width:34px;height:34px;border-radius:50%;background:{t};{"outline:2px solid "+C["coral"]+";outline-offset:2px" if k==3 else ""}"></i>' for k, t in enumerate(["#F3D2B8", "#E2B48F", "#CF9A72", "#B47A52", "#8E5A3B", "#5E3B27"]))
    return screen(f'''{hdr("Try it on", "Illustrated preview", "back")}
<div class="body" style="gap:12px">
  <p style="font-size:13px;line-height:1.45">Pick the silhouette closest to yours. Shape, height and skin tone are set separately.</p>
  <div style="display:flex;gap:7px">{b}</div>
  <div class="card"><div class="lab">Skin tone</div><div style="display:flex;justify-content:space-between;margin-top:10px">{tones}</div>
    <div class="row" style="margin-top:12px"><span style="font-size:13px">Height</span><b style="font:700 13.5px Jak">5′ 4″ · 163 cm</b></div>
    <div class="row" style="margin-top:10px"><span style="font-size:13px">Fit I like</span><div class="seg" style="background:{C['paper']};width:180px"><span>Close</span><span class="on">Relaxed</span></div></div></div>
  <div style="margin-top:auto;font:600 12px Jak;color:{C['mute']};display:flex;gap:6px">{ic('info',14)} Illustrated style preview, not a fit prediction. No photos of you.</div>
  <div class="btn" style="margin-bottom:34px">Show my preview</div>
</div>''')

# 16 illustrated preview
def s16():
    return screen(f'''{hdr("Preview", "The Softer Commute · curvy figure", "back")}
<div style="margin:0 20px;height:450px;border-radius:30px;position:relative;overflow:hidden;flex:none" class="paint">
  <img src="img/try-2.png" style="position:absolute;left:50%;transform:translateX(-50%);bottom:0;height:430px">
  <span class="chip" style="position:absolute;left:12px;top:12px;padding:6px 10px">Illustration · not a fit prediction</span>
  <div style="position:absolute;right:12px;top:60px;display:flex;flex-direction:column;gap:8px">{thumb('shirt',52,14,'#fff',5)}{thumb('trousers',52,14,'#fff',5)}{thumb('kolhapuri',52,14,'#fff',5)}</div>
</div>
<div class="body" style="margin-top:14px;gap:10px">
  <div class="card" style="padding:12px 14px"><div class="row"><span style="font-size:13px">Trousers size guide</span><b style="font:700 13px Jak">Waist 28 → size M</b></div><div class="mu" style="font-size:11.5px;margin-top:4px">Loom &amp; Lane runs small: 64% of buyers sized up.</div></div>
  <div class="row" style="gap:8px"><div class="btn w" style="flex:1;height:46px;font-size:14px">{ic('swap',16)} Other figure</div><div class="btn" style="flex:1;height:46px;font-size:14px">Shop trousers</div></div>
</div>''', "Style me")

# 17 shop the look
def s17():
    L = LOOKS["commute"]
    rows = "".join(f'''<div class="li">{thumb(k,58,14,C['paper'],6)}<div style="flex:1"><div style="font:600 13.5px Jak">{P[k][0]}</div><div class="mu" style="font-size:11.5px">{P[k][1]}</div></div>{'<span class="tag own">You own this</span>' if P[k][3] else f'<b class="price">{inr(P[k][2])}</b>'}</div>''' for k in L["items"])
    return screen(f'''{hdr("Shop the look", L['name'], "back")}
<div class="body" style="gap:12px">
  <div class="card" style="padding:4px 14px">{rows}</div>
  <div class="row"><b style="font:700 15px Brico">Cheaper trousers like these</b><span class="mu" style="font-size:12px">Size M in stock</span></div>
  <div style="display:flex;gap:10px">
    {''.join(f'<div style="flex:1;background:#fff;border-radius:20px;padding:10px"><div style="height:96px"><img src="{cut("trousers")}" style="width:100%;height:100%;object-fit:contain;{f}"></div><div style="font:600 12px Jak;margin-top:6px">{n}</div><div class="row"><span class="mu" style="font-size:11px">{b}</span><b style="font:700 12.5px Jak">{p}</b></div></div>' for n, b, p, f in [("Pleated trousers","Loom & Lane","₹1,799",""),("Wide trousers","Halfmoon","₹1,249","filter:saturate(.7) brightness(1.03)"),("Linen pants","Patang","₹999","filter:hue-rotate(-8deg) saturate(.8)")])}
  </div>
  <div class="row" style="margin-top:auto;margin-bottom:34px;gap:10px"><div><div class="mu" style="font-size:11px">To buy</div><div style="font:800 21px Brico">₹1,799</div></div><div class="btn" style="flex:1">Add trousers to list</div></div>
</div>''')

# 18 product detail
def s18():
    n, b, pr, o, col, fab = P["trousers"]
    pairs = "".join(thumb(k, 56, 14, "#fff", 6) for k in ["shirt", "white-shirt", "kolhapuri", "cardigan"])
    return screen(f'''
<div style="position:relative;height:380px;background:#fff;flex:none"><img src="{img('trousers')}" style="width:100%;height:100%;object-fit:contain;padding:20px 40px">
  <div style="position:absolute;left:20px;top:0" class="ib">{ic('back',20)}</div><div style="position:absolute;right:20px;top:0" class="ib">{ic('heart',19)}</div>
  <div style="position:absolute;bottom:14px;left:50%;transform:translateX(-50%);display:flex;gap:6px">{''.join(f'<i style="width:{18 if i==0 else 6}px;height:6px;border-radius:3px;background:{C["ink"] if i==0 else C["line"]}"></i>' for i in range(4))}</div></div>
<div class="body" style="padding-top:16px;gap:12px">
  <div class="row" style="align-items:flex-start"><div><div class="lab">{b}</div><div class="d" style="font:700 23px/1.1 Brico;margin-top:3px">{n}</div></div><div style="font:800 22px Brico">{inr(pr)}</div></div>
  <div style="display:flex;gap:7px">{''.join(f'<span class="chip {"on" if s=="M" else ""}" style="width:46px;justify-content:center">{s}</span>' for s in ["XS","S","M","L","XL"])}<span class="mu" style="font-size:11.5px;align-self:center;margin-left:4px">Runs small</span></div>
  <div class="row" style="font-size:12px"><span class="mu">{fab} · {col} · Machine wash</span></div>
  <div class="card row" style="padding:10px 12px;font-size:12px"><span><b>Loom &amp; Lane</b> · M in stock · price checked 9:12 am</span>{ic("ext",15)}</div>
  <div><div class="lab" style="margin-bottom:8px">Pairs with 4 things you own</div><div style="display:flex;gap:8px">{pairs}</div></div>
  <div class="btn" style="margin-top:auto;margin-bottom:34px">Continue to retailer · ₹1,799</div>
</div>''')

# 19 shopping list & handoff
def s19():
    sheet = f'''<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-radius:28px 28px 0 0;padding:14px 20px 40px;box-shadow:0 -10px 30px rgba(48,35,44,.12)">
    <div style="width:38px;height:5px;border-radius:3px;background:{C['line']};margin:0 auto 14px"></div>
    <div class="row"><b style="font:700 18px Brico">Continue on Loom &amp; Lane</b>{ic('ext',18)}</div>
    <p class="mu" style="font-size:12.5px;line-height:1.45;margin-top:6px">You will pay on the retailer's site. Fancymee may earn a small commission; it never changes which pieces we suggest.</p>
    <div class="li" style="margin-top:6px">{thumb('trousers',50,12,C['paper'],5)}<div style="flex:1;font:600 13px Jak">Wide-leg pleated trousers · M</div><b class="price">₹1,799</b></div>
    <div class="btn" style="margin-top:10px">Open Loom &amp; Lane</div></div>'''
    rows = "".join(f'<div class="li">{thumb(k,56,14,C["paper"],6)}<div style="flex:1"><div style="font:600 13px Jak">{P[k][0]}</div><div class="mu" style="font-size:11.5px">{P[k][1]} · for {w}</div></div><b class="price">{inr(P[k][2])}</b></div>' for k, w in [("trousers", "Softer Commute"), ("juttis", "Sangeet"), ("crossbody", "Christmas dinner")])
    return screen(f'''{hdr("Shopping list", "3 pieces · 3 shops")}
<div class="body"><div class="card" style="padding:4px 14px">{rows}</div><div class="row"><span class="mu" style="font-size:13px">Total if you buy all</span><b style="font:800 18px Brico">₹4,897</b></div></div>
<div style="position:absolute;inset:0;background:rgba(48,35,44,.35)"></div>{sheet}''')

# 20 profile & privacy
def s20():
    def r(i, t, s, tg=None): return f'<div class="li">{ic(i,20,C["coral"])}<div style="flex:1"><div style="font:600 13.5px Jak">{t}</div><div class="mu" style="font-size:11.5px">{s}</div></div>{tg if tg else ic("chev",16,C["mute"])}</div>'
    return screen(f'''{hdr("Me", None, None, f'<div class="ib">{ic("bell",20)}</div>')}
<div class="body" style="gap:12px">
  <div class="card row" style="padding:14px"><div style="display:flex;gap:12px;align-items:center"><div style="width:54px;height:54px;border-radius:50%;overflow:hidden;background:{C['pink']}"><img src="img/meera.png" style="width:100%;height:240%;object-fit:cover;object-position:top"></div><div><div style="font:700 17px Brico">Meera Iyer</div><div class="mu" style="font-size:12px">Relaxed · warm colours · Bengaluru</div></div></div>{ic('chev',16,C['mute'])}</div>
  <div class="row" style="gap:8px">{''.join(f'<div class="card" style="flex:1;padding:12px;text-align:center"><div style="font:800 20px Brico">{a}</div><div class="mu" style="font-size:11px">{b}</div></div>' for a, b in [("48","pieces"),("31","outfits worn"),("₹6,400","not spent")])}</div>
  <div class="card" style="padding:2px 14px">
    {r('ruler','Sizes & fit','M · waist 28 · UK 5')}
    {r('sun','Weather city','Bengaluru')}
    {r('lock','Private wardrobe','Only you can see your clothes', '<span class="toggle on"></span>')}
    {r('cam','Delete my photos','Garment photos only; we never store selfies')}
    {r('bag','Shopping suggestions','Max 1 new piece per week', '<span class="toggle on"></span>')}
  </div>
</div>''', "Me")

# ---- states
def s21():  # empty wardrobe
    return screen(f'''{hdr("My wardrobe", "Let's start small")}
<div class="body" style="align-items:center;text-align:center;justify-content:center;padding-bottom:40px;gap:12px">
  <div style="position:relative;width:210px;height:170px"><div style="position:absolute;inset:20px 30px;border-radius:30px;background:#fff;border:2px dashed {C['line']}"></div>
  <img src="{cut('shirt')}" style="position:absolute;left:0;top:30px;height:100px;transform:rotate(-12deg);opacity:.9"><img src="{cut('jeans')}" style="position:absolute;right:6px;top:10px;height:130px;transform:rotate(9deg);opacity:.9"></div>
  <b class="d" style="font-size:22px">Add 10 pieces, get 30 outfits</b>
  <p class="mu" style="font-size:13px;line-height:1.5;max-width:280px">Snap clothes on your bed or floor. We remove the background and tag them for you.</p>
  <div class="btn" style="width:100%;margin-top:6px">{ic('cam',18,'#fff')} Snap my first piece</div>
  <div class="btn o" style="width:100%">Import from order emails</div>
</div>''', "Wardrobe")

def s22():  # upload failure
    return screen(f'''
<div style="position:absolute;inset:0;background:#2b2226"></div>
<div style="position:relative;display:flex;justify-content:space-between;padding:4px 20px"><div class="ib" style="background:rgba(255,255,255,.14)">{ic('x',20,'#fff')}</div><span style="color:#fff;font:700 15px Jak;align-self:center">Add to wardrobe</span><span style="width:40px"></span></div>
<div style="position:relative;margin:14px 24px 0;height:420px;border-radius:26px;overflow:hidden;background:#3a2f33"><img src="{img('dupatta')}" style="width:100%;height:100%;object-fit:cover;filter:blur(7px) brightness(.55);transform:scale(1.15)"></div>
<div style="position:relative;margin:16px 20px 0;background:#fff;border-radius:24px;padding:16px">
  <div style="display:flex;gap:10px;align-items:center">{ic('info',22,C['coral'])}<b style="font:700 16px Brico">Too blurry to tag</b></div>
  <p class="mu" style="font-size:13px;line-height:1.45;margin-top:6px">Lay the dupatta flat near a window and hold still for a second. Your photo was not saved.</p>
  <div class="btn" style="margin-top:12px;height:48px">Try again</div>
</div>''', dark=True)

def s23():  # unavailable product
    return screen(f'''{hdr("Shop the look", "Sangeet, Saturday", "back")}
<div class="body" style="gap:12px">
  <div class="card" style="padding:4px 14px">
    <div class="li">{thumb('saree',58,14,C['paper'],6)}<div style="flex:1"><div style="font:600 13.5px Jak">Silk saree, zari border</div></div><span class="tag own">You own this</span></div>
    <div class="li">{thumb('jhumkas',58,14,C['paper'],6)}<div style="flex:1"><div style="font:600 13.5px Jak">Pearl-drop jhumkas</div></div><span class="tag own">You own this</span></div>
    <div class="li" style="opacity:.55">{thumb('juttis',58,14,C['paper'],6)}<div style="flex:1"><div style="font:600 13.5px Jak">Embroidered juttis</div><div class="co" style="font-size:11.5px;font-weight:600">Sold out in UK 5</div></div><b class="price"><s>₹1,199</s></b></div>
  </div>
  <div class="note y">{ic('info',18)}<span>Your <b>tan Kolhapuris</b> work with this saree too. No need to buy anything for Saturday.</span></div>
  <div class="btn k">Use my Kolhapuris</div><div class="btn o">Tell me when juttis are back</div>
</div>''')

def s24():  # loading / generating looks
    sk = "".join(f'<div style="height:190px;border-radius:22px;background:linear-gradient(100deg,#fff 30%,#FBE3D6 50%,#fff 70%)"></div>' for _ in range(4))
    return screen(f'''{hdr("Hi, Meera", "Thursday 24 Dec · Bengaluru")}
<div class="body">
  <div style="border-radius:28px;height:220px;position:relative;overflow:hidden" class="paint"><div style="position:absolute;left:18px;top:22px"><div class="lab co">Styling your week</div><div class="d" style="font:700 24px/1.05 Brico;margin-top:6px;width:200px">Matching 48 pieces with 4 occasions…</div>
  <div style="width:200px;height:6px;border-radius:3px;background:#fff;margin-top:16px;overflow:hidden"><i style="display:block;width:64%;height:100%;background:{C['coral']}"></i></div></div>
  <img src="{cut('cardigan')}" style="position:absolute;right:16px;bottom:16px;height:100px;transform:rotate(8deg)"><img src="{cut('jeans')}" style="position:absolute;right:110px;bottom:10px;height:120px;transform:rotate(-6deg);opacity:.85"></div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">{sk}</div>
</div>''', "Today")

def s25():  # batch add with one imperfect photo
    shots = [("cardigan",0), ("jeans",0), ("kurta",0), ("dupatta",1), ("white-shirt",0), ("sneakers",0), ("saree",0), ("jhumkas",0)]
    bgs = ["#d9cbbf", "#cfc2c9", "#d6d0c4", "#c9bfb5"]
    def raw(k, bad, i):
        return f'''<div style="position:relative;height:96px;border-radius:14px;overflow:hidden;background:{bgs[i%4]};background-image:repeating-linear-gradient(45deg,rgba(255,255,255,.12) 0 6px,transparent 6px 14px)">
        <img src="{cut(k)}" style="position:absolute;inset:8px;width:calc(100% - 16px);height:calc(100% - 16px);object-fit:contain;transform:rotate({(i*7)%11-5}deg);{"filter:blur(3px) brightness(.8)" if bad else "filter:brightness(.92) contrast(.95)"}">
        <span style="position:absolute;right:5px;top:5px;width:20px;height:20px;border-radius:50%;background:{C['coral'] if bad else '#fff'};display:grid;place-items:center">{ic('info',12,'#fff',2.6) if bad else ic('check',12,C['coral'],3)}</span></div>'''
    grid = "".join(raw(k, b, i) for i, (k, b) in enumerate(shots))
    return screen(f'''{hdr("Add in bulk", "Up to 8 photos at a time", "x")}
<div class="body" style="gap:12px">
  <div class="card" style="padding:12px 14px"><div class="row"><b style="font:700 14px Jak">12 of 48 pieces added</b><span class="mu" style="font-size:11.5px">No need to finish</span></div>
    <div style="height:8px;border-radius:4px;background:{C['line']};margin-top:9px;overflow:hidden"><i style="display:block;width:25%;height:100%;background:{C['coral']}"></i></div></div>
  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px">{grid}</div>
  <div class="note p">{ic('info',18)}<span><b>1 photo is too blurry.</b> The dupatta will be skipped; retake it whenever you like.</span></div>
  <div class="card" style="padding:12px 14px"><div class="lab">Check our guesses</div><div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:9px"><span class="chip">Cardigan · Pink ✎</span><span class="chip">Jeans · Blue ✎</span><span class="chip">Kurta · Sage ✎</span><span class="chip">+4 more</span></div></div>
  <div class="btn" style="margin-top:auto;margin-bottom:34px">Save 7 pieces</div>
</div>''', None)

SCREENS = [("S01-welcome", s01), ("S02-style-quiz", s02), ("S03-fit-preferences", s03), ("S04-today", s04), ("S05-explore", s05), ("S06-search", s06),
           ("S07-outfit-detail", s07), ("S08-saved-looks", s08), ("S09-wardrobe", s09), ("S10-add-garment", s10), ("S11-item-detail", s11), ("S12-planner", s12),
           ("S13-style-me", s13), ("S14-compare", s14), ("S15-try-on-setup", s15), ("S16-preview", s16), ("S17-shop-the-look", s17), ("S18-product", s18),
           ("S19-shopping-list", s19), ("S20-profile", s20), ("S21-empty-wardrobe", s21), ("S22-upload-failed", s22), ("S23-unavailable", s23), ("S24-loading", s24), ("S25-bulk-add", s25)]
