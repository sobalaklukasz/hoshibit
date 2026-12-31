"""WIZZZRD on the site: its card, its page and its privacy policy. The pictures are in wizzzrd/. Used by build.py."""
import os, shutil
from PIL import Image

MAIL = "contact@hoshibit.com"
SHOTS = ("1", "4", "5") # wizzzrd/shots/<language>_<number>.webp, 1080 x 1920: finished store pictures (the owner: raw screenshots look terrible)
T = {
"pl": dict(page="wizzzrd-pl.html", pageo="wizzzrd.html?en", priv="wizzzrd-privacy-pl.html", privo="wizzzrd-privacy.html?en",
	tag="Magia, kości i szop", desc="WIZZZRD: rzucasz kośćmi, układasz czary i sprawdzasz je w walce. 14 zmęczonych magów, 10 żywiołów i szop.",
	how=(("rzut", "Rzuć kośćmi", "Na ściankach czekają żywioły."), ("uklad", "Ułóż czary", "Włóż żywioły do różdżek i łącz je. Nawet ogień z wodą."), ("walka", "Uciekaj!", "Mag czaruje sam. Ty pilnujesz, żeby nikt go nie dotknął.")),
	el="10 żywiołów", els=("Ogień", "Woda", "Piorun", "Natura", "Zimno", "Trucizna", "Kamień", "Wiatr", "Światło", "Śmierć"),
	lands="12 krain", landn=("Mroczny las", "Mgliste bagno", "Lodowa jaskinia", "Stary cmentarz", "Świątynia gwiazd", "Stara kopalnia", "Gorące piaski", "Ogniste pola", "Kraina słodyczy", "Dno morza", "Zaczarowana biblioteka", "Nocny cyrk"),
	exam="Egzamin", examp="Kości losują krainę, potwory i bossa. Każdy egzamin jest inny. Można go zdawać ze znajomym.",
	shots="Zobacz z bliska", end="Szop już czeka",
	alt=("Mag z trzema różdżkami walczy z potworami", "Boss atakuje, a mag ucieka z czerwonych kół", "Potwory z krainy słodyczy, dna morza i cyrku"),
	mages="14 magów, żaden się nie wyspał", mon="Potwory z Mrocznego lasu", demo="Zagraj w demo", full="Pełna gra wkrótce", prev="Poprzedni", next="Następny", keyalt="Zmęczony mag, król żab, brodaty mag, lis i szop grają przy stole w kości"),
"en": dict(page="wizzzrd.html", pageo="wizzzrd-pl.html", priv="wizzzrd-privacy.html", privo="wizzzrd-privacy-pl.html",
	tag="Magic, dice and a raccoon", desc="WIZZZRD: roll dice, build your own spells and try them in a fight. 14 tired mages, 10 elements and a raccoon.",
	how=(("rzut", "Roll the dice", "The sides hold elements."), ("uklad", "Build your spells", "Put the elements in your wands and join them. Even fire and water."), ("walka", "Run!", "The mage casts on his own. You make sure nobody touches him.")),
	el="10 elements", els=("Fire", "Water", "Lightning", "Nature", "Ice", "Poison", "Stone", "Wind", "Light", "Death"),
	lands="12 lands", landn=("Dark forest", "Misty swamp", "Ice cave", "Old graveyard", "Temple of stars", "Old mine", "Hot sands", "Fiery fields", "Land of Sweets", "Bottom of the sea", "Enchanted library", "Night circus"),
	exam="The Exam", examp="The dice pick the land, the monsters and the boss. Every exam is different. Two can take it together.",
	shots="A closer look", end="The raccoon is waiting",
	alt=("A mage with three wands fights monsters", "A boss attacks and the mage runs from the red circles", "Monsters of the Land of Sweets, the sea and the circus"),
	mages="14 mages, not one of them slept well", mon="Monsters of the Dark Forest", demo="Play the demo", full="Full game coming soon", prev="Previous", next="Next", keyalt="A tired mage, a frog king, a bearded mage, a fox and a raccoon play dice at a table"),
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
	("h3", "Kto odpowiada za grę"), ("p", "Łukasz Sobalak (Hoshibit), ul. Krzywa 7c/13, Namysłów."),
	("h3", "Co zostaje w urządzeniu"), ("p", "Postęp, ustawienia i zapisy z gry, które czekają na wysłanie. Znikają po wyczyszczeniu danych gry."),
	("h3", "Co gra wysyła"), ("p", "Krótkie zapisy z gry. To same statystyki: dzięki nim widać, co jest za trudne, za łatwe i co się psuje. Są w nich:"),
	("li", "przebieg gry: areny, ciosy, kości, zakupy, wyniki i czas,"), ("li", "ile czasu gra była na każdym ekranie,"), ("li", "jak szybko i jak płynnie działa gra i jakie pojawiły się w niej błędy,"), ("li", "czy udało się połączyć z drugim urządzeniem,"), ("li", "dzień i godzina gry,"), ("li", "dokładny czas, o którym zapis dotarł do bazy."),
	("p", "Nie ma w nich nic o graczu ani o urządzeniu: imienia, kodu gracza, modelu telefonu ani miejsca. Losowy numer łączy zapisy z jednego włączenia gry. Przy następnym jest już inny."),
	("p", "Demo na tej stronie nic nie wysyła."),
	("h3", "Gdzie trafiają zapisy"), ("p", "Do bazy Firebase firmy Google, na serwery w Europie. Mogą tam leżeć bardzo długo. Nie są sprzedawane i nie służą do reklam. Te statystyki można odczytać z bazy, ale nie widać w nich, kto grał."),
	("h3", "Gra na dwa urządzenia"), ("p", "Urządzenia odnajdują się przez bazę Firebase i serwer Google. Potem łączą się ze sobą i znają swoje adresy w internecie. Te adresy leżą w bazie tylko na czas łączenia, potem urządzenie je kasuje. Gdy gra zamknie się nagle w trakcie łączenia, mogą tam zostać dłużej. Może je zobaczyć każdy, kto wpisze ten sam kod gry."),
	("h3", "Skąd gra się wczytuje"), ("p", "Z serwerów GitHub. GitHub i Google widzą adres internetowy urządzenia, jak przy każdej stronie."),
	("h3", "Dzieci"), ("p", "Kto nie ma 16 lat, niech pokaże tę stronę rodzicowi albo opiekunowi."),
	("h3", "Kontakt"), ("p", "@"), ("p", "Ostatnia zmiana: 31 grudnia 2026")],
"en": [("h1", "Privacy policy: WIZZZRD"), ("p", "The game never asks for a name, address or email. It has no accounts."),
	("h3", "Who is responsible for the game"), ("p", "Łukasz Sobalak (Hoshibit), ul. Krzywa 7c/13, Namysłów."),
	("h3", "What stays on the device"), ("p", "The game's progress, settings and the records of play waiting to be sent. They are gone when the game's data is cleared."),
	("h3", "What the game sends"), ("p", "Short records of play. They are only statistics: they show what is too hard, too easy and what breaks. The records hold:"),
	("li", "how the game went: arenas, hits, dice, shopping, results and time,"), ("li", "how long the game was on each screen,"), ("li", "how fast and how smoothly the game runs and any errors it had,"), ("li", "whether connecting to another device worked,"), ("li", "the day and the hour of play,"), ("li", "the exact time when the record reached the database."),
	("p", "They hold nothing about the player or the device: no name, no player code, no phone model and no location. A random number joins the records of one start of the game. The next time it is a different one."),
	("p", "The demo on this site sends nothing."),
	("h3", "Where the records go"), ("p", "To Google's Firebase database, on servers in Europe. They may stay there for a very long time. They are never sold or used for ads. These statistics can be read from the database, but they do not show who played."),
	("h3", "Playing on two devices"), ("p", "The devices find each other through the Firebase database and a Google server. Then they connect to each other and know each other's internet address. These addresses stay in the database only while the devices connect, then the device deletes them. If the game closes suddenly while connecting, they may stay there longer. Anyone who types the same game code can see them."),
	("h3", "Where the game loads from"), ("p", "From GitHub's servers. GitHub and Google see the device's internet address, as with any page."),
	("h3", "Children"), ("p", "Anyone under 16 should show this page to a parent or guardian."),
	("h3", "Contact"), ("p", "@"), ("p", "Last change: 31 December 2026")],
}
LANDS = ("las", "bagno", "jaskinia", "cmentarz", "swiatynia", "kopalnia", "piaski", "wulkan", "slodycze", "glebina", "biblioteka", "cyrk")
LOGO = '<span class="logo wz" style="display:grid"><img src="img/wizzzrd-logo.webp" alt=""></span>'
ART = '<picture><source media="(max-width:760px)" srcset="img/wizzzrd-tall.webp"><img src="img/wizzzrd.webp" alt="%s"%s></picture>'

META = ('<meta property="og:type" content="website"><meta property="og:url" content="https://hoshibit.com/%s"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="675">'
	'<meta name="twitter:card" content="summary_large_image"><link rel="apple-touch-icon" href="img/wizzzrd-icon.png">')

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
	for n in LANDS:
		if os.path.exists(os.path.join(root, "wizzzrd", "lands", n + ".webp")):
			save(src("lands/%s.webp" % n).convert("RGB"), "wizzzrd-land-%s.webp" % n, 780, 84)
	os.makedirs(os.path.join(out, "film"), exist_ok=True)
	for n in os.listdir(os.path.join(root, "wizzzrd", "film")) if os.path.isdir(os.path.join(root, "wizzzrd", "film")) else ():
		if n.endswith("webp"):
			im = src("film/" + n).convert("RGB"); im.resize((540, 960), Image.LANCZOS).save(os.path.join(out, "film", n), quality=70, method=6)
		else:
			shutil.copy(os.path.join(root, "wizzzrd", "film", n), os.path.join(out, "film", n))
	for d in ("mages", "monsters", "ui"):
		for n in os.listdir(os.path.join(root, "wizzzrd", d)):
			shutil.copy(os.path.join(root, "wizzzrd", d, n), os.path.join(out, "img", "wizzzrd-" + n))

def gallery(w, title, rows, cls=""):
	"""One big figure at a time (swipe, arrows or a tap on a small one) and all of them small below."""
	img = lambda n, a="", big=False: '<img src="img/wizzzrd-%s.webp" alt="%s"%s>' % (n, a, "" if big else ' loading="lazy"')
	big = "".join('<article><button class="fig" aria-label="%s">%s</button><h3>%s</h3></article>' % (n, "".join(img(p + k) for k in ("", "_p1", "_p2")) if cls else img(p), n) for p, n in rows)
	return ('<section class="gal %s"><div class="in"><h2>%s</h2><div class="stage"><button class="ar" aria-label="%s"></button><div class="track">%s</div><button class="ar" aria-label="%s"></button></div><div class="all">%s</div></div></section>\n' % (
		cls, title, w["prev"], big, w["next"], "".join('<button aria-label="%s">%s</button>' % (r[1], img(r[0] + "_s")) for r in rows)))
JS = """<script>document.querySelectorAll('.gal').forEach(g=>{const t=g.querySelector('.track'),a=[...g.querySelectorAll('.all button')],s=[...t.children],n=()=>Math.round(t.scrollLeft/t.clientWidth);let o=-1;
let c=0,z=0;const go=i=>{c=(i+s.length)%s.length;t.scrollTo({left:c*t.clientWidth,behavior:Math.abs(c-n())>2?'instant':'smooth'})},sh=()=>{const i=n();clearTimeout(z);z=setTimeout(()=>c=n(),180);if(i!==o){o=i;a.forEach((b,k)=>b.classList.toggle('on',k===i));s.forEach((b,k)=>b.classList.toggle('on',k===i))}};
t.addEventListener('scroll',sh,{passive:true});addEventListener('resize',sh);sh();a.forEach((b,i)=>b.onclick=()=>go(i));g.querySelectorAll('.ar').forEach((b,k)=>b.onclick=()=>go(c+(k?1:-1)));
g.querySelectorAll('.fig').forEach(b=>b.onclick=()=>{const m=b.children;if(m.length>1)b.dataset.p=((+b.dataset.p||0)+1)%3;b.classList.remove('hop');b.offsetWidth;b.classList.add('hop')})});
{const v=[...document.querySelectorAll('video')],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;if(!calm&&'IntersectionObserver'in window){const o=new IntersectionObserver(l=>l.forEach(e=>{const m=e.target;if(e.isIntersecting)m.play().catch(()=>m.parentNode.classList.add('stoi'));else m.pause()}),{threshold:.35});v.forEach(m=>o.observe(m))}
const p=m=>{m.poster=m.dataset.poster};if('IntersectionObserver'in window){const q=new IntersectionObserver(l=>l.forEach(e=>{if(e.isIntersecting){p(e.target);q.unobserve(e.target)}}),{rootMargin:'100%'});v.forEach(m=>q.observe(m))}else v.forEach(p);v.forEach(m=>{const f=m.parentNode.classList;if(calm)f.add('stoi');m.onplay=()=>f.remove('stoi');m.onpause=()=>f.add('stoi')});v.forEach(m=>m.onclick=()=>m.paused?m.play():m.pause())}
document.querySelectorAll('.rw').forEach(w=>{const r=w.querySelector('.row'),a=[...w.querySelectorAll('.ar')],f=()=>a.forEach(b=>b.hidden=r.scrollWidth<=r.clientWidth+4);a.forEach((b,k)=>b.onclick=()=>r.scrollBy({left:(k?.8:-.8)*r.clientWidth,behavior:'smooth'}));addEventListener('resize',f);f()});
document.querySelectorAll('.row').forEach(r=>{let x=null,s=0,d=0;r.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'){x=e.clientX;s=r.scrollLeft;d=1}});addEventListener('pointermove',e=>{if(d){r.style.scrollSnapType='none';r.scrollLeft=s-(e.clientX-x)}});addEventListener('pointerup',()=>{if(d){d=0;r.style.scrollSnapType=''}});r.addEventListener('dragstart',e=>e.preventDefault())})</script>"""

def row(w, s):
	return '<div class="rw"><button class="ar" aria-label="%s"></button><div class="row">%s</div><button class="ar" aria-label="%s"></button></div>' % (w["prev"], s, w["next"])

def film(o, l, n, alt):
	"""A silent looping clip with its first picture; nothing at all until the file is there."""
	f = next((x for x in ("%s_%s" % (n, l), n) if os.path.exists(o("film", x + ".mp4"))), "")
	return '<div class="film"><video src="film/%s.mp4" data-poster="film/%s.webp" width="720" height="1280" muted loop playsinline preload="none" aria-label="%s"></video></div>' % (f, f, alt) if f else ""

def pages(t, l, head, foot, o):
	w = T[l]
	css = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "wizzzrd.css"), encoding="utf-8").read()
	b = head(t, l, "WIZZZRD: %s" % (w["tag"][0].lower() + w["tag"][1:]), w["desc"], w["page"], w["pageo"], "wizzzrd-share").replace("</head><body>", META % w["page"] + "<style>%s</style></head><body class=\"wzp\">" % css)
	demo = os.path.exists(o("wizzzrd-demo", "index.html"))
	go = '<div class="go">%s</div>' % ('<a class="plate" href="wizzzrd-demo/?%s">%s</a><span>%s</span>' % (l, w["demo"], w["full"]) if demo else '<b class="plate">%s</b>' % t["soon"])
	b += '<main><div class="top">%s<h1 aria-label="WIZZZRD"><img src="img/wizzzrd-logo.webp" alt=""></h1>%s<p>%s</p></div>\n' % (ART % (w["keyalt"], ' fetchpriority="high"'), go, w["tag"])
	b += '<section class="how"><div class="in">%s</div></section>\n' % "".join('<article>%s<div><h2>%s</h2><p>%s</p></div></article>' % (film(o, l, n, h), h, p) for n, h, p in w["how"])
	b += '<section class="els"><div class="in"><h2>%s</h2><div>%s</div></div></section>\n' % (w["el"], "".join('<figure><img src="img/wizzzrd-el%d.webp" alt="" loading="lazy"><figcaption>%s</figcaption></figure>' % (i, n) for i, n in enumerate(w["els"])))
	shots = "".join('<img src="img/wizzzrd-shot%s-%s.webp" width="720" height="1280" loading="lazy" alt="%s">' % (n, l, a) for n, a in zip(SHOTS, w["alt"]) if os.path.exists(o("img", "wizzzrd-shot%s-%s.webp" % (n, l))))
	b += '<section class="look"><h2>%s</h2>%s</section>\n' % (w["shots"], row(w, shots)) if shots else ""
	b += gallery(w, w["mages"], MAGES[l])
	lands = "".join('<figure><img src="img/wizzzrd-land-%s.webp" width="780" height="1040" loading="lazy" alt=""><figcaption>%s</figcaption></figure>' % (n, a) for n, a in zip(LANDS, w["landn"]) if os.path.exists(o("img", "wizzzrd-land-%s.webp" % n)))
	b += '<section class="lands"><h2>%s</h2>%s</section>\n' % (w["lands"], row(w, lands)) if lands else ""
	b += gallery(w, w["mon"], MONSTERS[l], "mon")
	b += '<section class="exam"><div class="in"><div><div class="desk"><img src="img/wizzzrd-committee.webp" width="1180" height="697" loading="lazy" alt=""><h2>%s</h2></div><p>%s</p></div>%s</div></section>\n' % (w["exam"], w["examp"], film(o, l, "boss", w["exam"]))
	b += '<section class="end"><img src="img/wizzzrd-rope.webp" width="620" height="941" loading="lazy" alt=""><h2>%s</h2>%s<p><a href="mailto:%s">%s</a></p></section></main>\n' % (w["end"], go, MAIL, MAIL)
	open(o(w["page"]), "w", encoding="utf-8", newline="\n").write(b + JS + foot(t, True, w["priv"]))
	out, li = [], False
	for k, s in POLICY[l]:
		if (k == "li") != li:
			li = k == "li"; out.append("<ul>" if li else "</ul>")
		out.append("<%s>%s</%s>" % (k, s.replace("@", '<a href="mailto:%s">%s</a>' % (MAIL, MAIL)), k))
	open(o(w["priv"]), "w", encoding="utf-8", newline="\n").write(head(t, l, t["policy"] + " – WIZZZRD", t["policy"] + ": WIZZZRD, Hoshibit.", w["priv"], w["privo"], "wizzzrd-share") + '<main class="text"><div class="in">%s</div></main>\n' % "\n".join(out) + foot(t, True, w["priv"]))
