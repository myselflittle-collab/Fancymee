"""Fancymee design system: CSS, icons and small components for screens and boards."""
C = dict(paper="#FFF1E8", ink="#30232C", coral="#DC4057", pink="#F5B8C8", butter="#F7D775", lilac="#DAD0F0",
         card="#FFFFFF", line="#F0D9CC", mute="#7C6A72", soft="#FBE3D6", sage="#C9D8B6")

def _ff(fam, f, w, ext=False):
    rng = ";unicode-range:U+0100-024F,U+20A0-20C0,U+2113,U+2C60-2C7F" if ext else ""
    sub = "latin-ext" if ext else "latin"
    return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(fonts/{f}-{sub}-{w}-normal.woff2) format('woff2'){rng}}}"
FONTS = "".join(_ff("Brico", "bricolage-grotesque", w) for w in (400, 500, 600, 700, 800)) + \
        "".join(_ff("Jak", "plus-jakarta-sans", w) + _ff("Jak", "plus-jakarta-sans", w, True) for w in (400, 500, 600, 700, 800))

BASE_CSS = FONTS + f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#e9dcd3;font-family:Jak,sans-serif;color:{C['ink']};-webkit-font-smoothing:antialiased}}
.d{{font-family:Brico,sans-serif;letter-spacing:-.02em}}
.mu{{color:{C['mute']}}} .co{{color:{C['coral']}}}
.screen{{width:390px;height:844px;background:{C['paper']};position:relative;overflow:hidden;display:flex;flex-direction:column}}
.sb{{height:47px;flex:none;display:flex;align-items:center;justify-content:space-between;padding:6px 26px 0 34px;font:700 15px Jak}}
.sb i{{display:flex;gap:6px;align-items:center}}
.top{{display:flex;align-items:center;justify-content:space-between;padding:4px 20px 12px}}
.top h1{{font:700 26px Brico;letter-spacing:-.025em}}
.top .sub{{font:500 12.5px Jak;color:{C['mute']};margin-top:1px}}
.ib{{width:40px;height:40px;border-radius:50%;background:#fff;display:grid;place-items:center;position:relative;flex:none;box-shadow:0 1px 0 {C['line']}}}
.ib .dot{{position:absolute;top:9px;right:10px;width:8px;height:8px;border-radius:50%;background:{C['coral']};border:2px solid #fff}}
.body{{flex:1;overflow:hidden;padding:0 20px;display:flex;flex-direction:column;gap:14px}}
.card{{background:#fff;border-radius:22px;padding:14px}}
.row{{display:flex;align-items:center;justify-content:space-between;gap:10px}}
.lab{{font:700 11px Jak;letter-spacing:.09em;text-transform:uppercase;color:{C['mute']}}}
.chip{{display:inline-flex;align-items:center;gap:6px;font:600 12.5px Jak;padding:8px 13px;border-radius:999px;background:#fff;color:{C['ink']};white-space:nowrap;border:1px solid {C['line']}}}
.chip.on{{background:{C['ink']};color:#fff;border-color:{C['ink']}}}
.chip.c{{background:{C['coral']};color:#fff;border-color:{C['coral']}}}
.chip.p{{background:{C['pink']};border-color:{C['pink']}}} .chip.y{{background:{C['butter']};border-color:{C['butter']}}} .chip.l{{background:{C['lilac']};border-color:{C['lilac']}}}
.tag{{display:inline-flex;align-items:center;gap:4px;font:700 10.5px Jak;padding:4px 8px;border-radius:999px;background:{C['butter']};color:{C['ink']}}}
.tag.own{{background:{C['sage']}}} .tag.buy{{background:{C['pink']}}} .tag.l{{background:{C['lilac']}}}
.btn{{height:52px;border-radius:999px;display:flex;align-items:center;justify-content:center;gap:8px;font:700 15.5px Jak;background:{C['coral']};color:#fff}}
.btn.k{{background:{C['ink']};color:#fff}} .btn.o{{background:transparent;border:1.5px solid {C['ink']};color:{C['ink']}}} .btn.w{{background:#fff;color:{C['ink']}}}
.pimg{{background:#fff;border-radius:18px;display:grid;place-items:center;overflow:hidden}}
.pimg img{{width:100%;height:100%;object-fit:contain}}
.price{{font:700 14px Jak}} .price s{{font-weight:500;color:{C['mute']};margin-left:5px}}
.nav{{height:86px;flex:none;background:#fff;border-top:1px solid {C['line']};display:flex;justify-content:space-around;padding:10px 4px 0;position:relative}}
.nav div{{display:flex;flex-direction:column;align-items:center;gap:4px;font:600 10.5px Jak;color:{C['mute']};width:62px}}
.nav div.on{{color:{C['ink']}}}
.nav .fab{{width:54px;height:54px;border-radius:50%;background:{C['coral']};display:grid;place-items:center;margin-top:-26px;box-shadow:0 8px 20px rgba(220,64,87,.35);border:4px solid {C['paper']}}}
.home{{position:absolute;bottom:8px;left:50%;transform:translateX(-50%);width:134px;height:5px;border-radius:3px;background:{C['ink']}}}
.seg{{display:flex;background:#fff;border-radius:999px;padding:4px;gap:2px}}
.seg span{{flex:1;text-align:center;font:600 13px Jak;padding:9px 0;border-radius:999px;color:{C['mute']}}}
.seg span.on{{background:{C['ink']};color:#fff}}
.li{{display:flex;align-items:center;gap:12px;padding:11px 0;border-bottom:1px solid {C['line']}}} .li:last-child{{border-bottom:0}}
.note{{display:flex;gap:10px;font:500 12.5px/1.45 Jak;color:{C['ink']};padding:12px 14px;border-radius:18px;background:{C['lilac']}}}
.note.y{{background:#FCEFB4}} .note.p{{background:#FBD9E2}}
.toggle{{width:44px;height:26px;border-radius:13px;background:{C['line']};position:relative;flex:none}}
.toggle::after{{content:'';position:absolute;top:3px;left:3px;width:20px;height:20px;border-radius:50%;background:#fff}}
.toggle.on{{background:{C['coral']}}} .toggle.on::after{{left:21px}}
.paint{{background:radial-gradient(ellipse at 30% 20%,#FFE0CF 0%,#FDE7DA 45%,#F8D8C8 100%)}}
"""

_I = {
 "home": '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>', "search": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
 "hanger": '<path d="M12 7a2 2 0 112-2M12 7v2l8 6.5a1.2 1.2 0 01-.8 2.1H4.8a1.2 1.2 0 01-.8-2.1L12 9"/>',
 "spark": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/>',
 "bag": '<path d="M5 8h14l-1 12H6z"/><path d="M9 8a3 3 0 016 0"/>', "user": '<circle cx="12" cy="8" r="4"/><path d="M4 20c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
 "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.6-7 10-7 10z"/>',
 "back": '<path d="M15 5l-7 7 7 7"/>', "chev": '<path d="M9 5l7 7-7 7"/>', "x": '<path d="M6 6l12 12M18 6L6 18"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>', "check": '<path d="M5 12l5 5 9-10"/>', "bell": '<path d="M6 16V11a6 6 0 1112 0v5l2 2H4zM10 20h4"/>',
 "cam": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>', "swap": '<path d="M7 7h12l-3-3M17 17H5l3 3"/>',
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4 12H2M22 12h-2M5 5l1.5 1.5M17.5 17.5L19 19M5 19l1.5-1.5M17.5 6.5L19 5"/>',
 "cal": '<rect x="4" y="5" width="16" height="15" rx="3"/><path d="M4 10h16M9 3v4M15 3v4"/>', "filter": '<path d="M4 6h16M7 12h10M10 18h4"/>',
 "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>', "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5h.01"/>',
 "ext": '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>', "layers": '<path d="M12 4l9 5-9 5-9-5z"/><path d="M3 14l9 5 9-5"/>',
 "ruler": '<rect x="3" y="8" width="18" height="8" rx="2"/><path d="M7 8v3M11 8v4M15 8v3M19 8v4"/>', "drop": '<path d="M12 3s6 6.5 6 11a6 6 0 01-12 0c0-4.5 6-11 6-11z"/>',
 "upload": '<path d="M12 16V4M7 9l5-5 5 5M4 16v4h16v-4"/>', "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "shuffle": '<path d="M4 7h3c5 0 5 10 10 10h3M4 17h3c2 0 3-1.5 4-3.5M15 9.5C16 8 17 7 20 7M17 4l3 3-3 3M17 14l3 3-3 3"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>', "star": '<path d="M12 4l2.5 5.2 5.7.8-4.1 4 1 5.7L12 17l-5.1 2.7 1-5.7-4.1-4 5.7-.8z"/>',
 "rain": '<path d="M7 15a4 4 0 01.5-8 5 5 0 019.5 1.5A3.5 3.5 0 0117 15z"/><path d="M9 18l-1 2M13 18l-1 2M17 18l-1 2"/>',
}
def ic(name, s=20, c="currentColor", w=1.9, fill="none"):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{_I[name]}</svg>'

def statusbar(dark=False):
    col = "#fff" if dark else C["ink"]
    return (f'<div class="sb" style="color:{col}"><span>9:41</span><i>'
            f'<svg width="18" height="12" viewBox="0 0 18 12" fill="{col}"><rect y="8" width="3" height="4" rx="1"/><rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" width="3" height="12" rx="1"/></svg>'
            f'<svg width="16" height="12" viewBox="0 0 16 12" fill="{col}"><path d="M8 12l2.6-3.2a4 4 0 00-5.2 0zM8 6a7 7 0 014.5 1.7l1.6-2A9.6 9.6 0 008 3.4 9.6 9.6 0 001.9 5.7l1.6 2A7 7 0 018 6zm0-6A13 13 0 000 2.9l1.6 2A10.4 10.4 0 018 2.6c2.4 0 4.6.8 6.4 2.3l1.6-2A13 13 0 008 0z"/></svg>'
            f'<svg width="27" height="13" viewBox="0 0 27 13"><rect x=".5" y=".5" width="23" height="12" rx="3.5" fill="none" stroke="{col}" opacity=".4"/><rect x="2" y="2" width="17" height="9" rx="2" fill="{col}"/></svg></i></div>')

def nav(on):
    it = [("home", "Today"), ("search", "Explore"), (None, "Style me"), ("hanger", "Wardrobe"), ("user", "Me")]
    out = []
    for i, n in it:
        if i is None:
            out.append(f'<div class="{"on" if on==n else ""}"><span class="fab">{ic("spark",24,"#fff")}</span><span>{n}</span></div>')
        else:
            out.append(f'<div class="{"on" if on==n else ""}">{ic(i,24, C["ink"] if on==n else C["mute"], 2 if on==n else 1.8)}<span>{n}</span></div>')
    return '<div class="nav">' + "".join(out) + '</div><div class="home"></div>'

def screen(inner, navon=None, cls="", dark=False, style=""):
    return f'<section class="screen {cls}" style="{style}">{statusbar(dark)}{inner}{nav(navon) if navon else "<div class=home></div>"}</section>'

def logo(s=40, col=None, word=True, wcol=None):
    col = col or C["coral"]; wcol = wcol or C["ink"]
    mark = (f'<svg width="{s}" height="{s}" viewBox="0 0 48 48"><circle cx="24" cy="24" r="24" fill="{col}"/>'
            f'<path d="M17 34V15.5h14M17 24.5h10" fill="none" stroke="#fff" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M33.5 30.5c0 2.2-1.6 3.8-3.6 3.8" fill="none" stroke="{C["butter"]}" stroke-width="3.6" stroke-linecap="round"/></svg>')
    if not word: return mark
    return f'<span style="display:inline-flex;align-items:center;gap:{s*.25:.0f}px">{mark}<span class="d" style="font-weight:800;font-size:{s*.72:.0f}px;color:{wcol};letter-spacing:-.04em">fancymee</span></span>'
