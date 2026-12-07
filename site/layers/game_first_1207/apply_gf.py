"""Game-first episode pages (7 Dec 2026). Idempotent; runs LAST on site_calm.

Every Season 1 episode page (ep1..ep9) now opens with the playable first question of that episode's own game,
directly under a compact title band. The existing intro (opens-in countdown, format line, historical note),
the cliffhanger template and the fine print move below the game, unchanged. No copy is added or rewritten;
the end-of-game CTA and the events live in assets/games.js. Compact styling lives in assets/gamefirst.css.
"""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path("@MW_ROOT@/site_calm")
n = 0

def wr(p, s):
    global n
    if not p.exists() or p.read_text() != s:
        p.write_text(s)
        n += 1

def must(cond, msg):
    if not cond:
        raise SystemExit("game_first_1207: " + msg)

CSS_LINK = '<link data-game-first="" href="/assets/gamefirst.css" rel="stylesheet"/>'
wr(ROOT / "assets/gamefirst.css", (H / "gf.css").read_text())

# Original order: <section class="ihero">..</section> <div class="wrap"> beat, gm, epout, cliff template, fine </div>
# New order:      <section class="ihero"> h1, lede, gm </section> <div class="wrap"> epout, beat, cliff template, fine </div>
# The game sits inside the title band so the hero-to-section rhythm gate (64/96/120) is not asked to separate them.
HERO = re.compile(r'(<main id="main" tabindex="-1">(?:<template class="s1-lock".*?</template>)?<section class="ihero">.*?)(</section>)(<div class="wrap">)(<section class="beat">.*?</section>)(<section class="gm"[^>]*></section>)(<div aria-live="polite" id="epout"></div>)', re.S)
for i in range(1, 10):
    p = ROOT / f"ep{i}.html"
    must(p.exists(), f"ep{i}.html missing")
    s = o = p.read_text()
    # stylesheet: last among stylesheets, after eval.css
    s = s.replace(CSS_LINK, "")
    head = s[:s.find("<body")]
    last = list(re.finditer(r'<link\b[^>]*rel="stylesheet"[^>]*>', head))
    must(last, f"ep{i}: no stylesheet link")
    k = last[-1].end()
    s = s[:k] + CSS_LINK + s[k:]
    s = HERO.sub(lambda m: m.group(1) + m.group(5) + m.group(2) + m.group(3) + m.group(6) + m.group(4), s, count=1)
    must(re.search(r'<section class="ihero">.*?<section class="gm"[^>]*></section></section><div class="wrap"><div aria-live="polite" id="epout"></div><section class="beat">', s, re.S), f"ep{i}: game is not in the hero")
    if s != o:
        p.write_text(s)
        n += 1
print(f"game_first_1207: {n} file(s) changed")
