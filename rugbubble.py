"""Rug Bubble on the site: its card, its page and its privacy policy. The pictures are in rugbubble/. Used by build.py."""
import os
from PIL import Image

MAIL = "contact@hoshibit.com"
T = {
"pl": dict(page="rug-bubble-pl.html", pageo="rug-bubble.html?en", priv="rug-bubble-privacy-pl.html", privo="rug-bubble-privacy.html?en",
	tag="Pierz dywany, aż zabłysną", desc="Rug Bubble: gra o praniu dywanów. Odkurzasz, szorujesz, ściągasz pianę i patrzysz, jak wraca wzór.",
	how=(("st_sq", "Wyczyść dywan", "Odkurz piasek, zmyj błoto i ściągnij pianę. Krok po kroku wraca wzór."),
		("peg", "Wysusz go", "Czyste dywany schną, a klienci płacą."),
		("shop", "Rozwijaj pracownię", "Lepsze narzędzia, więcej stołów i coraz piękniejsze dywany.")),
	shots="Zobacz z bliska", alt=("Ściąganie piany z dywanu pasami", "Zmywanie błota z dywanu"), end="Dywany już czekają",
	keyalt="Pracownia z góry: czerwony dywan w połowie pokryty pianą, żółta ściągaczka, śpiący kot"),
"en": dict(page="rug-bubble.html", pageo="rug-bubble-pl.html", priv="rug-bubble-privacy.html", privo="rug-bubble-privacy-pl.html",
	tag="Wash rugs till they shine", desc="Rug Bubble: a game about washing rugs. Vacuum, scrub, pull off the foam and watch the pattern come back.",
	how=(("st_sq", "Clean the rug", "Vacuum the sand, wash off the mud and pull off the foam. Step by step the pattern comes back."),
		("peg", "Dry it", "Clean rugs dry, and the clients pay."),
		("shop", "Grow your workshop", "Better tools, more tables and ever more beautiful rugs.")),
	shots="A closer look", alt=("Pulling foam off a rug in strips", "Washing mud off a rug"), end="The rugs are waiting",
	keyalt="A workshop from above: a red rug half covered in foam, a yellow squeegee, a sleeping cat"),
}
SHOTS = ("foam", "mud")
# the game today: no accounts, nothing sent, no ads. Change it before ads or statistics come in.
POLICY = {
"pl": [("h1", "Polityka prywatności: Rug Bubble"), ("p", "Gra nie pyta o imię, adres ani e-mail. Nie ma w niej kont."),
	("h3", "Kto odpowiada za grę"), ("p", "Łukasz Sobalak (Hoshibit), ul. Krzywa 7c/13, Namysłów."),
	("h3", "Co zostaje w urządzeniu"), ("p", "Postęp i ustawienia gry. Znikają po wyczyszczeniu danych gry."),
	("h3", "Co gra wysyła"), ("p", "Nic. Gra nie wysyła żadnych danych i nie ma w niej reklam."),
	("p", "Gdy to się zmieni, ta strona zostanie zmieniona wcześniej."),
	("h3", "Dzieci"), ("p", "Kto nie ma 16 lat, niech pokaże tę stronę rodzicowi albo opiekunowi."),
	("h3", "Kontakt"), ("p", "@"), ("p", "Ostatnia zmiana: 2 stycznia 2027")],
"en": [("h1", "Privacy policy: Rug Bubble"), ("p", "The game never asks for a name, address or email. It has no accounts."),
	("h3", "Who is responsible for the game"), ("p", "Łukasz Sobalak (Hoshibit), ul. Krzywa 7c/13, Namysłów."),
	("h3", "What stays on the device"), ("p", "The game's progress and settings. They are gone when the game's data is cleared."),
	("h3", "What the game sends"), ("p", "Nothing. The game sends no data and has no ads."),
	("p", "If that changes, this page will change first."),
	("h3", "Children"), ("p", "Anyone under 16 should show this page to a parent or guardian."),
	("h3", "Contact"), ("p", "@"), ("p", "Last change: 2 January 2027")],
}
LOGO = '<span class="logo rb" style="display:grid"><img src="img/rugbubble-logo.webp" alt=""></span>'
CSS = """
.rbp{--wood:#5a3216;--cream:#fff4de;background:#3b200e}
.rbp main{background:linear-gradient(#3b200e,#2a1608)}
.rbp .top{position:relative;display:grid}
.rbp .top picture img{display:block;width:100%;height:auto;max-height:86vh;object-fit:cover}
.rbp .top h1{position:absolute;left:4%;top:50%;transform:translateY(-58%);width:30%;margin:0}
.rbp .top h1 img{width:100%;filter:drop-shadow(0 8px 18px #2a160899)}
.rbp .go{background:none!important;margin:0!important;display:flex;flex-direction:column;align-items:center;gap:8px;padding:22px 16px 6px;text-align:center}
.rbp .plate{font:30px Lucky,system-ui;color:var(--cream);background:#6fa83a;border-radius:22px;padding:14px 34px 8px;box-shadow:0 6px 0 #3f6b1c;text-shadow:0 2px 0 #3f6b1c}
.rbp .go p{margin:4px 0 0;font:22px Lucky,system-ui;color:#ffd9a0;letter-spacing:.5px}
.rbp h2{font-family:Lucky,system-ui;font-weight:400;color:var(--cream);text-align:center;letter-spacing:.5px}
.rbp .how .in{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.rbp .how article{background:#fff1d8;color:#5a2e14;border-radius:26px;padding:22px 20px;text-align:center;box-shadow:0 8px 0 #c9a36f,0 14px 30px #0006}
.rbp .how img{display:block;margin:0 auto;width:110px;height:110px;object-fit:contain}
.rbp .how h2{color:#a23c1e;margin:8px 0 4px;font-size:26px}.rbp .how p{margin:0}
.rbp .look .row{display:flex;gap:22px;justify-content:center;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 16px 18px}
.rbp .look img{width:min(360px,72vw);height:auto;border-radius:22px;scroll-snap-align:center;box-shadow:0 14px 30px #0007}
.rbp .end{text-align:center;padding:30px 16px 60px}.rbp .end img{display:block;margin:0 auto;width:150px}.rbp .end a{color:#ffd9a0}
@media (max-width:760px){.rbp .how .in{grid-template-columns:1fr}.rbp .top picture img{max-height:none}.rbp .top h1{left:14%;top:7%;width:72%;transform:none}}
"""

def tx(t):
	return T["en" if t["q"] else "pl"]

def card(t):
	w = tx(t)
	return ("Rug Bubble", w["page"] + t["q"], '<picture class="plain"><img src="img/rugbubble-tall.webp" alt="%s"></picture>' % w["keyalt"], LOGO, w["tag"], t["see"])

def pictures(root, out):
	src = lambda n: Image.open(os.path.join(root, "rugbubble", n))
	def save(im, name, w, q=84):
		if im.width > w:
			im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
		im.save(os.path.join(out, "img", name), quality=q, method=6) if name.endswith("webp") else im.save(os.path.join(out, "img", name), quality=q)
	key, logo = src("key.webp").convert("RGB"), src("logo.webp").convert("RGBA")
	save(key, "rugbubble.webp", 1672); save(src("key-tall.webp").convert("RGB"), "rugbubble-tall.webp", 1000); save(logo, "rugbubble-logo.webp", 900, 90)
	sh = key.resize((1200, 675), Image.LANCZOS)
	lg = logo.resize((400, round(logo.height * 400 / logo.width)), Image.LANCZOS)
	sh.paste(lg, (40, (675 - lg.height) // 2), lg)
	for l in ("pl", "en"):
		save(sh, "rugbubble-share-%s.jpg" % l, 1200, 85)
		for s in SHOTS:
			save(src("shots/%s_%s.webp" % (l, s)).convert("RGB"), "rugbubble-%s-%s.webp" % (s, l), 720, 86)
	for n in ("st_sq", "peg", "shop", "box"):
		save(src(n + ".webp"), "rugbubble-%s.webp" % n, 240, 90)

def pages(t, l, head, foot, o):
	w = T[l]
	b = head(t, l, "Rug Bubble: %s" % (w["tag"][0].lower() + w["tag"][1:]), w["desc"], w["page"], w["pageo"], "rugbubble-share").replace("</head><body>", "<style>%s</style></head><body class=\"rbp\">" % CSS)
	go = '<div class="go"><b class="plate">%s</b><p>%s</p></div>' % (t["soon"], w["tag"])
	b += ('<main><div class="top"><picture><source media="(max-width:760px)" srcset="img/rugbubble-tall.webp"><img src="img/rugbubble.webp" alt="%s" fetchpriority="high"></picture>'
		'<h1 aria-label="Rug Bubble"><img src="img/rugbubble-logo.webp" alt=""></h1></div>%s\n') % (w["keyalt"], go)
	b += '<section class="how"><div class="in">%s</div></section>\n' % "".join('<article><img src="img/rugbubble-%s.webp" alt="" loading="lazy"><h2>%s</h2><p>%s</p></article>' % (n, h, p) for n, h, p in w["how"])
	b += '<section class="look"><h2>%s</h2><div class="row">%s</div></section>\n' % (w["shots"], "".join('<img src="img/rugbubble-%s-%s.webp" width="720" height="1280" loading="lazy" alt="%s">' % (s, l, a) for s, a in zip(SHOTS, w["alt"])))
	b += '<section class="end"><img src="img/rugbubble-box.webp" alt="" loading="lazy"><h2>%s</h2><p><a href="mailto:%s">%s</a></p></section></main>\n' % (w["end"], MAIL, MAIL)
	open(o(w["page"]), "w", encoding="utf-8", newline="\n").write(b + foot(t, True, w["priv"]))
	out, li = [], False
	for k, s in POLICY[l]:
		if (k == "li") != li:
			li = k == "li"; out.append("<ul>" if li else "</ul>")
		out.append("<%s>%s</%s>" % (k, s.replace("@", '<a href="mailto:%s">%s</a>' % (MAIL, MAIL)), k))
	open(o(w["priv"]), "w", encoding="utf-8", newline="\n").write(head(t, l, t["policy"] + " – Rug Bubble", t["policy"] + ": Rug Bubble, Hoshibit.", w["priv"], w["privo"], "rugbubble-share") + '<main class="text"><div class="in">%s</div></main>\n' % "\n".join(out) + foot(t, True, w["priv"]))
