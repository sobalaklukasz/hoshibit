"""Hoshibit's web site: plain files, no scripts from elsewhere, no cookies.

  python build.py <folder of the monsters-vs-towers repo> [--preview]

Writes docs/ (GitHub Pages serves it): index.html + pl.html = the studio with all its games (GAMES below), then for each game a page and a privacy policy of
its own, English and Polish (-pl). Polish visitors (the phone's time zone or language) are taken from an English address to the Polish page; "?en" in the
address keeps English. A new game: one more entry in GAMES, its pictures and its page. The addresses given to the stores never change.
Texts: never "we" / "our"; no platforms; nothing on where the name comes from (the owner, 2026-12-30).
--mock <folder>: the same site with a second, pretend game, written there, only to look at.
"""
import html, json, os, re, shutil, sys
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.abspath(sys.argv[1])
PRE = "--preview" in sys.argv
MOCK = sys.argv[sys.argv.index("--mock") + 1] if "--mock" in sys.argv else ""
OUT = MOCK or os.path.join(ROOT, "docs")
MAIL = "contact@hoshibit.com"
sys.path.insert(0, os.path.join(GAME, "tools"))
sys.argv = sys.argv[:1]
import make_policy as MP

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
pic(g("art_src", "gen", "release", "key_b.png"), "key.webp", 1920)
pic(g("art_src", "gen", "release", "key_tall.png"), "key-tall.webp", 1000)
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

if MOCK:
	F = os.path.join(os.path.dirname(ROOT), "2wieza", "figurki", "g")
	a = Image.open(os.path.join(F, "menu5.webp")).convert("RGB").crop((0, 150, 846, 1480)); a.save(o("img", "mock.webp"), quality=85)
	a = Image.open(os.path.join(F, "logo.webp")).convert("RGBA")
	word = a.crop((0, 195, a.width, 430)); z = a.crop((440, 1000, 660, 1240)); z = z.crop(z.getbbox())
	word.alpha_composite(z, (548 - z.width // 2, 215 - z.height))
	word.crop(word.getbbox()).save(o("img", "mock-logo.png"))
open(o(".nojekyll"), "w").close()
# --- the star of the name, on a grid of 9 (a five-pointed star does not read at this size: a sparkle does)
STAR = ["....#....", "....#....", "...###...", "..#####..", "#########", "..#####..", "...###...", "....#....", "....#...."]
star = '<svg class="star" viewBox="0 0 9 9" shape-rendering="crispEdges" aria-hidden="true">%s</svg>' % "".join(
	'<rect x="%d" y="%d" width="%d" height="1"/>' % (r.index("#"), y, r.count("#")) for y, r in enumerate(STAR))
open(o("favicon.svg"), "w", encoding="utf-8", newline="\n").write(star.replace('class="star"', 'xmlns="http://www.w3.org/2000/svg"').replace("<rect", '<rect fill="#ffd84a"').replace('aria-hidden="true">', '><rect width="9" height="9" fill="#24124f"/>', 1))

GL = {"H": ["##...##"] * 3 + ["#######"] * 2 + ["##...##"] * 4, "O": [".#####.", "#######"] + ["##...##"] * 5 + ["#######", ".#####."],
	"S": [".######", "#######", "##.....", "######.", ".######", ".....##", ".....##", "#######", "######."], "I": ["####"] * 2 + [".##."] * 5 + ["####"] * 2,
	"B": ["######.", "#######", "##...##", "######.", "######.", "##...##", "##...##", "#######", "######."], "T": ["######"] * 2 + ["..##.."] * 7}
def grid(rows, x, y, col):
	return "".join('<rect x="%d" y="%d" width="%d" height="1" fill="%s"/>' % (x + m.start(), y + i, len(m.group()), col) for i, r in enumerate(rows) for m in re.finditer("#+", r))
def words(parts, w, h, cls):
	out = ""
	for text, x, y, col in parts:
		if isinstance(text, list):
			out += grid(text, x, y, col); continue
		for c in text:
			out += grid(GL[c], x, y, col); x += len(GL[c][0]) + 2
	return '<svg class="%s" viewBox="0 0 %d %d" shape-rendering="crispEdges" role="img" aria-label="Hoshibit">%s</svg>' % (cls, w, h, out)
BIG = words([("HOSHI", 0, 0, "#5ad2ff"), ("BIT", 0, 13, "#ff6096"), (STAR, 28, 13, "#ffd84a")], 40, 22, "big")
SMALL = words([(STAR, 0, 0, "#ffd84a"), ("HOSHI", 13, 0, "#5ad2ff"), ("BIT", 55, 0, "#ff6096")], 76, 9, "small")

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
.logo img:nth-child(1){width:min(74vw,430px)}.logo img:nth-child(2){width:min(15vw,88px)}.logo img:nth-child(3){width:min(56vw,326px)}
.hero p{margin:16px auto 0;font:400 clamp(20px,2.6vw,28px)/1.2 Lucky,Impact,sans-serif;text-shadow:0 3px 0 #170a35,0 0 18px #170a35;max-width:22em;text-wrap:balance;text-transform:uppercase}
.soon{text-transform:uppercase;display:inline-block;margin-top:14px;padding:11px 20px 9px;border-radius:12px;background:var(--gold);color:#2a1500;font:400 19px/1.1 Lucky,Impact,sans-serif;box-shadow:0 5px 0 #b5790a}
section{padding-block:clamp(44px,7vw,88px)}
.game .in{display:grid;gap:clamp(26px,4vw,44px)}
.lead{display:grid;gap:16px clamp(24px,5vw,72px);grid-template-columns:minmax(0,5fr) minmax(0,6fr);align-items:start}.lead p{margin:0 0 .8em;font-size:19px;color:var(--soft)}
.shots{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(10px,2vw,24px)}.shots img{border-radius:18px;width:100%;height:auto}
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
.games{padding-top:0;background:linear-gradient(var(--deep),var(--night))}.games h2{margin-bottom:22px}.games .in{display:grid;gap:26px}
.list{display:grid;gap:26px}
.list .card p{max-width:15em;text-wrap:balance}
@media(min-width:761px){.list:not(.n1){grid-template-columns:repeat(2,minmax(0,1fr))}.list:not(.n1) .card{min-height:clamp(560px,66vw,820px)}.list:not(.n1) .card picture:not(.plain)::after{content:"";position:absolute;inset:0 0 50%;background:linear-gradient(#170a35f2 40%,#170a3500)}}
.card{position:relative;display:flex;flex-direction:column;align-items:center;min-height:clamp(440px,50vw,590px);padding:clamp(20px,3vw,38px) 16px;border-radius:26px;overflow:hidden;color:#fff;text-decoration:none;text-align:center;background:var(--deep)}
.card picture,.card picture img{position:absolute;inset:0;width:100%;height:100%}.card picture img{object-fit:cover;object-position:50% 100%}.card>:not(picture){position:relative}
.card .logo img:nth-child(1){width:min(60%,350px)}.card .logo{width:100%}.card .logo img:nth-child(2){width:min(12%,71px)}.card .logo img:nth-child(3){width:min(45%,265px)}
.card p{margin:12px 0 0;font:400 clamp(18px,2.2vw,24px)/1.2 Lucky,Impact,sans-serif;text-transform:uppercase;text-shadow:0 3px 0 #170a35,0 0 18px #170a35}
.card:hover .soon{background:#ffe88a}
@media(max-width:760px){.hero picture::after,.card picture:not(.plain)::after{content:"";position:absolute;inset:0 0 45%;background:linear-gradient(#170a35f2 45%,#170a3500)}.card{min-height:560px}
.lead,.us .in{grid-template-columns:minmax(0,1fr)}.hero{min-height:min(92svh,760px)}
.shots{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin-inline:-20px;padding:0 20px 8px}.shots img{flex:none;width:min(66vw,270px);scroll-snap-align:center}
.army img:nth-child(n+7){display:none}header .in{gap:4px 16px}.small{width:114px;height:auto}}
"""
open(o("style.css"), "w", encoding="utf-8", newline="\n").write(CSS)

T = {
"pl": dict(q="", home="pl.html", other="index.html?en", page="monsters-vs-towers-pl.html", pageo="monsters-vs-towers.html?en", oname="English", olang="en", priv="monsters-vs-towers-privacy-pl.html", privo="monsters-vs-towers-privacy.html?en",
	title="Hoshibit – studio gier", desc="Studio Hoshibit tworzy gry z humorem i charakterem.", nav=("Gry", "Kontakt"), games="Gry", see="Zobacz grę", studio="Studio tworzy gry z humorem i charakterem.", gdesc="Monsters vs Towers: grasz potworami i burzysz mur zamku przed świtem. 78 potworów, 67 zamków.",
	tag="Tym razem grasz potworami!", soon="Wkrótce", h="Zburz mur zamku przed świtem",
	p=("Baron Baszta trzyma smoka w klatce. Po drodze do niej stoi 67 zamków pełnych wież. Ty masz trolle, szkielety, duchy i jednego bardzo okrągłego gluta.",
		"Wybierz armię, wyślij ją na drogę i pomagaj jej akcjami. Walka trwa najwyżej 4 minuty."),
	alt=("Armia potworów idzie na zimowy zamek", "Smok pali wieże", "Kolekcja potworów", "Mapa krain i zamków"), army="78 potworów do zebrania",
	about="O studiu", usp="Hoshibit to niezależne studio gier z Polski.",
	ct="Kontakt", help="Pomoc", rep="Wszelkie uwagi:", policy="Polityka prywatności", keyalt="Potwory szturmują zamek"),
"en": dict(q="?en", home="index.html", other="pl.html", page="monsters-vs-towers.html", pageo="monsters-vs-towers-pl.html", oname="Polski", olang="pl", priv="monsters-vs-towers-privacy.html", privo="monsters-vs-towers-privacy-pl.html",
	title="Hoshibit – game studio", desc="Hoshibit is a studio that makes games with humour and character.", nav=("Games", "Contact"), games="Games", see="See the game", studio="A studio that makes games with humour and character.", gdesc="Monsters vs Towers: you play the monsters and smash the castle wall before dawn. 78 monsters, 67 castles.",
	tag="This time you are the monsters!", soon="Coming soon", h="Smash the castle wall before dawn",
	p=("Baron Bastion keeps a dragon in a cage. Between you and the cage stand 67 castles full of towers. You have trolls, skeletons, ghosts and one very round blob.",
		"Pick your army, send it down the road and help it with actions. A fight takes 4 minutes at most."),
	alt=("An army of monsters marches on a winter castle", "A dragon burns the towers", "The monster collection", "The map of lands and castles"), army="78 monsters to collect",
	about="About the studio", usp="Hoshibit is an independent game studio from Poland.",
	ct="Contact", help="Help", rep="Any comments:", policy="Privacy policy", keyalt="Monsters storm a castle"),
}

def head(t, l, title, desc, me, them):
	pre = "" if l == "pl" else ('<script>if(!location.search.startsWith("?en")&&(/^pl/i.test(navigator.language)||Intl.DateTimeFormat().resolvedOptions().timeZone=="Europe/Warsaw"))'
		'location.replace("%s"+location.hash)</script>' % them)
	return ('<!doctype html>\n<html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>%s</title>%s'
		'<meta name="description" content="%s"><meta name="theme-color" content="#24124f"><link rel="icon" href="favicon.svg"><link rel="alternate" hreflang="%s" href="https://hoshibit.com/%s"><link rel="canonical" href="https://hoshibit.com/%s">'
		'<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="https://hoshibit.com/img/share-%s.jpg"><link rel="stylesheet" href="style.css"></head><body>\n'
		'<header><div class="in"><a class="brand" href="%s">%s</a><a href="%s#games">%s</a><a href="%s#contact">%s</a><a href="%s" lang="%s">%s</a></div></header>\n') % (
		l, title, pre, desc, t["olang"], them.split("?")[0], me.replace("index.html", ""), title, desc, l, t["home"] + t["q"], SMALL, t["home"] + t["q"], t["nav"][0], t["home"] + t["q"], t["nav"][1], them, t["olang"], t["oname"])

def foot(t, game=True):
	return '<footer><div class="in"><span>© 2026 Hoshibit</span>%s<a href="mailto:%s">%s</a></div></footer></body></html>\n' % ('<a href="%s">%s</a>' % (t["priv"] + t["q"], t["policy"]) if game else "", MAIL, MAIL)

LOGO = '<img src="img/logo-monsters.png" alt=""><img src="img/logo-vs.png" alt=""><img src="img/logo-towers.png" alt="">'
ART = '<picture><source media="(max-width:760px)" srcset="img/key-tall.webp"><img src="img/key.webp" alt="%s"></picture>'
# the games on the studio's page, the newest first: (name, page, picture, logo, one line, the badge)
def GAMES(t):
	art = ART if not MOCK else '<picture><img src="img/key-tall.webp" alt="%s"></picture>'
	return [("Monsters vs Towers", t["page"] + t["q"], art % t["keyalt"], LOGO, t["tag"], t["see"])] + ([("Wizzzrd", "#", '<picture class="plain"><img src="img/mock.webp" alt=""></picture>', '<img src="img/mock-logo.png" alt="" style="image-rendering:auto">',
		("Magia, kości i szop" if t["q"] == "" else "Magic, dice and a raccoon"), t["see"])] if MOCK else [])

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
	b += '<main><div class="studio"><div class="in"><h1>%s</h1><p>%s</p></div></div>\n<section class="games" id="games"><div class="in"><h2 style="margin:0">%s</h2><div class="list n%d">%s</div></div></section>\n' % (BIG, t["studio"], t["games"], len(GAMES(t)), "".join(
		'<a class="card" href="%s" aria-label="%s">%s<span class="logo">%s</span><p>%s</p><span class="soon">%s</span></a>' % (p, n, a, lg, line, bd) for n, p, a, lg, line, bd in GAMES(t)))
	b += '<section class="us" id="contact" style="background:var(--night);padding-top:0"><div class="in"><div><h2>%s</h2><p>%s</p></div><div><h2>%s</h2><p>%s</p><p class="mail"><a href="mailto:%s">%s</a></p></div></div></section></main>\n' % (t["about"], t["usp"], t["ct"], t["rep"], MAIL, MAIL)
	open(o(t["home"]), "w", encoding="utf-8", newline="\n").write(b + foot(t, False))
	b = head(t, l, "Monsters vs Towers – Hoshibit", t["gdesc"], t["page"], t["pageo"])
	b += ('<main><div class="hero"><picture><source media="(max-width:760px)" srcset="img/key-tall.webp"><img src="img/key.webp" alt="%s" fetchpriority="high"></picture><div class="in">'
		'<h1 class="logo" aria-label="Monsters vs Towers"><img src="img/logo-monsters.png" alt=""><img src="img/logo-vs.png" alt=""><img src="img/logo-towers.png" alt=""></h1><p>%s</p><span class="soon">%s</span></div></div>\n') % (t["keyalt"], t["tag"], t["soon"])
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
print("missing:", missing, "| MB:", round(sum(os.path.getsize(os.path.join(a, f)) for a, _, fs in os.walk(OUT) for f in fs) / 1e6, 2))
