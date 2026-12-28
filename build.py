"""Builds the website into draft/ (preview). publish.sh copies it to docs/, which is the live site. Photos: put photos/robert.jpg and photos/avromy.jpg here and rebuild."""
import pathlib, base64
ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "draft"; OUT.mkdir(exist_ok=True)
TEAL, ORANGE, INK, PALE = "#1b1d1f", "#f2622a", "#17191b", "#f0eeeb"
FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">'

# ---------- logo: RT, both letters drawn on one grid (height 64, stroke 14) ----------
R_ = "M0 0H28A20 20 0 0 1 36.2 38.2L50 64H33.6L20.8 40H14V64H0ZM14 13V27H27A7 7 0 0 0 27 13Z"
T_ = "M52 0H102V13.5H84V64H70V13.5H52Z"
def rt(r, t): return f'<path fill="{r}" fill-rule="evenodd" d="{R_}"/><path fill="{t}" d="{T_}"/>'
def lockup(ink):
    return (f'<svg viewBox="0 0 102 64" role="img" aria-label="RT">{rt(ink, ORANGE)}</svg><span>Raish<br>Trading LLC</span>')
def icon(): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="{INK}"/><g transform="translate(9 17.6) scale(.451)">{rt("#fff", ORANGE)}</g></svg>'
LOCK = "display:flex;align-items:center;gap:.42em;font-weight:600;line-height:1;letter-spacing:-.025em;white-space:nowrap"
sheet = f'''<!DOCTYPE html><meta charset="utf-8">{FONT}<style>body{{margin:0;font-family:"Schibsted Grotesk";color:{INK};width:1400px;background:#fff}}.l{{{LOCK}}}.l svg{{height:1.86em;flex:none}}
.a{{height:440px;display:grid;place-items:center}}.b{{display:grid;grid-template-columns:1fr 1fr 1fr}}.b>div{{height:300px;display:grid;place-items:center}}</style>
<div class="a"><div class="l" style="font-size:104px">{lockup(INK)}</div></div><div class="b"><div style="background:{INK};color:#fff"><div class="l" style="font-size:50px">{lockup("#fff")}</div></div><div style="background:{PALE}"><div style="width:150px">{icon()}</div></div><div style="background:{ORANGE}"><svg viewBox="0 0 102 64" width="210">{rt("#fff",INK)}</svg></div></div>'''
(OUT/"logos.html").write_text(sheet, encoding="utf-8")

# ---------- pictures (see stock/SOURCES.md) ----------
def img(n):
    (OUT/"img").mkdir(exist_ok=True); (OUT/"img"/f"{n}.jpg").write_bytes((ROOT/"stock"/f"{n}.jpg").read_bytes())
    return f"img/{n}.jpg"

# ---------- people ----------
def face(name, bg, fg):
    for ext in ("jpg","png"):
        f = ROOT/"photos"/f"{name.lower()}.{ext}"
        if f.exists():
            return f'<img class="face" alt="{name}" src="data:image/{"jpeg" if ext=="jpg" else "png"};base64,{base64.b64encode(f.read_bytes()).decode()}">'
    return f'<div class="face" style="background:{bg};color:{fg}" aria-hidden="true">{name[0]}</div>'
LAST = {"Robert": "Silberman", "Avromy": "Berkowitz"}
def person(name, line, bio, bg, fg):
    m = f"{name.lower()}@raishtrading.com"
    return f'<article>{face(name,bg,fg)}<div class="bio"><h3>{name} {LAST[name]}</h3><strong>{line}</strong><p>{bio}</p><a href="mailto:{m}">{m}</a></div></article>'
people = (person("Robert","E-commerce","Robert Silberman has more than 20 years of experience in e-commerce and selling on Amazon, including strong experience in music and audio. Robert is a graduate of Yeshivath Beth Moshe, the rabbinical college in Scranton, Pennsylvania.",ORANGE,INK)
        + person("Avromy","Tools, hardware and homeware","Avromy Berkowitz has spent more than 10 years finding innovative ways to sell tools, hardware and homeware online, building strong, long-lasting relationships with brands.","#d8d3cb",INK))

CSS = f'''
*{{box-sizing:border-box;min-width:0}}html{{scroll-behavior:smooth}}body{{margin:0;font:17px/1.6 "Schibsted Grotesk","Segoe UI",Arial,sans-serif;color:{INK};background:#fff;overflow-x:clip}}
.in{{max-width:1240px;margin:auto;padding-inline:max(5vw,20px)}}h1,h2,h3,p{{margin:0}}h1,h2{{font-weight:700;line-height:1.06;letter-spacing:-.025em;text-wrap:balance}}
h1{{font-size:clamp(40px,5.2vw,70px)}}h2{{font-size:clamp(32px,3.8vw,50px)}}h3{{font-size:24px;line-height:1.2}}a{{color:inherit;text-underline-offset:4px}}a:focus-visible{{outline:3px solid {ORANGE};outline-offset:4px}}
.top{{background:{TEAL};color:#fff}}header{{display:flex;justify-content:space-between;align-items:center;padding-block:24px}}.brand{{{LOCK};font-size:21px;text-decoration:none}}.brand svg{{height:1.86em;flex:none}}nav{{display:flex;gap:30px;align-items:center}}nav a{{text-decoration:none;padding-block:10px}}nav a:hover{{text-decoration:underline}}
.top{{position:relative;isolation:isolate;min-height:min(94vh,860px);display:flex;flex-direction:column}}.top>img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:70% 50%;z-index:-2}}.top::before{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(14,14,14,.9) 0,rgba(14,14,14,.74) 38%,rgba(14,14,14,.12) 72%,rgba(14,14,14,.05)),linear-gradient(rgba(14,14,14,.7),transparent 22%)}}.top>.in{{width:100%;margin-block:0}}
.hero{{margin-block:auto!important;padding-block:40px 72px}}.hero h1{{max-width:11.5em}}.hero p{{font-size:21px;margin:24px 0 36px;max-width:44ch}}
.cats{{display:grid;grid-template-columns:1fr 1fr}}figure{{margin:0;color:#fff;display:flex;flex-direction:column}}figure img{{display:block;width:100%;aspect-ratio:3/2;object-fit:cover}}figcaption{{padding:30px max(28px,2.6vw) 40px;flex:1}}figcaption h3{{font-size:clamp(26px,2.6vw,36px);font-weight:700;letter-spacing:-.02em}}figcaption p{{margin-top:8px;font-size:18px;max-width:46ch}}
.btn{{display:inline-block;background:{ORANGE};color:{INK};font-weight:700;padding:15px 28px;border-radius:3px;text-decoration:none}}.btn:hover{{background:#fff}}
.nums{{background:{INK};color:#fff}}.nums .in{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:28px 24px;padding-block:44px;align-items:end}}.nums .in>*{{flex:none;max-width:100%}}.nums b{{display:block;font-size:clamp(26px,2.2vw,30px);line-height:1.05;letter-spacing:-.02em}}.nums .big{{font-size:clamp(40px,4.2vw,56px);color:{ORANGE};white-space:nowrap}}.nums span{{display:block;font-size:16px;margin-top:10px;font-weight:500}}
.sec{{padding-block:clamp(64px,8vw,116px)}}.two{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:28px 72px}}.two p{{font-size:20px}}.two p+p{{margin-top:18px}}
.who{{background:{PALE}}}.team{{display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-top:48px}}article{{background:#fff;overflow:hidden;display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr)}}.face{{width:100%;height:100%;min-height:320px;object-fit:cover;display:grid;place-items:center;font-size:130px;font-weight:700}}.bio{{padding:32px 28px;display:flex;flex-direction:column;gap:12px}}.bio h3{{font-size:28px}}.bio a{{margin-top:auto;font-weight:600;padding-block:8px;overflow-wrap:anywhere}}
ol{{list-style:none;padding:0;margin:48px 0 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px}}li{{border-top:4px solid {ORANGE};padding-top:22px}}li p{{margin-top:10px}}
.ship img{{display:block;width:100%;height:clamp(260px,40vw,540px);object-fit:cover;object-position:50% 70%}}.exp{{background:{TEAL};color:#fff}}dl{{margin:0}}dl div{{padding-block:22px;border-top:1px solid #46494c}}dt{{font-size:22px;font-weight:600}}dd{{margin:4px 0 0;color:#d3d1cd}}
.contact p{{font-size:20px;margin:18px 0 32px;max-width:56ch}}.mail{{font-size:clamp(25px,4.4vw,56px);font-weight:700;letter-spacing:-.02em;text-decoration-color:{ORANGE};overflow-wrap:anywhere}}
footer{{background:{INK};color:#d3d1cd;font-size:15px}}footer .in{{display:flex;flex-wrap:wrap;gap:8px 28px;justify-content:space-between;padding-block:26px}}
@media(max-width:1080px){{.nums .in{{flex-direction:column;align-items:start}}article{{grid-template-columns:1fr}}.face{{min-height:260px;aspect-ratio:4/3}}article .bio{{padding:24px 0 0}}article img.face{{max-width:300px}}}}
@media(max-width:800px){{.hero,.two,.team,ol,.cats{{grid-template-columns:minmax(0,1fr)}}.top::before{{background:linear-gradient(rgba(14,14,14,.9),rgba(14,14,14,.78) 60%,rgba(14,14,14,.45))}}header{{flex-wrap:wrap;gap:12px 20px}}nav{{width:100%;gap:4px 22px;flex-wrap:wrap;font-size:16px}}.nums .in{{flex-direction:column;align-items:start;gap:26px}}ol{{gap:30px}}}}
@media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
nav a[aria-current]{{box-shadow:inset 0 -3px {ORANGE}}}main{{display:block}}.page{{background:{INK};color:#fff}}.page h1{{font-size:clamp(38px,4.6vw,60px);padding-block:clamp(40px,6vw,84px)}}
.next{{background:{ORANGE};color:{INK}}}.next .in{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:24px;padding-block:52px}}.next .btn{{background:{INK};color:#fff}}.next .btn:hover{{background:#fff;color:{INK}}}
.reach{{display:grid;grid-template-columns:1fr 1fr;gap:32px 56px;margin-top:52px}}.reach div{{border-top:4px solid {ORANGE};padding-top:22px}}.reach a{{display:inline-block;margin-top:14px;font-size:clamp(21px,2.5vw,33px);font-weight:600;overflow-wrap:anywhere}}.lead{{font-size:20px;max-width:58ch}}
@media(max-width:800px){{.reach{{grid-template-columns:minmax(0,1fr)}}}}
/* light version */
.hero{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.12fr);margin:0!important;padding:0;background:{PALE};gap:0}}.hero .say{{align-self:center;padding:clamp(48px,6vw,100px) 48px clamp(48px,6vw,100px) max(5vw,20px,calc((100vw - 1240px)/2 + 5vw))}}.hero h1{{font-size:clamp(38px,4.4vw,62px)}}.hero img{{display:block;width:100%;height:100%;min-height:min(74vh,620px);max-height:760px;object-fit:cover;object-position:46% 60%}}
.hero .btn:hover{{background:{INK};color:#fff}}.nums{{background:#fff;color:{INK}}}.nums .big{{color:#cf4614}}
.cats{{max-width:1240px;margin:auto;padding:0 max(5vw,20px) clamp(56px,7vw,96px);gap:32px}}figure{{color:{INK}}}figcaption{{padding:20px 0 0}}figcaption h3{{font-size:26px}}
.page{{background:{PALE};color:{INK}}}.page h1{{padding-block:clamp(32px,4.5vw,64px)}}.exp{{background:#fff;color:{INK}}}.exp dl div{{border-color:#cfcbc5}}.exp dd{{color:#4a4c4e}}
img.face{{display:block;object-position:50% 30%;height:auto;min-height:0;aspect-ratio:1;align-self:start}}article{{padding:28px}}.bio{{padding:0 0 0 28px}}
@media(max-width:800px){{.hero,.cats{{grid-template-columns:minmax(0,1fr)}}.hero .say{{padding:44px max(5vw,20px)}}.hero img{{min-height:0;height:320px}}}}
'''
MENU = [("index.html","Home"),("what-we-do.html","What we do"),("who-we-are.html","Who we are"),("contact.html","Contact us")]
def header(cur):
    links = "".join(f'<a href="{u}"{" aria-current=page" if u==cur else ""}>{t}</a>' for u,t in MENU)
    return f'<div class="in"><header><a class="brand" href="index.html" aria-label="Raish Trading LLC home">{lockup(INK)}</a><nav aria-label="Main">{links}</nav></header></div>'
def banner(cur, h): return f'{header(cur)}<div class="page"><div class="in"><h1>{h}</h1></div></div>'
NEXT = '<section class="next"><div class="in"><h2>Let\'s work together</h2><a class="btn" href="contact.html">Contact us</a></div></section>'
FOOT = '<footer><div class="in"><span>© 2026 Raish Trading LLC</span><span>New Jersey, USA</span></div></footer>'
PAGES = {
"index.html": ("Raish Trading LLC | Marketplace retail partner", f'''{header("index.html")}<div class="hero"><div class="say"><h1>Your marketplace retail partner</h1><p>Raish Trading LLC is a New Jersey business with strong working relationships with many brands. We buy wholesale and sell on Amazon, Walmart and other online marketplaces.</p><a class="btn" href="contact.html">Work with us</a></div><img src="{img("aisle")}" alt="Warehouse aisle with cartons on tall racks"></div>
<main><section class="nums" aria-label="Our experience"><div class="in"><div><b class="big">Hundreds of millions</b><span>in sales generated between Robert and Avromy</span></div><div><b>20+ years</b><span>of e-commerce experience</span></div><div><b>Amazon and Walmart</b><span>plus other online marketplaces</span></div></div></section>
<section class="cats" aria-label="Product experience"><figure><img src="{img("audio")}" alt="Studio microphones and headphones on a white table"><figcaption><h3>Music and audio</h3><p>Speakers, headphones, microphones and studio gear.</p></figcaption></figure><figure><img src="{img("tools")}" alt="Cordless drill, hammer and screws on a wooden workbench"><figcaption><h3>Tools and hardware</h3><p>Power tools, hand tools, storage and everyday hardware.</p></figcaption></figure></section>{NEXT}</main>'''),
"what-we-do.html": ("What we do | Raish Trading LLC", f'''{banner("what-we-do.html","What we do")}<main><section class="ship"><img src="{img("forklift")}" alt="Forklift in a warehouse aisle"></section>
<section class="sec"><div class="in two"><h2>A retail partner for brands and distributors</h2><div><p>We are a wholesale third-party (3P) seller. We buy from manufacturers and distributors, own the inventory, and sell it under our own seller accounts.</p><p>Amazon and Walmart are our main channels, and we can help brands reach shoppers on other marketplaces as well.</p><p>Our categories include tools, hardware and office electronics, with experience in homeware, music and audio.</p></div></div></section>
<section class="sec who"><div class="in"><h2>From your dock to the customer</h2><ol><li><h3>We place the order</h3><p>We buy your products outright on a purchase order. You are not waiting for them to sell.</p></li><li><h3>We handle the stock</h3><p>Goods go to our warehouse partners or straight to the marketplace's own fulfillment centers.</p></li><li><h3>We sell and support</h3><p>We manage the offers, the shipping and customer returns.</p></li></ol></div></section>
<section class="sec exp"><div class="in two"><h2>What brands can expect</h2><dl><div><dt>One buyer to deal with</dt><dd>You sell to one company, and you know who you're talking to.</dd></div><div><dt>Your guidelines, up front</dt><dd>Send us your pricing and reseller policies, and we'll go through them with you before the first order.</dd></div><div><dt>Room to start small</dt><dd>We're open to beginning with a few products and growing from there.</dd></div></dl></div></section>{NEXT}</main>'''),
"who-we-are.html": ("Who we are | Raish Trading LLC", f'''{banner("who-we-are.html","Who we are")}<main><section class="sec who"><div class="in"><p class="lead">Raish Trading LLC is led by Robert Silberman and Avromy Berkowitz. Between them, they have generated hundreds of millions in sales.</p><div class="team">{people}</div></div></section>{NEXT}</main>'''),
"contact.html": ("Contact us | Raish Trading LLC", f'''{banner("contact.html","Contact us")}<main><section class="sec contact"><div class="in"><p>Are you a brand or distributor looking for an online retail partner? Send us your catalog or a short note.</p><div class="reach"><div><h3>Robert Silberman</h3>E-commerce<br><a href="mailto:robert@raishtrading.com">robert@raishtrading.com</a></div><div><h3>Avromy Berkowitz</h3>Tools, hardware and homeware<br><a href="mailto:avromy@raishtrading.com">avromy@raishtrading.com</a></div></div></div></section></main>'''),
}
DESC = "Raish Trading LLC is a New Jersey business that buys brand-name products wholesale and sells them on Amazon, Walmart and other marketplaces."
def doc(title, body, url=""): return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{DESC}"><link rel="canonical" href="https://raishtrading.com/{url}"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="logo-mark.png"><meta property="og:title" content="{title}"><meta property="og:description" content="{DESC}"><meta property="og:url" content="https://raishtrading.com/{url}"><meta property="og:image" content="https://raishtrading.com/img/aisle.jpg">{FONT}<style>{CSS}</style></head><body>{body}{FOOT}</body></html>'''
for u,(t,body) in PAGES.items(): (OUT/u).write_text(doc(t, body, "" if u=="index.html" else u), encoding="utf-8")
(OUT/"favicon.svg").write_text(icon(), encoding="utf-8")
# one file to send as a preview: same pages, the menu switches between them
one = "".join(f'<div class="pg" id="{u[:-5]}"{"" if u=="index.html" else " hidden"}>{body}</div>' for u,(t,body) in PAGES.items())
for u in PAGES: one = one.replace(f'href="{u}"', f'href="#{u[:-5]}"')
for n in ("aisle","audio","tools","forklift"): one = one.replace(f'src="img/{n}.jpg"', f'src="data:image/jpeg;base64,{base64.b64encode((ROOT/"stock"/f"{n}.jpg").read_bytes()).decode()}"')
js = '<script>document.addEventListener("click",e=>{const a=e.target.closest("a[href^=\'#\']");if(!a)return;e.preventDefault();document.querySelectorAll(".pg").forEach(p=>p.hidden="#"+p.id!==a.getAttribute("href"));scrollTo({top:0,behavior:"instant"})})</script>'
(OUT/"Raish-Trading-website-preview.html").write_text(doc("Raish Trading preview", one)+js, encoding="utf-8")

(OUT/"mark.html").write_text(f'<style>body{{margin:0}}svg{{display:block;width:512px}}</style>{icon()}', encoding="utf-8")
(OUT/"logo.html").write_text(f'{FONT}<style>body{{margin:0;font-family:"Schibsted Grotesk";color:{INK}}}div{{{LOCK};font-size:150px;padding:40px}}svg{{height:1.86em;flex:none}}</style><div>{lockup(INK)}</div>', encoding="utf-8")
