"""WIZZZRD on the site: its card, its page and its privacy policy. The pictures are in wizzzrd/. Used by build.py."""
import os, shutil
from PIL import Image

MAIL = "contact@hoshibit.com"
SHOTS = ("1", "2", "3", "4", "5", "6") # wizzzrd/shots/<language>_<number>.webp, 1080 x 1920: finished store pictures (the owner: raw screenshots look terrible)
T = {
"pl": dict(page="wizzzrd-pl.html", pageo="wizzzrd.html?en", priv="wizzzrd-privacy-pl.html", privo="wizzzrd-privacy.html?en",
	tag="Magia, kości i szop", desc="WIZZZRD: rzucasz kośćmi, układasz czary i sprawdzasz je w walce. 14 zmęczonych magów, 10 żywiołów i szop.", h="Rzuć kośćmi i ułóż własne czary",
	p=("Każda kość to żywioł. Wkładasz go do różdżki, łączysz z innymi i sprawdzasz w walce, co wyszło. Ogień z wodą też da się połączyć.",
		"Potem wchodzisz na arenę. Mag czaruje sam, a ty prowadzisz go tak, żeby nikt go nie dotknął.",
		"W Przygodzie przechodzisz pięć krain. W Egzaminie kości losują krainę, potwory i bossa, więc każdy jest inny. Można go zdawać we dwóch."),
	alt=("",) * 6,
	mages="14 magów, żaden się nie wyspał", mon="Potwory z Mrocznego lasu", demo="Zagraj w demo", full="Cała gra wkrótce", prev="Poprzedni", next="Następny", keyalt="Zmęczony mag, żabi król, brodaty czarodziej, lis i szop grają przy stole w kości"),
"en": dict(page="wizzzrd.html", pageo="wizzzrd-pl.html", priv="wizzzrd-privacy.html", privo="wizzzrd-privacy-pl.html",
	tag="Magic, dice and a raccoon", desc="WIZZZRD: roll dice, build your own spells and try them in a fight. 14 tired mages, 10 elements and a raccoon.", h="Roll the dice, build your own spells",
	p=("Every die is an element. Put it in a wand, mix it with others and see in a fight what you have made. Even fire and water mix.",
		"Then you enter the arena. The mage casts on his own, and you lead him so that nobody touches him.",
		"The Adventure takes you through five lands. In the Exam the dice pick the land, the monsters and the boss, so each one is different. Two can take it together."),
	alt=("",) * 6,
	mages="14 mages, not one of them slept well", mon="Monsters of the Dark Forest", demo="Play the demo", full="Full game coming soon", prev="Previous", next="Next", keyalt="A tired mage, a frog king, a bearded wizard, a fox and a raccoon play dice at a table"),
}
# (picture, name). Only names on the site, no details (the owner, 2026-12-31)
MAGES = {
"pl": (
	("kichot", "Kichot"),
	("drzemislawa", "Drzemisława"),
	("blefomir", "Blefomir"),
	("mogilka", "Mogiłka"),
	("pechoslaw", "Pechosław"),
	("zmarzlina", "Zmarzlina"),
	("glazimir", "Głazimir"),
	("lunetta", "Lunetta"),
	("bulgot", "Bulgot"),
	("dukata", "Dukata"),
	("zaroslaw", "Żarosław"),
	("sztormir", "Sztormir"),
	("neonidas", "Neonidas"),
	("rabislaw", "Rąbisław"),
),
"en": (
	("kichot", "Kichot"),
	("drzemislawa", "Drzemisława"),
	("blefomir", "Blefomir"),
	("mogilka", "Mogiłka"),
	("pechoslaw", "Pechosław"),
	("zmarzlina", "Zmarzlina"),
	("glazimir", "Głazimir"),
	("lunetta", "Lunetta"),
	("bulgot", "Bulgot"),
	("dukata", "Dukata"),
	("zaroslaw", "Żarosław"),
	("sztormir", "Sztormir"),
	("neonidas", "Neonidas"),
	("rabislaw", "Rąbisław"),
)}
# the first land; each has three pictures: whole, cracked, breaking.
MONSTERS = {
"pl": (
	("slime", "Galareta"),
	("ropucha", "Ropucha"),
	("grzyb", "Grzyb"),
	("sowa", "Sowa"),
	("golem", "Golem"),
	("krolowa", "Królowa galaret")),
"en": (
	("slime", "Slime"),
	("ropucha", "Toad"),
	("grzyb", "Mushroom"),
	("sowa", "Owl"),
	("golem", "Golem"),
	("krolowa", "Slime Queen"))}
# the same facts as the game's own prywatnosc.html: change both together
POLICY = {
"pl": [("h1", "Polityka prywatności: WIZZZRD"), ("p", "Gra nie pyta o imię, adres ani e-mail. Nie ma w niej kont."),
	("h3", "Co zostaje w urządzeniu"), ("p", "Postęp i ustawienia gry. Znikają po wyczyszczeniu danych gry."),
	("h3", "Co gra wysyła"), ("p", "Krótkie zapisy z gry. Służą tylko do szukania błędów i do statystyk: co jest za trudne i co się psuje. Są w nich:"),
	("li", "losowy kod z 12 znaków, który urządzenie wymyśla przy pierwszym uruchomieniu; nie mówi, kim jest gracz,"), ("li", "przebieg gry: areny, ruch maga, ciosy, kości, zakupy, wyniki i czas,"), ("li", "ile czasu i ile dotknięć było na każdym ekranie,"),
	("li", "rodzaj urządzenia, wielkość ekranu, język, sterowanie i głośność,"), ("li", "jak szybko gra się wczytała i jakie pojawiły się w niej błędy,"), ("li", "przebieg łączenia dwóch urządzeń i kod pokoju."),
	("p", "Nie ma w nich imion, wpisanych tekstów ani miejsca, w którym jest gracz."),
	("h3", "Gdzie trafiają zapisy"), ("p", "Do bazy Firebase firmy Google, na serwery w Europie. Nie są sprzedawane i nie służą do reklam. Mogą tam leżeć bardzo długo. Kto zna losowy kod, może przeczytać zapisy z tym kodem, więc nie warto go podawać obcym."),
	("h3", "Gra we dwóch"), ("p", "Urządzenia odnajdują się przez bazę Firebase i serwer Google. Potem łączą się ze sobą i znają swoje adresy w internecie. Te adresy leżą w bazie tylko na czas łączenia, potem urządzenie je kasuje."),
	("h3", "Skąd gra się wczytuje"), ("p", "Z serwerów GitHub. GitHub i Google widzą adres internetowy urządzenia, jak przy każdej stronie."),
	("h3", "Jak usunąć zapisy"), ("p", "Wystarczy napisać na adres poniżej i podać losowy kod. Widać go w grze: Opcje, Prywatność."),
	("h3", "Dzieci"), ("p", "Kto nie ma 16 lat, niech pokaże tę stronę rodzicowi albo opiekunowi."),
	("h3", "Kontakt"), ("p", "@"), ("p", "Ostatnia zmiana: 31 grudnia 2026")],
"en": [("h1", "Privacy policy: WIZZZRD"), ("p", "The game never asks for a name, address or email. It has no accounts."),
	("h3", "What stays on the device"), ("p", "The game's progress and settings. They are gone when the game's data is cleared."),
	("h3", "What the game sends"), ("p", "Short records of play. They are used only to find bugs and for statistics: what is too hard and what breaks. The records hold:"),
	("li", "a random code of 12 characters the device makes up on the first start; it does not say who the player is,"), ("li", "how the game went: arenas, the mage's moves, hits, dice, shopping, results and time,"), ("li", "how long was spent and how many taps were made on each screen,"),
	("li", "the kind of device, screen size, language, controls and volume,"), ("li", "how fast the game loaded and any errors it had,"), ("li", "how connecting two devices went, and the room code."),
	("p", "They hold no names, no typed text and not where the player is."),
	("h3", "Where the records go"), ("p", "To Google's Firebase database, on servers in Europe. They are never sold or used for ads. They may stay there for a very long time. Anyone who knows the random code can read the records with it, so it is best not given to strangers."),
	("h3", "Playing in two"), ("p", "The devices find each other through the Firebase database and a Google server. Then they connect to each other and know each other's internet address. These addresses stay in the database only while the devices connect, then the device deletes them."),
	("h3", "Where the game loads from"), ("p", "From GitHub's servers. GitHub and Google see the device's internet address, as with any page."),
	("h3", "How to delete the records"), ("p", "Write to the address below and give the random code. The game shows it under Options, Privacy."),
	("h3", "Children"), ("p", "Anyone under 16 should show this page to a parent or guardian."),
	("h3", "Contact"), ("p", "@"), ("p", "Last change: 31 December 2026")],
}
LOGO = '<span class="logo wz" style="display:grid"><img src="img/wizzzrd-logo.webp" alt=""></span>'
ART = '<picture><source media="(max-width:760px)" srcset="img/wizzzrd-tall.webp"><img src="img/wizzzrd.webp" alt="%s"%s></picture>'

def tx(t):
	return T["en" if t["q"] else "pl"]

def card(t):
	w = tx(t)
	return ("WIZZZRD", w["page"] + t["q"], '<picture class="plain"><img src="img/wizzzrd-tall.webp" alt="%s"></picture>' % w["keyalt"], LOGO, w["tag"], t["see"])

def pictures(root, out):
	src = lambda n: Image.open(os.path.join(root, "wizzzrd", n))
	def save(im, name, w, q=82):
		if im.width > w:
			im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
		im.save(os.path.join(out, "img", name), quality=q, method=6) if name.endswith("webp") else im.save(os.path.join(out, "img", name), quality=q)
	key, logo = src("key.webp").convert("RGB"), src("logo.webp").convert("RGBA")
	save(key, "wizzzrd.webp", 1536); save(src("key-tall.webp").convert("RGB"), "wizzzrd-tall.webp", 1000); save(logo, "wizzzrd-logo.webp", 1000, 88)
	sh = key.resize((1200, 800), Image.LANCZOS).crop((0, 90, 1200, 765))
	lg = logo.resize((560, round(logo.height * 560 / logo.width)), Image.LANCZOS)
	sh.paste(lg, (320, 4), lg)
	for l in ("pl", "en"):
		save(sh, "wizzzrd-share-%s.jpg" % l, 1200, 85)
		for s in SHOTS:
			if os.path.exists(os.path.join(root, "wizzzrd", "shots", l + "_" + s + ".webp")):
				save(src("shots/%s_%s.webp" % (l, s)).convert("RGB"), "wizzzrd-shot%s-%s.webp" % (s, l), 720, 86)
	for d in ("mages", "monsters"):
		for n in os.listdir(os.path.join(root, "wizzzrd", d)):
			shutil.copy(os.path.join(root, "wizzzrd", d, n), os.path.join(out, "img", "wizzzrd-" + n))

def gallery(w, title, rows, cls=""):
	"""One big figure at a time (swipe, arrows or a tap on a small one) and all of them small below."""
	img = lambda n, a="", big=False: '<img src="img/wizzzrd-%s.webp" alt="%s"%s>' % (n, a, "" if big else ' loading="lazy"')
	big = "".join('<article><button class="fig" aria-label="%s">%s</button><h3>%s</h3></article>' % (n, "".join(img(p + k) for k in ("", "_p1", "_p2")) if cls else img(p), n) for p, n in rows)
	return ('<section class="gal %s"><div class="in"><h2>%s</h2><div class="stage"><button class="ar" aria-label="%s"></button><div class="track">%s</div><button class="ar" aria-label="%s"></button></div><div class="all">%s</div></div></section>\n' % (
		cls, title, w["prev"], big, w["next"], "".join('<button aria-label="%s">%s</button>' % (r[1], img(r[0])) for r in rows)))
JS = """<script>document.querySelectorAll('.gal').forEach(g=>{const t=g.querySelector('.track'),a=[...g.querySelectorAll('.all button')],s=[...t.children],n=()=>Math.round(t.scrollLeft/t.clientWidth);let o=-1;
const go=i=>t.scrollTo({left:((i+s.length)%s.length)*t.clientWidth,behavior:Math.abs(i-n())>2?'instant':'smooth'}),sh=()=>{const i=n();if(i!==o){o=i;a.forEach((b,k)=>b.classList.toggle('on',k===i));s.forEach((b,k)=>b.classList.toggle('on',k===i))}};
t.addEventListener('scroll',sh,{passive:true});addEventListener('resize',sh);sh();a.forEach((b,i)=>b.onclick=()=>go(i));g.querySelectorAll('.ar').forEach((b,k)=>b.onclick=()=>go(n()+(k?1:-1)));
g.querySelectorAll('.fig').forEach(b=>b.onclick=()=>{const m=b.children;if(m.length>1)b.dataset.p=((+b.dataset.p||0)+1)%3;b.classList.remove('hop');b.offsetWidth;b.classList.add('hop')})})</script>"""

def pages(t, l, head, foot, o):
	w = T[l]
	b = head(t, l, "WIZZZRD – Hoshibit", w["desc"], w["page"], w["pageo"], "wizzzrd-share")
	b += '<main><div class="hero tall">%s<div class="in"><h1 class="logo wz" aria-label="WIZZZRD"><img src="img/wizzzrd-logo.webp" alt=""></h1><p>%s</p></div><div class="go">%s</div></div>\n' % (ART % (w["keyalt"], ' fetchpriority="high"'), w["tag"], '<a class="soon" href="wizzzrd-demo/?%s">%s</a><span>%s</span>' % (l, w["demo"], w["full"]) if os.path.exists(o("wizzzrd-demo", "index.html")) else '<span class="soon">%s</span>' % t["soon"])
	b += '<section class="game" id="game"><div class="in"><div class="lead"><h2>%s</h2><div>%s</div></div><div class="shots">%s</div></div></section>\n' % (
		w["h"], "".join("<p>%s</p>" % s for s in w["p"]), "".join('<img src="img/wizzzrd-shot%s-%s.webp" width="720" height="1280" loading="lazy" alt="%s">' % (s, l, a) for s, a in zip(SHOTS, w["alt"]) if os.path.exists(o("img", "wizzzrd-shot%s-%s.webp" % (s, l)))))
	b += gallery(w, w["mages"], MAGES[l]) + gallery(w, w["mon"], MONSTERS[l], "mon")
	b += '<section class="us"><div class="in"><div><h2>%s</h2><p>%s</p><p class="mail"><a href="mailto:%s">%s</a></p></div></div></section></main>\n' % (t["ct"], t["rep"], MAIL, MAIL)
	open(o(w["page"]), "w", encoding="utf-8", newline="\n").write(b + JS + foot(t, True, w["priv"]))
	out, li = [], False
	for k, s in POLICY[l]:
		if (k == "li") != li:
			li = k == "li"; out.append("<ul>" if li else "</ul>")
		out.append("<%s>%s</%s>" % (k, s.replace("@", '<a href="mailto:%s">%s</a>' % (MAIL, MAIL)), k))
	open(o(w["priv"]), "w", encoding="utf-8", newline="\n").write(head(t, l, t["policy"] + " – WIZZZRD", t["policy"] + ": WIZZZRD, Hoshibit.", w["priv"], w["privo"], "wizzzrd-share") + '<main class="text"><div class="in">%s</div></main>\n' % "\n".join(out) + foot(t, True, w["priv"]))
