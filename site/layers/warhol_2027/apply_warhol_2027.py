"""Margin Wars 2027 Warhol Visual System + War Stories Hub & Story #1.
Idempotent layer; runs LAST on site_calm.
"""
import json
import pathlib
import re
import shutil

from bs4 import BeautifulSoup

H = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path("@MW_ROOT@/site_calm")
rd = lambda p: p.read_text()

def wr(p: pathlib.Path, s: str):
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists() or p.read_text() != s:
        p.write_text(s)

# 1. Copy CSS and Warhol assets
wr(ROOT / "assets/warhol2027.css", rd(H / "warhol2027.css"))
warhol_dir = ROOT / "assets/warhol"
warhol_dir.mkdir(parents=True, exist_ok=True)
for f in sorted((H / "assets").iterdir()):
    if f.is_file():
        dst = warhol_dir / f.name
        if not dst.exists() or dst.read_bytes() != f.read_bytes():
            shutil.copy2(f, dst)

CSS_LINK = '<link data-warhol-2027="" href="/assets/warhol2027.css" rel="stylesheet"/>'

def ensure_css_last(html_s: str) -> str:
    html_s = html_s.replace(CSS_LINK, "")
    head_end = html_s.find("<body")
    head = html_s[:head_end]
    links = list(re.finditer(r'<link\b[^>]*rel="stylesheet"[^>]*>', head))
    if not links:
        raise SystemExit("warhol_2027: no stylesheet link found")
    i = links[-1].end()
    return html_s[:i] + CSS_LINK + html_s[i:]

def ensure_nav_war_stories(html_s: str, active: bool = False) -> str:
    if 'href="/war-stories/"' in html_s:
        return html_s
    link = '<a class="nm-inline" aria-current="page" href="/war-stories/">War Stories</a>' if active else '<a class="nm-inline" href="/war-stories/">War Stories</a>'
    # Insert right after Briefing link in nav
    return re.sub(
        r'(<a[^>]*href="(?:writing\.html|/writing)"[^>]*>Briefing</a>)',
        r'\1' + link,
        html_s,
        count=1,
    )

# 2. Update Homepage (index.html)
HOME_HERO = (
    '<!--w27-home-hero-->'
    '<section class="hero" data-w27="home">'
    '<div class="w27-hero-grid">'
    '<div class="w27-hero-copy">'
    '<p class="w27-eyebrow">THE MARGIN WARS · 2027 FIELD MANUAL</p>'
    '<h1>Nobody loses margin on the rate. You lose it in the line items nobody owns.</h1>'
    '<p class="w27-lede">We find the line items eating your payment margin, rank them by basis points, and give each one an owner—across US, UK/EU, Africa, and APAC.</p>'
    '<div class="w27-hero-btns">'
    '<a class="w27-btn-primary" href="contact.html">Bring us a margin problem</a>'
    '<a class="w27-btn-outline" data-mk-content="index-hero-briefing" href="contact.html?topic=briefing&amp;utm_source=themarginwars.com&amp;utm_medium=website&amp;utm_campaign=always-on&amp;utm_content=index-hero-briefing#contact-form">Request an invitation to the Briefing</a>'
    '</div>'
    '</div>'
    '<figure class="w27-frame">'
    '<span class="w27-frame-box">'
    '<picture>'
    '<source srcset="/assets/warhol/home-hero-quad.webp" type="image/webp"/>'
    '<img alt="Warhol silkscreen quad of real payments mechanics: authorization slips, rubber stamp, open reconciliation ledger, and EMV card with terminal" decoding="async" height="900" src="/assets/warhol/home-hero-quad.jpg" width="900"/>'
    '</picture>'
    '</span>'
    '<figcaption>PLATE 01 · AUTH, DISPUTES, LEDGER &amp; CAPTURE</figcaption>'
    '</figure>'
    '</div>'
    '</section>'
    '<!--/w27-home-hero-->'
)

HOME_WS_BAND = (
    '<!--w27-home-ws-->'
    '<section aria-labelledby="w27-ws-h" class="w27-section w27-paper">'
    '<div class="w27-inner">'
    '<p class="w27-kicker">NEW FOR 2027 · WAR STORIES</p>'
    '<h2 id="w27-ws-h">Field dispatches from the payments P&amp;L</h2>'
    '<article class="w27-feat-card">'
    '<div class="w27-feat-media">'
    '<picture>'
    '<source srcset="/assets/warhol/war-story-1-diptych.webp" type="image/webp"/>'
    '<img alt="Warhol silkscreen diptych: open reconciliation ledger on Sky and rubber stamp with settlement slip on Magenta" decoding="async" height="496" loading="lazy" src="/assets/warhol/war-story-1-diptych.jpg" width="1000"/>'
    '</picture>'
    '</div>'
    '<div class="w27-feat-body">'
    '<div class="w27-tags">'
    '<span class="w27-tag">WAR STORY 01</span>'
    '<span class="w27-tag w27-tag-sky">ROUTING &amp; FX</span>'
    '<span class="w27-tag w27-tag-coral">US &amp; EU GLOBAL</span>'
    '</div>'
    '<h3>When the Rail Roadmap Slips, Don&#39;t Let It Sink the Margin Plan</h3>'
    '<p>When a planned debit routing rail slipped mid-year and blew an eight-figure hole through the operating plan, we decoupled the P&amp;L from network timelines and recovered the entire gap inside our existing US and EU global merchant book.</p>'
    '<div class="w27-hero-btns">'
    '<a class="w27-btn-primary" href="/war-stories/when-the-rail-roadmap-slips">Read War Story 01 →</a>'
    '<a class="w27-btn-dark" href="/war-stories/">Browse all War Stories</a>'
    '</div>'
    '</div>'
    '</article>'
    '</div>'
    '</section>'
    '<!--/w27-home-ws-->'
)

idx_p = ROOT / "index.html"
idx_s = rd(idx_p)
idx_s = ensure_css_last(idx_s)
idx_s = ensure_nav_war_stories(idx_s)

if "<!--w27-home-hero-->" in idx_s:
    idx_s = re.sub(r'<!--w27-home-hero-->.*?<!--/w27-home-hero-->', HOME_HERO, idx_s, count=1, flags=re.S)
else:
    idx_s = re.sub(r'<section class="hero">.*?</section>', HOME_HERO, idx_s, count=1, flags=re.S)

if "<!--w27-home-ws-->" in idx_s:
    idx_s = re.sub(r'<!--w27-home-ws-->.*?<!--/w27-home-ws-->', HOME_WS_BAND, idx_s, count=1, flags=re.S)
else:
    idx_s = idx_s.replace("<!--/w27-home-hero-->", "<!--/w27-home-hero-->" + HOME_WS_BAND, 1)

wr(idx_p, idx_s)

# 3. Update Writing / Briefing (writing.html)
WRITING_HERO = (
    '<!--w27-writing-hero-->'
    '<section class="ihero ih-pl" data-w27="writing">'
    '<div class="w27-hero-grid">'
    '<div class="w27-hero-copy">'
    '<p class="w27-eyebrow">INVITE-ONLY · MONTHLY TACTIC</p>'
    '<h1>The Margin Wars Briefing</h1>'
    '<p class="w27-lede">One tactic a month you can run on Monday. About 150 senior payments operators. Free, by invitation.</p>'
    '<div class="w27-hero-btns">'
    '<a class="w27-btn-primary" href="contact.html?topic=briefing#contact-form">Request an invitation</a>'
    '<a class="w27-btn-outline" href="/war-stories/">Read public War Stories</a>'
    '</div>'
    '</div>'
    '<figure class="w27-frame">'
    '<span class="w27-frame-box">'
    '<picture>'
    '<source srcset="/assets/warhol/writing-briefing-split.webp" type="image/webp"/>'
    '<img alt="Warhol silkscreen split of EMV card, POS terminal and receipt roll on Sky beside a silicon payment processor chip on Coral" decoding="async" height="900" src="/assets/warhol/writing-briefing-split.jpg" width="900"/>'
    '</picture>'
    '</span>'
    '<figcaption>PLATE 02 · CARD TERMINAL &amp; PROCESSOR SILICON</figcaption>'
    '</figure>'
    '</div>'
    '</section>'
    '<!--/w27-writing-hero-->'
)

WRITING_WS_CALLOUT = (
    '<!--w27-writing-ws-->'
    '<section aria-labelledby="w27-wr-ws-h" class="w27-section w27-paper">'
    '<div class="w27-inner">'
    '<p class="w27-kicker w27-k-coral">PUBLIC FIELD DISPATCHES</p>'
    '<h2 id="w27-wr-ws-h">Want to see how we write before requesting an invite?</h2>'
    '<p style="max-width:60ch;margin:0 0 24px 0;color:#4A5560;font:400 17px/1.6 \'Schibsted Grotesk\',system-ui,sans-serif;">Start with our public War Stories hub—anonymized cross-market playbooks grounded in real payments P&amp;L mechanics.</p>'
    '<div class="w27-hero-btns">'
    '<a class="w27-btn-primary" href="/war-stories/when-the-rail-roadmap-slips">Read War Story 01 →</a>'
    '<a class="w27-btn-dark" href="/war-stories/">Open War Stories Hub</a>'
    '</div>'
    '</div>'
    '</section>'
    '<!--/w27-writing-ws-->'
)

wr_p = ROOT / "writing.html"
wr_s = rd(wr_p)
wr_s = ensure_css_last(wr_s)
wr_s = ensure_nav_war_stories(wr_s)

if "<!--w27-writing-hero-->" in wr_s:
    wr_s = re.sub(r'<!--w27-writing-hero-->.*?<!--/w27-writing-hero-->', WRITING_HERO, wr_s, count=1, flags=re.S)
else:
    wr_s = re.sub(r'<section class="ihero ih-pl">.*?</section>', WRITING_HERO, wr_s, count=1, flags=re.S)

if "<!--w27-writing-ws-->" in wr_s:
    wr_s = re.sub(r'<!--w27-writing-ws-->.*?<!--/w27-writing-ws-->', WRITING_WS_CALLOUT, wr_s, count=1, flags=re.S)
else:
    wr_s = wr_s.replace('<nav aria-label="Next" class="nextp">', WRITING_WS_CALLOUT + '<nav aria-label="Next" class="nextp">', 1)

wr(wr_p, wr_s)

# 4. Extract canonical header and footer from writing.html for /war-stories/ pages
soup_wr = BeautifulSoup(wr_s, "html.parser")
hdr = soup_wr.find("header")
ftr = soup_wr.find("footer")
header_html = str(hdr)
# Fix relative links in header to root-relative so they work cleanly from /war-stories/
for rel, ab in [
    ('href="index.html"', 'href="/index.html"'),
    ('href="about.html"', 'href="/about.html"'),
    ('href="advisory.html"', 'href="/advisory.html"'),
    ('href="fractional.html"', 'href="/fractional.html"'),
    ('href="speaking.html"', 'href="/speaking.html"'),
    ('href="writing.html"', 'href="/writing.html"'),
    ('href="arcade.html"', 'href="/arcade.html"'),
    ('href="warroom.html"', 'href="/warroom.html"'),
    ('href="contact.html"', 'href="/contact.html"'),
    ('src="assets/', 'src="/assets/'),
]:
    header_html = header_html.replace(rel, ab)
header_html = header_html.replace(' aria-current="page"', "")
header_html = header_html.replace('class="nm-inline" href="/war-stories/">War Stories</a>', 'class="nm-inline" aria-current="page" href="/war-stories/">War Stories</a>')

footer_html = str(ftr)
for rel, ab in [
    ('href="speaking.html', 'href="/speaking.html'),
    ('href="fractional.html', 'href="/fractional.html'),
    ('href="contact.html', 'href="/contact.html'),
    ('href="privacy.html', 'href="/privacy.html'),
    ('href="writing.html', 'href="/writing.html'),
]:
    footer_html = footer_html.replace(rel, ab)

HEAD_SHARED = (
    '<meta charset="utf-8"/>'
    '<meta content="width=device-width,initial-scale=1" name="viewport"/>'
    '<meta content="#101315" name="theme-color"/>'
    '<link href="/favicon.ico" rel="icon" sizes="any"/>'
    '<link href="/icon.svg" rel="icon" type="image/svg+xml"/>'
    '<link href="/apple-touch-icon.png" rel="apple-touch-icon"/>'
    '<link href="https://fonts.googleapis.com" rel="preconnect"/>'
    '<link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect"/>'
    '<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@600;900&amp;family=Archivo:wght@500;700;800&amp;family=Schibsted+Grotesk:wght@400..900&amp;family=Martian+Mono:wght@300..600&amp;display=swap" rel="stylesheet"/>'
    '<link href="/styles.css" rel="stylesheet"/>'
    '<link href="/assets/calm.css" rel="stylesheet"/>'
    '<link href="/assets/wk.css" rel="stylesheet"/>'
    '<link href="/assets/suite.css" rel="stylesheet"/>'
    '<link href="/assets/eval.css" rel="stylesheet"/>'
    '<link data-warhol-2027="" href="/assets/warhol2027.css" rel="stylesheet"/>'
    '<script defer="" src="/assets/mk.js"></script>'
)

# 5. Build War Stories Hub: site/src/war-stories/index.html
HUB_HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
{HEAD_SHARED}
<title>War Stories — The Margin Wars</title>
<meta content="Anonymized, operator-grade payments war stories from cross-market P&amp;Ls: routing, FX, billing engines, and post-processing controls. Tactics, not themes." name="description"/>
<link href="https://themarginwars.com/war-stories/" rel="canonical"/>
<meta content="website" property="og:type"/>
<meta content="The Margin Wars" property="og:site_name"/>
<meta content="War Stories — The Margin Wars" property="og:title"/>
<meta content="Anonymized, operator-grade payments war stories from cross-market P&amp;Ls. Tactics, not themes." property="og:description"/>
<meta content="https://themarginwars.com/war-stories/" property="og:url"/>
<meta content="https://themarginwars.com/assets/warhol/og-war-stories.png" property="og:image"/>
<meta content="1200" property="og:image:width"/>
<meta content="630" property="og:image:height"/>
<meta content="summary_large_image" name="twitter:card"/>
<meta content="War Stories — The Margin Wars" name="twitter:title"/>
<meta content="Anonymized, operator-grade payments war stories from cross-market P&amp;Ls. Tactics, not themes." name="twitter:description"/>
<meta content="https://themarginwars.com/assets/warhol/og-war-stories.png" name="twitter:image"/>
</head>
<body class="nm pg-war-stories">
<a class="skip" href="#main">Skip to content</a>
{header_html}
<main id="main" tabindex="-1">
<section class="w27-hero w27-theme-vc">
  <div class="w27-hero-grid">
    <div class="w27-hero-copy">
      <p class="w27-eyebrow">WAR STORIES · 2027 FIELD DISPATCHES</p>
      <h1>Real payments mechanics. Zero corporate fluff.</h1>
      <p class="w27-lede">Anonymized operator playbooks from cross-market processing books—covering routing slips, corridor FX, event-based billing, and post-processing crisis controls.</p>
      <div class="w27-hero-btns">
        <a class="w27-btn-primary" href="/war-stories/when-the-rail-roadmap-slips">Read War Story 01 →</a>
        <a class="w27-btn-outline" href="/contact.html?topic=briefing&amp;utm_source=themarginwars.com&amp;utm_medium=website&amp;utm_campaign=war-stories&amp;utm_content=hub-hero-briefing#contact-form">Request Briefing invite</a>
      </div>
    </div>
    <figure class="w27-frame">
      <span class="w27-frame-box">
        <picture>
          <source srcset="/assets/warhol/war-stories-hub-split.webp" type="image/webp"/>
          <img alt="Warhol silkscreen split in Violet and Coral showing EMV card, terminal and receipt roll beside a silicon payment processor chip" decoding="async" height="900" src="/assets/warhol/war-stories-hub-split.jpg" width="900"/>
        </picture>
      </span>
      <figcaption>EDITION 2027 · VIOLET + CORAL SILKSCREEN</figcaption>
    </figure>
  </div>
</section>

<section aria-labelledby="ws-featured-h" class="w27-section">
  <div class="w27-inner">
    <p class="w27-kicker">FEATURED DISPATCH</p>
    <h2 id="ws-featured-h">Now live</h2>
    <article class="w27-feat-card">
      <div class="w27-feat-media">
        <picture>
          <source srcset="/assets/warhol/war-story-1-diptych.webp" type="image/webp"/>
          <img alt="Warhol silkscreen diptych: open reconciliation ledger on Sky and rubber stamp with settlement slip on Magenta" decoding="async" height="496" loading="lazy" src="/assets/warhol/war-story-1-diptych.jpg" width="1000"/>
        </picture>
      </div>
      <div class="w27-feat-body">
        <div class="w27-tags">
          <span class="w27-tag">WAR STORY 01</span>
          <span class="w27-tag w27-tag-sky">ROUTING &amp; FX</span>
          <span class="w27-tag w27-tag-coral">US &amp; EU GLOBAL</span>
        </div>
        <h3>When the Rail Roadmap Slips, Don&#39;t Let It Sink the Margin Plan</h3>
        <p>How separating network enablement timelines from P&amp;L accountability closed an eight-figure in-year transaction-margin gap—by auditing corridor-level FX across US and EU global merchants without shipping a single new rail.</p>
        <div class="w27-hero-btns">
          <a class="w27-btn-primary" href="/war-stories/when-the-rail-roadmap-slips">Read the full dispatch →</a>
        </div>
      </div>
    </article>
  </div>
</section>

<section aria-labelledby="ws-q1-h" class="w27-section w27-paper">
  <div class="w27-inner">
    <p class="w27-kicker w27-k-coral">QUEUE · COMING IN Q1 2027</p>
    <h2 id="ws-q1-h">Next dispatches on the desk</h2>
    <div class="w27-grid-2">
      <article class="w27-card">
        <div>
          <p class="w27-card-num">WAR STORY 02 · BILLING &amp; VAS</p>
          <h3>The Billing Engine Is a Margin Engine</h3>
          <p>Fragmented legacy billing stacks leak eight figures of margin every year—not because rates are too low, but because add-on services like 3DS, network tokenization, and advanced fraud tools ship without real-time usage metering. How unified event-based billing turns unbilled features into repeatable margin.</p>
        </div>
        <div class="w27-card-foot">Coming January 2027 · Event-Based Metering</div>
      </article>
      <article class="w27-card">
        <div>
          <p class="w27-card-num">WAR STORY 03 · POST-PROCESSING CONTROLS</p>
          <h3>Anatomy of an Eight-Figure Account-Limitation Cascade</h3>
          <p>One account-limitation misfire on a Tier-1 global marketplace cascaded across funding, treasury, and bank-partner rails inside hours. The operator blueprint for pre-wired circuit breakers, bank-partner escalation paths, and single-threaded executive authority before merchant liquidity locks.</p>
        </div>
        <div class="w27-card-foot">Coming February 2027 · Treasury &amp; Risk Controls</div>
      </article>
    </div>
  </div>
</section>

<section aria-labelledby="ws-cta-h" class="w27-cta-band">
  <div class="w27-inner">
    <p class="w27-eyebrow">THE MARGIN WARS BRIEFING</p>
    <h2 id="ws-cta-h">Get one Monday-morning tactic a month</h2>
    <p>About 150 senior payments, pricing, and finance operators read the private monthly Briefing. No news, no sponsors, no employer or client data.</p>
    <div class="w27-hero-btns">
      <a class="w27-btn-primary" href="/contact.html?topic=briefing&amp;utm_source=themarginwars.com&amp;utm_medium=website&amp;utm_campaign=war-stories&amp;utm_content=hub-footer-briefing#contact-form">Request an invitation to the Briefing</a>
      <a class="w27-btn-outline" href="/arcade.html">Play Episode 6 in the Arcade</a>
    </div>
  </div>
</section>
</main>
{footer_html}
</body>
</html>
'''

wr(ROOT / "war-stories/index.html", HUB_HTML)

# 6. Build War Story #1: site/src/war-stories/when-the-rail-roadmap-slips.html
STORY1_HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
{HEAD_SHARED}
<title>When the Rail Roadmap Slips, Don&#39;t Let It Sink the Margin Plan — The Margin Wars</title>
<meta content="How separating network timelines from P&amp;L accountability closed an eight-figure in-year margin gap across US and EU global merchants—without shipping a single new rail." name="description"/>
<link href="https://themarginwars.com/war-stories/when-the-rail-roadmap-slips" rel="canonical"/>
<meta content="article" property="og:type"/>
<meta content="The Margin Wars" property="og:site_name"/>
<meta content="When the Rail Roadmap Slips, Don't Let It Sink the Margin Plan" property="og:title"/>
<meta content="How separating network timelines from P&amp;L accountability closed an eight-figure in-year margin gap across US and EU global merchants." property="og:description"/>
<meta content="https://themarginwars.com/war-stories/when-the-rail-roadmap-slips" property="og:url"/>
<meta content="https://themarginwars.com/assets/warhol/og-war-story-1.png" property="og:image"/>
<meta content="1200" property="og:image:width"/>
<meta content="630" property="og:image:height"/>
<meta content="summary_large_image" name="twitter:card"/>
<meta content="When the Rail Roadmap Slips, Don't Let It Sink the Margin Plan" name="twitter:title"/>
<meta content="How separating network timelines from P&amp;L accountability closed an eight-figure in-year margin gap across US and EU global merchants." name="twitter:description"/>
<meta content="https://themarginwars.com/assets/warhol/og-war-story-1.png" name="twitter:image"/>
</head>
<body class="nm pg-war-story">
<a class="skip" href="#main">Skip to content</a>
{header_html}
<main id="main" tabindex="-1">
<section class="w27-hero">
  <div class="w27-hero-grid w27-story-grid">
    <div class="w27-hero-copy">
      <a class="w27-back" href="/war-stories/">← All War Stories</a>
      <p class="w27-eyebrow">WAR STORY 01 · ROUTING &amp; FX · US &amp; EU GLOBAL</p>
      <h1>When the Rail Roadmap Slips, Don&#39;t Let It Sink the Margin Plan</h1>
      <p class="w27-lede">How separating network timelines from P&amp;L accountability closed an eight-figure in-year margin gap—without shipping a single new rail.</p>
    </div>
    <figure class="w27-frame">
      <span class="w27-frame-box w27-diptych">
        <picture>
          <source srcset="/assets/warhol/war-story-1-diptych.webp" type="image/webp"/>
          <img alt="Warhol silkscreen diptych: open reconciliation ledger on Sky beside a rubber stamp and settlement slip on Magenta" decoding="async" height="496" src="/assets/warhol/war-story-1-diptych.jpg" width="1000"/>
        </picture>
      </span>
      <figcaption>WAR STORY 01 · SKY + MAGENTA SILKSCREEN · LEDGER &amp; SETTLEMENT STAMP</figcaption>
    </figure>
  </div>
</section>

<section class="w27-section">
  <div class="w27-inner">
    <div class="w27-prose">
      <p class="w27-lead-p">Every payments P&amp;L has a favorite excuse: &ldquo;We&#39;ll make it up when the new rail ships.&rdquo;</p>
      <p>I learned the hard way why that is a trap.</p>
      <p>A few years ago, I owned an enterprise processing book with an aggressive in-year transaction-margin plan. A big piece of that plan depended on enabling PINless debit routing on a specific timeline. On paper, the math was clean: shift eligible debit volume onto lower-cost rails, capture the basis-point spread, bank the margin.</p>
      <p>Then the rail slipped.</p>
      <p>Not by a week—by enough to blow an eight-figure hole straight through the middle of the operating year. No new rail was coming to the rescue before Q4 closed.</p>
      <p>Most teams do one of two things when a platform dependency slips: they either re-forecast the year downward and point at the engineering roadmap, or they push sales to chase headline TPV at thin rates and hope volume hides the leak. Neither fixes margin.</p>

      <blockquote>We did something simpler: we separated the rail roadmap from the margin plan.</blockquote>

      <p>If you cannot change the pipes this quarter, you audit the margin already leaking inside the book you process today. We pulled the portfolio apart by corridor, cohort, and post-processing line item—looking for places where we were already carrying the risk and moving the volume, but leaving basis points on the table.</p>
      <p>We found it in <strong>FX across cross-border US and EU global merchants</strong>.</p>
      <p>Cross-border global commerce across the US and EU is a textbook margin-leakage arena: multi-currency checkout, high average ticket sizes, settlement mismatches, and FX spreads buried inside legacy pricing schedules nobody has touched in years. By re-examining corridor-level FX pricing and settlement alignment across those US and EU cross-border cohorts—without waiting on a single new network integration—we recovered the entire eight-figure gap inside the same operating year.</p>
      <p>Nobody loses margin on the headline rate. You lose it when a single slipped dependency freezes the whole P&amp;L—and you forget to look at the basis points already sitting inside your existing portfolio.</p>
    </div>

    <aside aria-labelledby="ws1-play-h" class="w27-playbook">
      <p class="w27-kicker">MONDAY-MORNING PLAYBOOK</p>
      <h2 id="ws1-play-h">Four moves to run before your next rail slips</h2>
      <div class="w27-playbook-grid">
        <div class="w27-step">
          <p class="w27-step-n">01 · DECOUPLE</p>
          <h3>Separate the P&amp;L from the rail roadmap</h3>
          <p>Network enablement, bank integrations, and scheme certifications slip. If one delayed rail can sink your annual margin plan, you do not have a margin plan—you have a dependency list.</p>
        </div>
        <div class="w27-step">
          <p class="w27-step-n">02 · AUDIT THE BOOK</p>
          <h3>Keep a ranked bench of recoverable margin</h3>
          <p>Before asking engineering for new build, audit three lines that rarely need new pipes: corridor-level FX spreads, unbilled value-added services (3DS, network tokens, fraud tools), and qualification downgrade buckets.</p>
        </div>
        <div class="w27-step">
          <p class="w27-step-n">03 · GRANULARITY</p>
          <h3>Price by corridor and cohort, not averages</h3>
          <p>A portfolio-wide basis-point average hides the exact US and EU cross-border flows where settlement complexity is eating your spread—or where you have real pricing power.</p>
        </div>
        <div class="w27-step">
          <p class="w27-step-n">04 · SPEED</p>
          <h3>Own the miss the week it happens</h3>
          <p>The week a rail slips is the week you pivot to the recovery lever. Waiting a quarter to see if the timeline recovers burns the only runway you have.</p>
        </div>
      </div>
    </aside>
  </div>
</section>

<section aria-labelledby="ws1-next-h" class="w27-section w27-paper">
  <div class="w27-inner">
    <p class="w27-kicker w27-k-coral">NEXT STEPS</p>
    <h2 id="ws1-next-h">Keep going</h2>
    <div class="w27-grid-2">
      <article class="w27-card">
        <div>
          <p class="w27-card-num">THE BRIEFING · INVITE-ONLY</p>
          <h3>Request an invitation to the monthly Briefing</h3>
          <p>One Monday-morning tactic a month for about 150 senior payments, pricing, and finance operators across US, UK/EU, Africa, and APAC.</p>
        </div>
        <div>
          <a class="w27-btn-primary" href="/contact.html?topic=briefing&amp;utm_source=themarginwars.com&amp;utm_medium=website&amp;utm_campaign=war-stories&amp;utm_content=story1-briefing#contact-form">Request an invitation →</a>
        </div>
      </article>
      <article class="w27-card">
        <div>
          <p class="w27-card-num">THE ARCADE · EPISODE 6 OPENS JAN 4</p>
          <h3>Test your instincts in the Margin Wars Arcade</h3>
          <p>Play the live payments tactics episodes—from interchange downgrades to cross-border routing—and benchmark your score against fellow operators.</p>
        </div>
        <div>
          <a class="w27-btn-dark" href="/arcade.html">Open the Arcade →</a>
        </div>
      </article>
    </div>
  </div>
</section>
</main>
{footer_html}
</body>
</html>
'''

wr(ROOT / "war-stories/when-the-rail-roadmap-slips.html", STORY1_HTML)


# 8. Refresh assistant knowledge snapshot so it matches the final site_calm state
knowledge = []
for name in ("index", "about", "advisory", "fractional", "speaking", "writing", "contact"):
    page = BeautifulSoup((ROOT / (name + ".html")).read_text(), "html.parser").select_one("main")
    for el in page.select("script,style,template"):
        el.decompose()
    text = "\n".join(t.strip() for t in page.stripped_strings)
    knowledge.append("=== PAGE: " + name + " ===\n" + text)
for slug, rel in [("war-stories", "war-stories/index.html"), ("war-story-01", "war-stories/when-the-rail-roadmap-slips.html")]:
    page = BeautifulSoup((ROOT / rel).read_text(), "html.parser").select_one("main")
    for el in page.select("script,style,template"):
        el.decompose()
    text = "\n".join(t.strip() for t in page.stripped_strings)
    knowledge.append("=== PAGE: " + slug + " ===\n" + text)
kp = pathlib.Path("@MW_ROOT@/review_deploy/functions/api/_knowledge.js")
payload = "export default " + json.dumps("\n\n".join(knowledge)) + ";\n"
if not kp.exists() or kp.read_text() != payload:
    kp.write_text(payload)

print("warhol_2027: applied cleanly")

# Register the new War Stories routes so the browser gates (routes.json) cover them.
import json as _json
_rp = H / "routes.json"
if not _rp.exists():
    _rp = H.parent / "normalize_suite" / "routes.json"
_routes = _json.loads(_rp.read_text())
_known = {r["file"] for r in _routes}
for _rel in ("war-stories/index.html", "war-stories/when-the-rail-roadmap-slips.html"):
    if _rel not in _known:
        _s = BeautifulSoup((ROOT / _rel).read_text(), "html.parser")
        _routes.append({"file": _rel, "route": "/" + (_rel[:-10] if _rel.endswith("index.html") else _rel[:-5]), "family": "war-stories", "controls": len(_s.select("button,input,select,summary")), "links": len(_s.select("a[href]"))})
_routes.sort(key=lambda r: r["file"])
_rp.write_text(_json.dumps(_routes, indent=2))
