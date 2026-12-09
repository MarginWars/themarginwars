# The Margin Wars: marketing instrumentation

Last updated 25 Nov 2026, 8:15 PM PT. Ready for AI-run campaigns; **no campaign, post, ad or outreach runs without Avi's explicit go.** Soft launch stays.

## 1. Attribution (UTM capture)

- `assets/mk.js` (source `marketing/mk.js`), loaded deferred on every page. First-party, **cookieless, sessionStorage only**, no third-party pixels or tags.
- Per browser session it keeps `first` and `last` touch: `source, medium, campaign, content, term` (from `utm_*`), `referrer` (external host only, never the full URL), `landing` path, `at`. A new touch is recorded when a page is opened with UTM tags or from another site.
- The Contact / Briefing form and the assistant escalation send it as `attribution`; it is sanitised server-side and stored with the submission (D1 `submissions.attribution`, KV record `attribution`).
- Limitation by design: "first touch" is first in the session (sessionStorage), not across visits.
- Active on themarginwars.com only, and never in automated browsers (`navigator.webdriver`: Lighthouse, test runners). Dev and previews send nothing unless opened once with `?mk_test=1` (QA).

## 2. Conversion events (server-side aggregates)

Table `mk_daily` in the environment's D1 (`CONTACT_DB`): one counter per `(day UTC, page, campaign, source, medium, event)`. No IP, no user agent, no visitor id.

Per-post counts: `mk_daily_content` has the same counters plus `content` (the `utm_content` post slug on visits; the CTA placement on clicks when the link carries `utm_content` or `data-mk-content`; `(none)` when untagged). `mk_daily` is unchanged. Migration: `site/migrations/0001_mk_daily_content.sql`. `/api/mk/report` returns it as `by_content`.

| Event | Counted by | When |
|---|---|---|
| `visit` | `/api/ev` (beacon) | first page view of a session |
| `cta_contact` | `/api/ev` | click on any link to /contact |
| `cta_briefing` | `/api/ev` | click on a Briefing invitation link (`/contact?topic=briefing`). Home placements: `index-top-briefing` (strip above the hero) and `index-hero-briefing` (existing hero button), via `data-mk-content` / the link's `utm_content`. |
| `out_substack`, `out_linkedin` | `/api/ev` | outbound click |
| `game_start` | `/api/ev` | Season 1 episode game is shown unlocked (7 Dec 2026: the first question is now on screen at page load, so this is an impression, not an interaction). Once per browser session per page. |
| `game_first_answer` | `/api/ev` | Visitor answers the first question (a timeout does not count). `content` = the question id answered first (`ic01` on `/ep1`, `fx01` on `/ep3`). Once per browser session per page. Start rate = `game_first_answer / game_start` (`first_answer_rate` in the report), or `game_first_answer / visits` per page. |
| `game_complete` | `/api/ev` | Player finishes every question in the episode, whether or not they cleared. Once per session per page. |
| `game_rank` | `/api/ev` | Player clears the episode and ranks up (Ep1 Recruit = 4 of 5; Ep2 Line Sergeant = 5 of 6). Once per session per page. Rank name is implied by the page (`/ep1`, `/ep2`). |
| `form_view` | `/api/ev` | Contact form is on screen. Once per browser session per page. |
| `form_start` | `/api/ev` | First interaction with the form (focus or input). Once per session per page. |
| `form_error` | `/api/ev` | First validation, human-check or server error on the form. Once per session per page. |
| `form_submit` | `/api/ev` | Client posts a request to `/api/contact` after local checks pass. Once per session per page. Does not mean it was stored. |
| `form_contact`, `form_briefing` | `/api/contact` | stored submission (server-side only; `/api/ev` refuses these and `form_escalation`) |
| `form_escalation` | `/api/escalate` | stored escalation |

Bots (UA match) are dropped; `/api/ev` is rate limited per IP. Test submissions are not counted unless tagged with a `qa-*` campaign; `qa-*` rows are hidden from the report by default.

### Game-first episode pages (7 Dec 2026)

`/ep1` to `/ep9` open with the first question of that episode's own game. The end of every game (cleared or not) shows one CTA, **"Bring one number: book a Teardown."**, linking to `contact.html?topic=teardown#contact-form` (the existing Margin Teardown topic; the form heading reads "Book a Teardown").

- The CTA is an internal link, so it carries no `utm_*` (that would replace the visitor's last-touch source). Its slot is `data-mk-content="ep<N>-game-end"`, which `mk.js` records on the `cta_contact` click as `content`.
- After that click, `mk.js` holds the slot in `sessionStorage` (`tmw_slot`) and attaches it as `content` to the client-side `form_view`, `form_start`, `form_error` and `form_submit` events, so `by_content` shows episode-end CTA to form start per episode. The stored-submission counters (`form_contact`, `form_briefing`) are unchanged.
- Funnel for one episode in `by_content` / `by_page`: `game_start` (shown) > `game_first_answer` (content = question) > `game_complete` > `game_rank` (cleared) > `cta_contact` (`ep<N>-game-end`) > `form_start` (`ep<N>-game-end`).
- Episode gating: the "clear the previous episode first" lock is now opt-in (`data-gate` on the game section); the opens-on date lock is unchanged.

## 3. Link registry and tagging convention

Registry: `marketing/links.csv` (id, destination, utm_*, url, owner, status, created, notes). Mint every campaign or outbound link from it:

```bash
python3 marketing/mint_link.py --dest https://themarginwars.com/advisory --source linkedin --medium social --campaign 2026-11-teardown --content post-1
python3 marketing/mint_link.py --list
```

Convention (the script enforces it):

- lowercase, `a-z 0-9 - . _` only; no spaces, no personal data, no client names.
- `utm_source` = where the click happens: `linkedin`, `substack`, `x`, `email`, `slack`, `themarginwars.com` (own site), a partner's domain.
- `utm_medium` ∈ `website, social, email, newsletter, referral, paid-social, cpc, display, partner, event, qr, chat`.
- `utm_campaign` = `yyyy-mm-<theme>` for campaigns (e.g. `2026-11-teardown`); `always-on` for permanent links; `visitor-share` for share buttons; `qa-*` reserved for tests.
- `utm_content` = placement or creative (`post-1`, `footer`, `<page>-<slot>`); `utm_term` only for paid keywords.
- Ids: `<campaign>-<source>-<content>`; site rows `site-<page>-<slot>-<dest>` are generated by the build.

The build (`marketing/apply_marketing.py`) rewrites every outbound LinkedIn/Substack link on the site from the registry (`utm_source=themarginwars.com&utm_medium=website&utm_campaign=always-on&utm_content=<page>-<slot>`) and tags LinkedIn share buttons (`visitor-share`). JSON-LD `sameAs` URLs stay canonical (untagged) on purpose.

## 4. Campaign landing-page template

`marketing/landing/make_landing.py SPEC.json [--out DIR]` renders an on-brand page (live site shell, nav, footer, plate art, statband, four-step route, CTA to the Contact form with a pre-selected topic). Example spec: `marketing/landing/example.json`; previews `marketing/landing/preview_d.png`, `preview_m.png`. Pages are `noindex` and not in the sitemap. Four stats and four steps are required (keeps the grids symmetric). **No campaign page is published**; publishing means writing into `site_calm/lp/`, running build.sh, dev QA, then production — each needs Avi's go.

## 5. Report (machine-readable, auth only)

`GET https://themarginwars.com/api/mk/report?from=YYYY-MM-DD&to=YYYY-MM-DD[&include_qa=1]` with header `authorization: Bearer <MK_REPORT_TOKEN>` (401 without it; never public, noindex, no-store). Dev has its own token. Returns JSON: `by_day_campaign`, `by_campaign`, `by_page`, `by_content`, `by_source` and `totals`, each with `visits`, `conversions`, `by_form`, `cta`, `games` (`game_start`, `game_complete`, `game_rank`), `funnel` (`form_view`, `form_start`, `form_error`, `form_submit`), `conversion_rate` (= conversions / visits), `game_completion_rate` (= game_complete / game_start) and `form_submit_rate` (= form_submit / form_view). Days are UTC. Daily 6 PM PT metrics (`ledger/metrics`) already pull this report, so episode starts, completions and rank-ups show up there once the events are live on production. For a routine:

```bash
curl -s -H "authorization: Bearer $R" "https://themarginwars.com/api/mk/report?from=$(date -u -d yesterday +%F)&to=$(date -u -d yesterday +%F)"
```

Report aggregates only. Never post submission contents anywhere public; public #margin-wars-ops gets totals only.

## 6. Share metadata

Every page: canonical (production URL), unique title and description, OG + Twitter `summary_large_image`, JSON-LD (Organization with logo, slogan, sameAs Substack + LinkedIn page; members Avi and Anitha by first name only, Avi's public LinkedIn; WebSite, WebPage or Article). Default social image `assets/brand/og-default.png` (logo C, pink-rule wordmark, six-colour band, tagline); feed items use their own branded cards. No private facts.

## 7. Surfaces register

`marketing/surfaces.csv` (regenerate + live probe: `python3 marketing/make_surfaces.py`): every page, form, API, feed, the LinkedIn page, Substack, both Slack channels and the email sender, with URL, environment, what it collects, notification route, last status and last checked. X @MoneyInMotionAW is not Margin Wars-branded (it is "Ada Wren / Money in Motion"), so it is left out.

## Internal launch, Nov 10 2026

10 Nov 2026, 4:45 PM PT. Avi asked to launch The Margin Wars internally. Soft launch stays: **no campaign, post, ad or outreach runs without Avi's explicit go.**

- First-party cookieless attribution (`assets/mk.js`), server-side conversion aggregates, the link registry, and `GET /api/mk/report` were already live and proven (unauthenticated report calls return 401; default report hides `qa-*` rows).
- Surfaces register last probed 10 Nov 2026, 11:40 AM PT (`marketing/surfaces.csv`): 89 sitemap pages returned 200, form endpoints returned the expected validation statuses, `/api/mk/report` returned 401 without auth, LinkedIn and Substack were recorded as live (Substack remains private and unlisted).
- No campaign landing page was published. No public marketing or PR was started as part of this internal launch.
- Daily ops remains scheduled for first run 11 Nov 2026 around 8 AM PT in #margin-wars-ops (aggregates and uptime only; never submission contents or visitor personal data).

## X (Twitter)

- Handle: @marginwars (<https://x.com/marginwars>), renamed from @themarginwars on 2026-11-11; same account (id 2116590583167037440), created Oct 31 2026.
- Login: from 1Password through Passwords & Vaults (email {{contact.email}}). Sign in only from the box Chrome profile "Margin Wars (clean)". Never sign in to x.com in the default shared Chrome profile, because other workflows use it. Type the handle by hand; the saved fill doesn't register on X's username field.
- Status: 0 posts, profile not set up yet (no avatar, banner or bio). Use for launch and narrative only after Avi's go.

## Game share flow (staged 11 Nov 2026, not live)

Built in `share_1111/` (layer `apply_share.py`, runs on a built copy, never on `site_calm`). **Not on production** until Avi approves a production deploy.

- Buttons on every game result card (Daily, Spot the Leak, Price the Deal, Pub Quiz, Tracewire, Season 1 episodes) and a "Share the Arcade" row on the hub.
- Links: `https://themarginwars.com/<game>?utm_source=<x|linkedin|copy|native>&utm_medium=social&utm_campaign=game-share&utm_content=<game>`. Registry rows `game-share-<source>-<game>` (60 rows, status `staged`). The older `visitor-share` rows stay for the live LinkedIn button until the switch.
- Events (cookieless, `/api/ev`): `share_x`, `share_linkedin`, `share_copy`, `share_native`, `share_card`, counted per page (= game). Needs `share_1111/deploy/functions/api/_mk.js` (CLIENT_EVENTS) promoted to `review_deploy/functions` with the release.
- Promote: add `python3 share_1111/apply_share.py site_dist` after `buildout/make_dist.py` in `build.sh`, copy the `_mk.js` change, set the `game-share-*` rows to `active`.
