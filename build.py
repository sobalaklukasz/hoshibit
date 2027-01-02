"""Hoshibit's web site: plain files, no scripts from elsewhere, no cookies.

  python build.py <folder of the monsters-vs-towers repo> [--preview]

Writes docs/ (GitHub Pages serves it): index.html + pl.html = the studio with all its games (GAMES below), then for each game a page and a privacy policy of
its own, English and Polish (-pl). WIZZZRD's texts, policy and pictures are in wizzzrd.py and wizzzrd/, Rug Bubble's in rugbubble.py and rugbubble/. Polish visitors (the phone's time zone or language) are taken from an English address to the Polish page; "?en" in the
address keeps English. A new game: one more entry in GAMES, its pictures and its page. The addresses given to the stores never change.
Texts: never "we" / "our"; no platforms; nothing on where the name comes from (the owner, 2026-12-30).
--mock <folder>: the same site written there, only to look at.
"""
import html, json, os, re, shutil, sys
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.abspath(sys.argv[1])
PRE = "--preview" in sys.argv
MOCK = sys.argv[sys.argv.index("--mock") + 1] if "--mock" in sys.argv else ""
OUT = MOCK or os.path.join(ROOT, "docs")
MAIL = "contact@hoshibit.com"
DEMO = "monsters-vs-towers-demo/" # (docs/ keeps it: the game's tools/build_web.py --demo, copied there by hand)
sys.path.insert(0, os.path.join(GAME, "tools"))
sys.argv = sys.argv[:1]
import make_policy as MP
import wizzzrd as WZ
import rugbubble as RB

g = lambda *p: os.path.join(GAME, *p)
o = lambda *p: os.path.join(OUT, *p)
for d in ("img", "font"):
	os.makedirs(o(d), exist_ok=True)
data = json.load(open(g("tools", "policy.json"), encoding="utf-8"))
data["mail"] = data["mail"] or MAIL
missing = [k for k in data if k != "url" and not data[k]]
if missing and not PRE:
	sys.exit("the game's tools/policy.json has nothing for: " + ", ".join(missing))
NAMES = {"who": ("nazwa firmy", "company name"), "address": ("adres firmy", "company address"), "date": ("data", "date"),
	"ground_pl": ("podstawa prawna", "legal ground"), "ground_en": ("podstawa prawna", "legal ground")}

# --- pictures
def pic(src, name, w, q=82):
	im = Image.open(src).convert("RGB")
	if im.width > w:
		im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
	im.save(o("img", name), "WEBP", quality=q, method=6)
pic(g("art_src", "gen", "release", "charge_left.png"), "key.webp", 1920)
pic(g("art_src", "gen", "release", "charge_tall.png"), "key-tall.webp", 1000, 86)
im = Image.open(g("art_src", "gen", "release", "charge_tall.png")).convert("RGB") # (the game's page on a phone: more night sky at the top for the bigger name)
sky = Image.new("RGB", (im.width, im.height + 150)); sky.paste(im.crop((0, 0, im.width, 150)).transpose(Image.FLIP_TOP_BOTTOM), (0, 0)); sky.paste(im, (0, 150))
sky.save(o("img", "key-page.webp"), "WEBP", quality=86, method=6)
SHOTS = ("1_crowd38", "3_act_smok", "4_coll", "6_map")
for l in ("pl", "en"):
	for s in SHOTS:
		pic(g("art_src", "store", "google_" + l, s + ".jpg"), "%s-%s.webp" % (s, l), 640)
	pic(g("art_src", "store", "promo", "wide_1920x1080_%s.jpg" % l), "share-%s.webp" % l, 1200)
	Image.open(g("art_src", "store", "promo", "wide_1920x1080_%s.jpg" % l)).convert("RGB").resize((1200, 675), Image.LANCZOS).save(o("img", "share-%s.jpg" % l), quality=85)
	os.remove(o("img", "share-%s.webp" % l))
for n in ("monsters", "vs", "towers"):
	im = Image.open(g("assets", "ui", "logo_%s.png" % n)).convert("RGBA")
	im.resize((im.width * 3, im.height * 3), Image.NEAREST).save(o("img", "logo-%s.png" % n), optimize=True)
MON = ("troll_3", "szkielet_3", "zjawa_3", "smok_3", "glut_3", "feniks_3", "yeti_3", "minotaur_3", "wampir_3")
have = [m for m in MON if os.path.exists(g("assets", "monsters", m + ".png"))]
for m in have:
	im = Image.open(g("assets", "monsters", m + ".png")).convert("RGBA")
	im = im.crop(im.getbbox())
	k = max(1, 192 // im.height)
	im.resize((im.width * k, im.height * k), Image.NEAREST).save(o("img", m + ".png"), optimize=True)
print("monsters:", have)
for f in ("LuckiestGuy-Regular.ttf", "LuckiestGuy-LICENSE.txt", "PixelifySans.ttf", "PixelifySans-OFL.txt"):
	shutil.copy(g("assets", "fonts", f), o("font", f))

WZ.pictures(ROOT, OUT)
RB.pictures(ROOT, OUT)
open(o(".nojekyll"), "w").close()
open(o("CNAME"), "w", newline="\n").write("hoshibit.com\n") # GitHub Pages: the site's own domain
# --- the logo, picked by the owner 2026-12-30: "E11" = two rows, blue and pink, and a thin golden star with loose bits round it
STAR = ["....#....", ".c..#..p.", "....#....", "...###...", "####W####", "...###...", "....#....", ".p..#..c.", "....#...."]
INK = {"#": "#ffd84a", "W": "#ffffff", "p": "#ff6096", "c": "#5ad2ff"}
GL = {"H": ["##...##"] * 3 + ["#######"] * 2 + ["##...##"] * 4, "O": [".#####.", "#######"] + ["##...##"] * 5 + ["#######", ".#####."],
	"S": [".######", "#######", "##.....", "######.", ".######", ".....##", ".....##", "#######", "######."], "I": ["####"] * 2 + [".##."] * 5 + ["####"] * 2,
	"B": ["######.", "#######", "##...##", "######.", "######.", "##...##", "##...##", "#######", "######."], "T": ["######"] * 2 + ["..##.."] * 7}
def grid(rows, x, y, col=""):
	return "".join('<rect x="%d" y="%d" width="%d" height="1" fill="%s"/>' % (x + m.start(), y + i, len(m.group()), col or INK[m.group()[0]]) for i, r in enumerate(rows) for m in re.finditer("#+|W+|p+|c+", r))
def words(parts, w, h, cls):
	out = ""
	for text, x, y, col in parts:
		if isinstance(text, list):
			out += grid(text, x, y, col); continue
		for c in text:
			out += grid(GL[c], x, y, col); x += len(GL[c][0]) + 2
	return '<svg class="%s" viewBox="0 0 %d %d" shape-rendering="crispEdges" role="img" aria-label="Hoshibit">%s</svg>' % (cls, w, h, out)
BIG = words([("HOSHI", 0, 0, "#5ad2ff"), ("BIT", 0, 13, "#ff6096"), (STAR, 28, 13, "")], 40, 22, "big")
SMALL = words([(STAR, 0, 0, ""), ("HOSHI", 13, 0, "#5ad2ff"), ("BIT", 55, 0, "#ff6096")], 76, 9, "small")

open(o("favicon.svg"), "w", encoding="utf-8", newline="\n").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 11 11" shape-rendering="crispEdges"><rect width="11" height="11" fill="#24124f"/>%s</svg>' % grid(STAR, 1, 1))

CSS = """@font-face{font-family:Lucky;src:url(font/LuckiestGuy-Regular.ttf);font-display:swap}
@font-face{font-family:Pix;src:url(font/PixelifySans.ttf);font-weight:400 700;font-display:swap}
:root{color-scheme:dark;--night:#24124f;--deep:#170a35;--ink:#fff;--soft:#d9cdf7;--gold:#ffd84a;--green:#8fe03a}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:80px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--night);color:var(--ink);font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;overflow-x:clip}
img{display:block;max-width:100%}a{color:var(--gold)}a:focus-visible{outline:3px solid var(--gold);outline-offset:4px;border-radius:4px}
h1,h2{font-family:Lucky,Impact,sans-serif;font-weight:400;line-height:1.08;text-wrap:balance;margin:0;text-transform:uppercase}
h2{font-size:clamp(30px,5vw,48px)}
.in{max-width:1180px;margin:0 auto;padding-inline:max(20px,env(safe-area-inset-left,0px))}
header{position:absolute;inset:0 0 auto;z-index:2;background:linear-gradient(#170a35d9,#170a3500)}
header .in{display:flex;align-items:center;gap:6px 22px;padding-block:14px 26px}
.brand{display:flex;align-items:center;gap:10px;margin-right:auto;color:#fff;text-decoration:none;font:600 28px/1 Pix,monospace;min-height:44px}
.small{width:152px;height:18px;display:block}.big{width:clamp(200px,26vw,320px);height:auto;display:block}
header a:not(.brand){color:#fff;text-decoration:none;font-weight:600;display:flex;align-items:center;min-height:44px}header a:not(.brand):hover{color:var(--gold)}
.hero{position:relative;min-height:min(100svh,860px);display:flex;background:var(--deep)}
.hero picture,.hero picture img{position:absolute;inset:0;width:100%;height:100%}.hero picture img{object-fit:cover;object-position:50% 100%}
.hero::after{content:"";position:absolute;inset:auto 0 0;height:90px;background:linear-gradient(#24124f00,var(--night))}
.hero .in{position:relative;z-index:1;width:100%;padding-top:clamp(82px,11svh,112px);text-align:center}
.logo{display:grid;justify-items:center;gap:4px;margin:0 auto}
.logo img{image-rendering:pixelated;height:auto}
.logo img:nth-child(1){width:min(86vw,500px)}.logo img:nth-child(2){width:min(17.4vw,101px)}.logo img:nth-child(3){width:min(65vw,378px)}
.hero p{margin:16px auto 0;font:400 clamp(20px,2.6vw,28px)/1.2 Lucky,Impact,sans-serif;text-shadow:0 3px 0 #170a35,0 0 18px #170a35;max-width:22em;text-wrap:balance;text-transform:uppercase}
.wz.logo img,.card .wz img,.card .rb img{width:min(82%,520px)!important;image-rendering:auto}.hero .wz img{width:min(78vw,520px,58svh)!important}.wz~p{font-size:clamp(18px,2.2vw,24px)}
.gal{background:#1b0e3d;padding-block:clamp(40px,6vw,72px)}.gal.mon{background:var(--deep)}.gal h2{text-align:center}.gal .hint{text-align:center;color:var(--soft);margin:10px 0 0}
.stage{display:flex;align-items:center;justify-content:center;gap:10px;margin:14px auto 0;max-width:620px}.track{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;flex:1}.track::-webkit-scrollbar{display:none}
.track article{flex:none;width:100%;scroll-snap-align:center;scroll-snap-stop:always;text-align:center;padding:0 8px}.track h3{font:400 clamp(26px,4vw,34px)/1.1 Lucky,Impact,sans-serif;margin:12px 0 6px;color:var(--gold)}.track p{margin:2px auto;font-size:18px;line-height:1.45;max-width:24em;text-wrap:balance}
.gal button{border:0;padding:0;background:none;color:inherit;cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent}.gal button:focus-visible{outline:3px solid var(--gold);outline-offset:2px;border-radius:12px}
.fig{display:block;margin:0 auto;width:min(100%,400px);height:clamp(250px,34vw,350px);position:relative;background:radial-gradient(50% 46% at 50% 54%,#7a4fd566,#7a4fd500)!important}.fig img{position:absolute;inset:0;margin:auto;height:100%;width:100%;object-fit:contain;object-position:50% 100%}.mon .fig{background:radial-gradient(50% 46% at 50% 60%,#6fa53a55,#6fa53a00)!important}.mon .fig img{height:86%;inset:auto 0 0}
.fig img+img{opacity:0}.fig[data-p="1"] img,.fig[data-p="2"] img{opacity:0}.fig[data-p="1"] img:nth-child(2),.fig[data-p="2"] img:nth-child(3){opacity:1}
.hop img{animation:hop .5s cubic-bezier(.3,.7,.4,1);transform-origin:50% 100%}@keyframes hop{0%{transform:none}18%{transform:scale(1.07,.9)}45%{transform:translateY(-9%) scale(.96,1.05)}78%{transform:scale(1.05,.95)}100%{transform:none}}
.ar{width:52px;height:64px;flex:none}.ar::before{content:"";display:block;width:16px;height:16px;margin:auto;border:solid var(--gold);border-width:4px 0 0 4px;transform:rotate(-45deg);border-radius:3px}.ar:last-child::before{transform:rotate(135deg)}
.all{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:clamp(4px,1vw,12px);max-width:900px;margin:22px auto 0}.mon .all button{transform:scale(.8)}.mon .all button.on{transform:scale(1.05)}.mon .all{grid-template-columns:repeat(6,minmax(0,1fr));max-width:720px}.all button{aspect-ratio:1/1;opacity:.72;transform:scale(1.06);transition:.18s}.all button.on,.all button:hover{opacity:1}.all button.on{transform:scale(1.34);position:relative;z-index:1}.all img{width:100%;height:100%;object-fit:contain;object-position:50% 100%}
.hero.tall{flex-direction:column;min-height:0;display:flex}.hero.tall picture{position:relative;inset:auto;height:min(100svh - 92px,66.7vw);min-height:560px;display:block}.hero.tall::after{display:none}.hero.tall .in{position:absolute;inset:0 0 auto;padding-top:clamp(56px,7svh,72px)}.hero.tall .in p{margin-top:6px}
@media(min-width:761px){.hero.tall .in p{display:none}.hero.tall .wz img{width:min(34vw,38svh,440px)!important}.hero.tall .in{padding-top:26px}}
.mvt{position:relative;background:var(--deep)}.card .low{position:absolute!important;inset:auto 0 12.4%;margin:0 auto!important;max-width:none!important}
@media(min-width:761px){.mvt{padding-top:62px}.mvt .hero.tall picture{height:min(100svh - 62px,56.2vw);min-height:0}.mvt .hero.tall .in{padding:0;width:38vw;left:3vw;right:auto;top:15%}.mvt .logo img:nth-child(1){width:38vw}.mvt .logo img:nth-child(2){width:7.7vw}.mvt .logo img:nth-child(3){width:28.7vw}
.mvt .go.go{position:absolute;left:3vw;width:38vw;top:calc(15% + 21vw + 40px);background:none;padding:0;flex-direction:column;gap:14px}.mvt .go .tag{order:-1;color:#fff}}
.mvt .go .tag{font:400 clamp(18px,2vw,28px)/1.2 Lucky,Impact,sans-serif;text-transform:uppercase;color:#fff}
.go{display:flex;flex-wrap:wrap;gap:6px 22px;align-items:center;justify-content:center;padding:14px 20px 20px;background:var(--deep)}.go .soon{margin:0;font-size:22px;padding:15px 28px 12px;text-decoration:none}.go span:not(.soon){color:var(--soft);font-weight:600}
.soon{text-transform:uppercase;display:inline-block;margin-top:14px;padding:11px 20px 9px;border-radius:12px;background:var(--gold);color:#2a1500;font:400 19px/1.1 Lucky,Impact,sans-serif;box-shadow:0 5px 0 #b5790a}
section{padding-block:clamp(44px,7vw,88px)}
.game .in{display:grid;gap:clamp(26px,4vw,44px)}
.lead{display:grid;gap:16px clamp(24px,5vw,72px);grid-template-columns:minmax(0,5fr) minmax(0,6fr);align-items:start}.lead p{margin:0 0 .8em;font-size:19px;color:var(--soft)}
.shots:empty{display:none}.shots:has(img:nth-child(6)){grid-template-columns:repeat(3,minmax(0,1fr));max-width:960px;margin-inline:auto}.shots{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(10px,2vw,24px)}.shots img{border-radius:18px;width:100%;height:auto}
.army{background:#3f8f2e;padding-block:clamp(36px,5vw,60px) 0;overflow:clip}
.army h2{text-align:center;text-shadow:0 4px 0 #1f5216}
.army div div{display:flex;justify-content:center;align-items:flex-end;gap:clamp(8px,2vw,26px);padding-top:28px;border-bottom:14px solid #2c6a1f;margin-inline:-50vw;padding-inline:50vw}
.army img{image-rendering:pixelated;height:clamp(64px,10.5vw,128px);width:auto}
.us{background:var(--deep)}.us .in{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:34px clamp(28px,6vw,80px)}.us p{color:var(--soft);max-width:36em}
.us .mail{font-size:clamp(20px,2.6vw,28px);font-weight:700;overflow-wrap:anywhere}
details{border-top:2px solid #43297d;padding:4px 0}details:last-child{border-bottom:2px solid #43297d}summary{cursor:pointer;font-weight:650;padding:12px 0;min-height:44px}details p{margin:0 0 14px}
footer{background:var(--deep);border-top:2px solid #43297d;color:var(--soft);font-size:15px}footer .in{display:flex;flex-wrap:wrap;gap:4px 24px;padding-block:22px 34px;align-items:center}footer span{margin-right:auto}footer a{color:#fff;padding-block:9px}
.text{padding-top:110px}.text .in{max-width:760px}.text h1{font-size:clamp(32px,6vw,48px)}.text h3{font-size:21px;margin:2em 0 .4em;color:var(--gold)}.text p,.text li{color:#ece5ff}.text li{margin:.35em 0}
mark{background:var(--gold);color:#2a1500;border-radius:4px;padding:1px 6px}
.studio{padding:clamp(120px,17vw,190px) 0 clamp(40px,6vw,72px);background:var(--deep) radial-gradient(#ffffff59 1px,#0000 1.5px) 0 0/83px 71px;text-align:center}
.studio h1{display:flex;justify-content:center;align-items:center;gap:.28em;font:600 clamp(50px,11vw,124px)/1 Pix,monospace;text-transform:none}
.studio p{font-size:clamp(19px,2.4vw,24px);color:var(--soft);margin:20px auto 0;max-width:27em;text-wrap:balance}
.games{padding-top:0;background:linear-gradient(var(--deep),var(--night))}.games h2{margin-bottom:22px;text-align:center}.games .in{display:grid;gap:26px}
.list{display:flex;justify-content:center;gap:26px}
.dots{display:none}
.list .card p{max-width:15em;text-wrap:balance}
.card{position:relative;display:flex;flex-direction:column;align-items:center;width:min(100%,430px);aspect-ratio:9/18;padding:18px 16px 26px;border-radius:26px;overflow:hidden;color:#fff;text-decoration:none;text-align:center;background:var(--deep)}
.card picture{position:absolute;inset:0 0 11%}.card picture img{position:absolute;inset:0;width:100%;height:100%}.card .soon{margin-top:auto}.card picture img{object-fit:cover;object-position:50% 100%}.card>:not(picture){position:relative}
.card .logo img:nth-child(1){width:88%}.card .logo{width:100%}.card .logo img:nth-child(2){width:17.8%}.card .logo img:nth-child(3){width:66.5%}
.card p{margin:12px 0 0;font:400 clamp(18px,2.2vw,24px)/1.2 Lucky,Impact,sans-serif;text-transform:uppercase;text-shadow:0 3px 0 #170a35,0 0 18px #170a35}
.card:hover .soon,a.soon:hover{background:#ffe88a}a.play{font-size:24px;padding:15px 28px 12px;text-decoration:none}.later{display:inline-block;margin-top:12px;font:400 17px/1.1 Lucky,Impact,sans-serif;text-transform:uppercase;color:#fff;text-shadow:0 2px 0 #170a35,0 0 12px #170a35}
@media(max-width:760px){.hero picture::after,.card picture:not(.plain)::after{content:"";position:absolute;inset:0 0 45%;background:linear-gradient(#170a35f2 45%,#170a3500)}.list{justify-content:flex-start;overflow-x:auto;scroll-snap-type:x mandatory;margin-inline:-20px;padding-inline:20px;gap:14px;scrollbar-width:none}.list::-webkit-scrollbar{display:none}.card{flex:none;width:calc(100vw - 58px);max-width:430px;scroll-snap-align:center}
.dots{display:flex;justify-content:center;gap:10px;margin-top:-8px}.dots i{width:10px;height:10px;border-radius:9px;background:#6a4fb0;transition:.2s}.dots i.on{width:26px;background:var(--gold)}
.stage .ar{display:none}.hero.tall picture{height:min(100svh - 92px,177.6vw);min-height:0;overflow:hidden}.hero.tall picture img{width:auto;left:50%;right:auto;height:100%;max-width:none;transform:translateX(-50%);-webkit-mask:linear-gradient(90deg,#0000,#000 9%,#000 91%,#0000);mask:linear-gradient(90deg,#0000,#000 9%,#000 91%,#0000)}.hero.tall picture::after{display:none}
.mvt .hero.tall .in{padding-top:62px}.mvt .hero.tall picture{background:linear-gradient(#24124f,#2e1577 14%,#5c36ad 45%,#8d5f9c 72%,#7a4a5a 86%,#24124f)}.mvt .logo img:nth-child(1){width:min(80vw,40svh)}.mvt .logo img:nth-child(2){width:min(16.2vw,8.1svh)}.mvt .logo img:nth-child(3){width:min(60.5vw,30.2svh)}
.lead,.us .in{grid-template-columns:minmax(0,1fr)}.hero:not(.tall){min-height:min(92svh,760px)}
.shots{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin-inline:-20px;padding:0 20px 8px}.shots img{flex:none;width:min(66vw,270px);scroll-snap-align:center}
.army img:nth-child(n+7){display:none}header .in{gap:4px 16px}.small{width:114px;height:auto}}
"""
open(o("style.css"), "w", encoding="utf-8", newline="\n").write(CSS)

T = {
"pl": dict(q="", home="pl.html", other="index.html?en", page="monsters-vs-towers-pl.html", pageo="monsters-vs-towers.html?en", oname="English", olang="en", priv="monsters-vs-towers-privacy-pl.html", privo="monsters-vs-towers-privacy.html?en",
	title="Hoshibit – studio gier", desc="Studio Hoshibit tworzy gry z humorem i charakterem.", nav=("Gry", "Kontakt"), games="Gry", see="Zobacz grę", studio="Studio tworzy gry z humorem i charakterem.", gdesc="Monsters vs Towers: grasz potworami i burzysz mur zamku przed świtem. 78 potworów, 67 zamków.",
	tag="Tym razem grasz potworami!", soon="Wkrótce", play="Zagraj w demo", full="Pełna gra wkrótce", h="Zburz mur zamku przed świtem",
	p=("Baron Baszta trzyma smoka w klatce. Po drodze do niej stoi 67 zamków pełnych wież. Ty masz trolle, szkielety, duchy i jednego bardzo okrągłego gluta.",
		"Wybierz armię, wyślij ją na drogę i pomagaj jej akcjami. Walka trwa najwyżej 4 minuty."),
	alt=("Armia potworów idzie na zimowy zamek", "Smok pali wieże", "Kolekcja potworów", "Mapa krain i zamków"), army="78 potworów do zebrania",
	about="O studiu", usp="Hoshibit to niezależne studio gier z Polski.",
	ct="Kontakt", help="Pomoc", rep="Wszelkie uwagi:", policy="Polityka prywatności", keyalt="Banda potworów w biegu"),
"en": dict(q="?en", home="index.html", other="pl.html", page="monsters-vs-towers.html", pageo="monsters-vs-towers-pl.html", oname="Polski", olang="pl", priv="monsters-vs-towers-privacy.html", privo="monsters-vs-towers-privacy-pl.html",
	title="Hoshibit – game studio", desc="Hoshibit is a studio that makes games with humour and character.", nav=("Games", "Contact"), games="Games", see="See the game", studio="A studio that makes games with humour and character.", gdesc="Monsters vs Towers: you play the monsters and smash the castle wall before dawn. 78 monsters, 67 castles.",
	tag="This time you are the monsters!", soon="Coming soon", play="Play the demo", full="Full game coming soon", h="Smash the castle wall before dawn",
	p=("Baron Bastion keeps a dragon in a cage. Between you and the cage stand 67 castles full of towers. You have trolls, skeletons, ghosts and one very round blob.",
		"Pick your army, send it down the road and help it with actions. A fight takes 4 minutes at most."),
	alt=("An army of monsters marches on a winter castle", "A dragon burns the towers", "The monster collection", "The map of lands and castles"), army="78 monsters to collect",
	about="About the studio", usp="Hoshibit is an independent game studio from Poland.",
	ct="Contact", help="Help", rep="Any comments:", policy="Privacy policy", keyalt="A gang of monsters on the run"),
}

def head(t, l, title, desc, me, them, share="share"):
	pre = "" if l == "pl" else ('<script>if(!location.search.startsWith("?en")&&(/^pl/i.test(navigator.language)||Intl.DateTimeFormat().resolvedOptions().timeZone=="Europe/Warsaw"))'
		'location.replace("%s"+location.hash)</script>' % them)
	return ('<!doctype html>\n<html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>%s</title>%s'
		'<meta name="description" content="%s"><meta name="theme-color" content="#24124f"><link rel="icon" href="favicon.svg"><link rel="alternate" hreflang="%s" href="https://hoshibit.com/%s"><link rel="canonical" href="https://hoshibit.com/%s">'
		'<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="https://hoshibit.com/img/%s-%s.jpg"><link rel="stylesheet" href="style.css"></head><body>\n'
		'<header><div class="in"><a class="brand" href="%s">%s</a><a href="%s#games">%s</a><a href="%s#contact">%s</a><a href="%s" lang="%s">%s</a></div></header>\n') % (
		l, title, pre, desc, t["olang"], them.split("?")[0], me.replace("index.html", ""), title, desc, share, l, t["home"] + t["q"], SMALL, t["home"] + t["q"], t["nav"][0], t["home"] + t["q"], t["nav"][1], them, t["olang"], t["oname"])

def foot(t, game=True, priv=""):
	return '<footer><div class="in"><span>© 2026 Hoshibit</span>%s<a href="mailto:%s">%s</a></div></footer></body></html>\n' % ('<a href="%s">%s</a>' % ((priv or t["priv"]) + t["q"], t["policy"]) if game else "", MAIL, MAIL)

LOGO = '<img src="img/logo-monsters.png" alt=""><img src="img/logo-vs.png" alt=""><img src="img/logo-towers.png" alt="">'
ART = '<picture class="plain"><img src="img/key-tall.webp" alt="%s"></picture>'
DOTS = "<script>{const l=document.querySelector('.list'),d=[...document.querySelectorAll('.dots i')],f=()=>{const n=Math.round(l.scrollLeft/(l.scrollWidth-l.clientWidth||1)*(d.length-1));d.forEach((e,i)=>e.classList.toggle('on',i===n))};l.addEventListener('scroll',f,{passive:true});f()}</script>"
# the games on the studio's page, the newest first: (name, page, picture, logo, one line, the badge)
def GAMES(t):
	return [RB.card(t), WZ.card(t), ("Monsters vs Towers", t["page"] + t["q"], ART % t["keyalt"], LOGO, t["tag"], t["see"])]

def rich(s):
	s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(s, quote=False))
	return re.sub("\x02(.+?)\x03", r"<mark>\1</mark>", s).replace(MAIL, '<a href="mailto:%s">%s</a>' % (MAIL, MAIL))

helps = dict(zip(("pl", "en"), re.split(r"\n## EN\n", open(g("docs", "POMOC.md"), encoding="utf-8").read().split("\n## PL\n", 1)[1])))
for i, l in enumerate(("pl", "en")):
	t = T[l]
	d = {k: v or "\x02" + NAMES.get(k, (k, k))[i] + "\x03" for k, v in data.items()}
	bl = MP.fill(MP.blocks(helps[l]), d, False)
	faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (rich(m.group(1)), rich(m.group(2))) for m in (re.match(r"\*\*(.+?)\*\*\s*(.+)", s) for k, s in bl if k == "li"))
	b = head(t, l, t["title"], t["desc"], t["home"], t["other"])
	b += '<main><div class="studio"><div class="in"><h1>%s</h1><p>%s</p></div></div>\n<section class="games" id="games"><div class="in"><h2 style="margin:0">%s</h2><div class="list n%d">%s</div><div class="dots">%s</div></div></section>\n' % (BIG, t["studio"], t["games"], len(GAMES(t)), "".join(
		'<a class="card" href="%s" aria-label="%s">%s<span class="logo">%s</span><p%s>%s</p><span class="soon">%s</span></a>' % (p, n, a, lg, ' class="low"' if lg is LOGO else "", line, bd) for n, p, a, lg, line, bd in GAMES(t)), "<i></i>" * len(GAMES(t)))
	b += '<section class="us" id="contact" style="background:var(--night);padding-top:0"><div class="in"><div><h2>%s</h2><p>%s</p></div><div><h2>%s</h2><p>%s</p><p class="mail"><a href="mailto:%s">%s</a></p></div></div></section></main>\n' % (t["about"], t["usp"], t["ct"], t["rep"], MAIL, MAIL)
	open(o(t["home"]), "w", encoding="utf-8", newline="\n").write(b + DOTS + foot(t, False))
	b = head(t, l, "Monsters vs Towers – Hoshibit", t["gdesc"], t["page"], t["pageo"])
	b += ('<main><div class="mvt"><div class="hero tall"><picture><source media="(max-width:760px)" srcset="img/key-page.webp"><img src="img/key.webp" alt="%s" fetchpriority="high"></picture><div class="in">'
		'<h1 class="logo" aria-label="Monsters vs Towers">%s</h1></div></div><div class="go"><a class="soon play" href="%s">%s</a><span class="tag">%s</span><span>%s</span></div></div>\n') % (t["keyalt"], LOGO, DEMO, t["play"], t["tag"], t["full"])
	b += '<section class="game" id="game"><div class="in"><div class="lead"><h2>%s</h2><div>%s</div></div><div class="shots">%s</div></div></section>\n' % (
		t["h"], "".join("<p>%s</p>" % s for s in t["p"]), "".join('<img src="img/%s-%s.webp" width="640" height="1138" loading="lazy" alt="%s">' % (s, l, a) for s, a in zip(SHOTS, t["alt"])))
	b += '<section class="army"><div class="in"><h2>%s</h2><div>%s</div></div></section>\n' % (t["army"], "".join('<img src="img/%s.png" alt="">' % m for m in have))
	b += '<section class="us" id="help"><div class="in"><div><h2>%s</h2><p>%s</p><p class="mail"><a href="mailto:%s">%s</a></p></div><div><h2>%s</h2><div style="margin-top:18px">%s</div></div></div></section></main>\n' % (
		t["ct"], t["rep"], MAIL, MAIL, t["help"], faq)
	open(o(t["page"]), "w", encoding="utf-8", newline="\n").write(b + foot(t))
	out, li = [], False
	for k, s in MP.fill(MP.policy()[i], d, False):
		if (k == "li") != li:
			out.append("<ul>" if k == "li" else "</ul>"); li = k == "li"
		tag = {"h1": "h1", "h": "h3", "li": "li", "p": "p"}[k]
		out.append("<%s>%s</%s>" % (tag, rich(s), tag))
	open(o(t["priv"]), "w", encoding="utf-8", newline="\n").write(head(t, l, t["policy"] + " – Monsters vs Towers", t["policy"] + ": Monsters vs Towers, Hoshibit.", t["priv"], t["privo"]) + '<main class="text"><div class="in">%s</div></main>\n' % "\n".join(out) + foot(t))
	WZ.pages(t, l, head, foot, o)
	RB.pages(t, l, head, foot, o)
print("missing:", missing, "| MB:", round(sum(os.path.getsize(os.path.join(a, f)) for a, _, fs in os.walk(OUT) for f in fs) / 1e6, 2))
