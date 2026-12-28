"""Builds the Raish Trading website into docs/ (index.html + logo files)."""
import pathlib
OUT = pathlib.Path(__file__).parent / "docs"
EMAIL = "ap@raishtrading.com"
R = "M17 51V14H35.5a11.6 11.6 0 0 1 4.9 22.1L48.6 51H37.4L30.2 37.4H27V51ZM27 22.6V29.2H34.4a3.3 3.3 0 0 0 0-6.6Z"
def mark(bg, fg, tape):
    return (f'<rect width="64" height="64" rx="7" fill="{bg}"/><rect x="26" width="12" height="8" fill="{tape}"/>'
            f'<path fill="{fg}" fill-rule="evenodd" d="{R}"/>')
BLUE, KRAFT = "#1f43d8", "#e2b27c"
svg = lambda inner: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">{inner}</svg>'

C, S = .866, .5
def P(x, y, z): return (x - y) * C, (x + y) * S - z
def poly(pts, fill): return '<path fill="%s" d="M%sZ"/>' % (fill, "L".join("%.1f %.1f" % P(*p) for p in pts))
def box(x, y, z, w, d, h, tone, logo=False, tape=True):
    top, left, right, tp, tpr = tone
    X, Y, Z = x + w, y + d, z + h
    o = poly([(x,y,Z),(X,y,Z),(X,Y,Z),(x,Y,Z)], top) + poly([(x,Y,Z),(X,Y,Z),(X,Y,z),(x,Y,z)], left) + poly([(X,y,Z),(X,Y,Z),(X,Y,z),(X,y,z)], right)
    if tape:
        a, b = y + d*.43, y + d*.57
        o += poly([(x,a,Z),(X,a,Z),(X,b,Z),(x,b,Z)], tp) + poly([(X,a,Z),(X,b,Z),(X,b,Z-h*.24),(X,a,Z-h*.24)], tpr)
    if logo:
        k = min(w, h) * .5 / 64
        ox, oy = P(x + w*.5 - 32*k, Y, Z - h*.5 + 32*k)
        o += f'<g transform="matrix({C*k:.4f} {S*k:.4f} 0 {k:.4f} {ox:.1f} {oy:.1f})"><path fill="{BLUE}" fill-rule="evenodd" d="{R}"/></g>'
    return o
K1 = ("#f3cf9f", "#dca871", "#b98450", "#fbe6c6", "#d3a878")
K2 = ("#ecc391", "#d29c63", "#ad7844", "#f7ddb8", "#c99c6a")
W  = ("#ffffff", "#e4e8f6", "#c3cbe8", "#1f43d8", "#16309f")
WD = ("#c99a66", "#a87843", "#8a5f33", "", "")
art = []
sh = [P(-40,-40,0), P(470,-40,0), P(470,400,0), P(-40,400,0)]
art.append('<path fill="#1836b4" d="M%sZ"/>' % "L".join("%.1f %.1f" % p for p in sh))
for y in (0, 150, 300): art.append(box(0, y, 0, 400, 30, 22, WD, tape=False))
for x in range(0, 400, 68): art.append(box(x, 0, 22, 58, 330, 9, WD, tape=False))
b = [(0,0,31,200,165,130,K2,0),(200,0,31,200,165,130,K1,0),(0,165,31,200,165,130,K1,1),(200,165,31,200,165,130,K2,1),
     (0,0,161,200,165,130,K1,0),(200,0,161,200,165,130,K2,0),(0,165,161,200,165,130,K2,0),(200,165,161,200,165,130,W,1),
     (0,0,291,200,165,130,K2,0),(0,165,291,200,165,130,K1,1),(200,20,291,130,130,95,K1,0),(20,20,421,150,130,90,W,0)]
art += [box(*i) for i in b]
HERO = '<svg class="art" viewBox="-345 -530 760 960" role="img" aria-label="Cartons stacked on a pallet, ready to ship">' + "".join(art) + "</svg>"

html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Raish Trading | Wholesale buyer and online retailer</title>
<meta name="description" content="Raish Trading LLC is a New Jersey company that buys brand-name products wholesale and sells them online on Amazon and Walmart.">
<link rel="canonical" href="https://raishtrading.com/"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="logo-mark.png">
<meta property="og:title" content="Raish Trading"><meta property="og:description" content="We buy wholesale and sell online. Based in New Jersey."><meta property="og:url" content="https://raishtrading.com/"><meta property="og:image" content="https://raishtrading.com/logo-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..115,400..800&display=swap" rel="stylesheet">
<style>
:root{{--blue:{BLUE};--deep:#122a8f;--ink:#11162b;--kraft:{KRAFT}}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-behavior:smooth;scroll-padding-top:20px}}
body{{margin:0;font:17px/1.6 Archivo,"Segoe UI",Arial,sans-serif;color:var(--ink);background:#fff;overflow-x:clip}}
.in{{max-width:1240px;margin:auto;padding-inline:max(5vw,20px)}}
h1,h2{{font-stretch:112%;font-weight:750;line-height:1.05;letter-spacing:-.02em;margin:0;text-wrap:balance}}
h1{{font-size:clamp(38px,5.2vw,68px)}}h2{{font-size:clamp(30px,3.6vw,46px)}}h3{{font-size:21px;line-height:1.25;margin:0 0 8px}}p{{margin:0;max-width:60ch}}
a{{color:inherit}}a:focus-visible{{outline:3px solid var(--kraft);outline-offset:4px}}
.top{{background:var(--blue);color:#fff;overflow:hidden}}
header{{display:flex;align-items:center;justify-content:space-between;gap:20px;padding-block:22px}}
.logo{{display:flex;align-items:center;gap:12px;text-decoration:none;font-weight:750;font-stretch:112%;font-size:22px;letter-spacing:-.02em;white-space:nowrap}}.logo svg{{width:42px;flex:none}}
nav{{display:flex;gap:28px}}nav a{{text-decoration:none;padding-block:10px}}nav a:hover{{text-decoration:underline;text-underline-offset:5px}}
.hero{{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:32px;align-items:center}}
.hero p{{font-size:20px;margin:24px 0 34px;max-width:44ch}}.hero>div{{padding-block:40px 72px}}
.art{{display:block;width:100%;max-height:700px;align-self:end;margin-bottom:-6px}}
.btn{{display:inline-block;background:#fff;color:var(--deep);font-weight:700;text-decoration:none;padding:15px 26px;border-radius:6px}}.btn:hover{{background:var(--kraft);color:var(--ink)}}
.sec{{padding-block:clamp(60px,8vw,112px)}}
.about{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:28px 72px}}.about p{{font-size:20px}}.about p+p{{margin-top:18px}}
.steps{{background:var(--kraft)}}.steps ol{{list-style:none;padding:0;margin:44px 0 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px}}.steps li{{border-top:3px solid var(--ink);padding-top:20px}}
.brands{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:36px 72px}}
dl{{margin:0}}dl div{{padding-block:22px;border-top:1px solid #c9cee0}}dl div:last-child{{border-bottom:1px solid #c9cee0}}dt{{font-weight:700;font-size:20px}}dd{{margin:4px 0 0}}
.contact{{background:var(--deep);color:#fff}}.contact p{{font-size:20px;margin:18px 0 30px}}.mail{{font-size:clamp(23px,4vw,46px);font-weight:700;font-stretch:112%;letter-spacing:-.02em;text-underline-offset:.16em;text-decoration-thickness:2px;overflow-wrap:anywhere}}.mail:hover{{color:var(--kraft)}}
footer{{background:var(--deep);color:#d5dcfa;font-size:15px}}footer .in{{display:flex;flex-wrap:wrap;gap:8px 28px;justify-content:space-between;padding-block:24px;border-top:1px solid #3a52b5}}
@media(max-width:800px){{.hero,.about,.brands,.steps ol{{grid-template-columns:minmax(0,1fr)}}.hero{{gap:0}}.hero>div{{padding-block:28px 12px}}.art{{max-height:400px}}nav a:not(:last-child){{display:none}}.steps ol{{gap:28px}}}}
@media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
</style></head><body>
<div class="top"><div class="in"><header><a class="logo" href="/">{svg(mark("#fff", BLUE, KRAFT))}Raish Trading</a>
<nav aria-label="Main"><a href="#about">What we do</a><a href="#brands">For brands</a><a href="#contact">Contact</a></nav></header>
<div class="hero"><div><h1>We buy wholesale and sell online.</h1><p>Raish Trading is a New Jersey company. We buy brand-name products in quantity and sell them to shoppers on Amazon and Walmart.</p><a class="btn" href="#contact">Work with us</a></div>{HERO}</div></div></div>
<main><section class="sec" id="about"><div class="in about"><h2>A retailer for brands and distributors</h2><div><p>We buy from manufacturers and distributors, own the stock, and sell it under our own seller accounts.</p><p>Our main categories are tools, hardware and office electronics.</p></div></div></section>
<section class="sec steps"><div class="in"><h2>How it works</h2><ol><li><h3>We place the order</h3><p>We buy your products outright on a purchase order. You are not waiting for them to sell.</p></li><li><h3>We handle the stock</h3><p>Goods go to our warehouse partners or straight to the marketplace's own fulfillment centers.</p></li><li><h3>We sell and support</h3><p>We manage the offers, the shipping, and customer returns.</p></li></ol></div></section>
<section class="sec" id="brands"><div class="in brands"><div><h2>What brands can expect</h2></div><dl><div><dt>One buyer to deal with</dt><dd>You sell to one company, with one point of contact.</dd></div><div><dt>Your guidelines, up front</dt><dd>Send us your pricing and reseller policies, and we'll go through them with you before the first order.</dd></div><div><dt>Room to start small</dt><dd>We're open to beginning with a few products and growing from there.</dd></div></dl></div></section>
<section class="sec contact" id="contact"><div class="in"><h2>Let's talk</h2><p>Are you a brand or distributor looking for an online retailer? Send us your catalog or a short note.</p><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></div></section></main>
<footer><div class="in"><span>© 2026 Raish Trading LLC</span><span>New Jersey, USA</span></div></footer>
</body></html>'''
OUT.mkdir(exist_ok=True)
(OUT/"index.html").write_text(html, encoding="utf-8")
(OUT/"favicon.svg").write_text(svg(mark(BLUE, "#fff", KRAFT)), encoding="utf-8")
(OUT/"CNAME").write_text("raishtrading.com\n"); (OUT/".nojekyll").write_text("")
tmp = pathlib.Path(__file__).parent / "logo-src"; tmp.mkdir(exist_ok=True)
F = '<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..115,400..800&display=block" rel="stylesheet"><style>body{margin:0;background:transparent}'
(tmp/"mark.html").write_text(F + "svg{display:block;width:512px}</style>" + svg(mark(BLUE, "#fff", KRAFT)))
(tmp/"full.html").write_text(F + "div{display:flex;align-items:center;gap:40px;padding:40px;font:750 150px/1 Archivo;font-stretch:112%;letter-spacing:-.02em;color:#11162b;white-space:nowrap}svg{width:220px;flex:none}</style><div>" + svg(mark(BLUE, "#fff", KRAFT)) + "Raish Trading</div>")
