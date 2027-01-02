"""Rebuild only the studio's pages (index.html, pl.html, style.css) and the pages of the JS games (WIZZZRD, Rug Bubble), without the copy of the
Monsters vs Towers repo that build.py needs. Its pages, pictures and policy in docs/ stay as they are.

  python studio_only.py [--mock <folder>]

It runs the parts of build.py that need no game copy (logo, CSS, texts, head/foot, the studio page), so the two can never drift apart.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(ROOT, "build.py"), encoding="utf-8").read().split("\n")
find = lambda p: next(i for i, s in enumerate(src) if s.startswith(p))
OUT = sys.argv[sys.argv.index("--mock") + 1] if "--mock" in sys.argv else os.path.join(ROOT, "docs")
sys.path.insert(0, ROOT)
ns = dict(__file__=os.path.join(ROOT, "build.py"), __name__="studio_only")
head = "\n".join(src[:find("GAME = ")] + ['OUT = %r' % OUT, 'MAIL = "contact@hoshibit.com"', 'DEMO = "monsters-vs-towers-demo/"',
	"import wizzzrd as WZ", "import rugbubble as RB", "o = lambda *p: os.path.join(OUT, *p)"])
exec(head, ns)
exec("\n".join(src[find("STAR = "):find("helps = ")]), ns)
loop = src[find("for i, l in enumerate"):]
body = [s for s in loop[:next(i for i, s in enumerate(loop) if "monsters-vs-towers" in s or 'b = head(t, l, "Monsters' in s)]
	if not re.search(r"\bd = |\bbl = |\bfaq = ", s)]
exec("\n".join(body + ["	WZ.pages(t, l, head, foot, o)", "	RB.pages(t, l, head, foot, o)"]), ns)
ns["WZ"].pictures(ROOT, OUT); ns["RB"].pictures(ROOT, OUT)
print("studio, WIZZZRD and Rug Bubble written to", OUT)
