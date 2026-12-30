# Next Steps

_Regenerate this whenever something changes — it's a snapshot, not a hand-maintained log. Depth lives in [`Planning/`](Planning/)._

**Last generated:** 2026-09-09, from `Planning/dst-growth-strategy.md` (most recently edited, 2026-09-07), `Planning/dst-expansion-plan.md`, `README.md`, and `git log`.

## Current status

The site lives in this repo, `DhivanSTech/DhivanSTech.github.io`, since 30 Dec 2026.
The Pi sends prices and stock here, and `www` in Cloudflare points to
`dhivanstech.github.io`. Older copies of the site's code are out of date: clone this
one again.

Domain migration, Search Console, GA4, JSON-LD and sitemap/robots are done.
Every page has its own Google description (2026-12-28): 155 characters at most,
plain words, product name first. New products get the first sentences of their
Amazon text until someone writes a better one.
Product titles on the site are short (47 characters at most) so Google shows them
whole; new products get the first parts of their Amazon title.
Amazon links are plain, with no affiliate tag (owner, 2026-12-28). Amazon Attribution has a pilot ad group live
(one product, proving the mechanism) but isn't rolled out further. Two
buying guides are published. The "Tested by DST" trust badge is fully built
and used on one product so far, the round touch display board.

**⚠️ Contradiction found between the planning docs — flagged, not resolved:**
`Planning/dst-growth-strategy.md` §8 states its status table was "audited
against the actual repo on 2026-09-03," but `README.md` and git history show
a substantial list of engineering features from `Planning/dst-expansion-plan.md`
were already live **before** that date (committed 2026-09-01) and are
missing from the audit entirely: Pagefind site search (`/search/`), the
`/compare/` product comparison page, `/deals/` (price-drop tracking),
faceted shop filtering, the shoppable BOM include, series/tags navigation,
and a monthly auto-drafted
catalogue-digest PR. All of this is real and working per `README.md`'s own
"Trust and Commerce Surfaces" section and confirmed file/script presence —
it just isn't reflected in growth-strategy's backlog table, which tracks
content/business priorities (guides, trust-badge population, tutorials,
distribution) almost independently of the engineering layer. Net effect:
the technical foundation is further along than growth-strategy's own
table suggests. Worth reconciling next time that doc gets a real edit,
rather than treating its backlog table as a complete picture of what's built.

## Needs my attention now

- [ ] Populate "Tested by DST" (`verified_specs`) on more real products — the round touch display board (2026-12-28) is the first (`Planning/dst-growth-strategy.md` §8 #4)
- [ ] Keep writing guides, no fixed cadence. Latest seven live 29 Dec 2026: breadboards (with lesson plan), ESP32 not showing up, safe ESP32 pins, ESP32 vs C3 vs S3, flush vs side cutters, straight or curved tweezers, LCD vs OLED (Google still to be asked about the last two, 30 Dec). Next ideas: SSD1306 vs SH1106, UT89XD vs UT61E+, KY-040 with ESP32 (§4.1)
- [ ] Build the six ESP32 screen guides for real and film them. Live 30 Dec 2026 with live prices: small, round and two-screen desk buddy, desk pet, weather clock, plane radar. Checked by simulation and compile only. Ask Google to read them.
- [ ] Room humidity sensor and its Home Assistant alert, live 30 Dec 2026. Checked by simulation and compile only. Add our DHT22 sensor's link to both when it's on sale, test powering it from D13 on a real board, and try the alert in a real Home Assistant. Ask Google to read them.
- [ ] Real DST-taken product photography, best-sellers first — same physical-work blocker as the item above (§8 #7b)

## Waiting, not blocking

- [ ] Amazon Attribution — pilot ad group live (ESP32 dev board, Publisher "DhivanSTech", channel "Search"); expand the product pool by hand in the console as guides/products are added (§8 note: API automation deliberately deferred)
- [ ] Email newsletter — signup form built (`_includes/newsletter.html`) but `enabled: false`; switch on once there are a few guides worth mailing (§5.3)
- [ ] Domain email decision — Namecheap free forwarding is the front-runner, not yet actioned (§5.1)
- [ ] Reddit — ongoing low-cost habit (r/esp32, r/homeassistant etc.), no state to track here

## Backlog (see `Planning/dst-growth-strategy.md` §8 for the full ordered list and reasoning)

- [x] Project tutorials — the old projects are now guides on `/guides/` (28 Dec 2026)
- [ ] Customer proof / UGC collection — needs real traffic first (§3, §8 #10)
- [ ] QR-code packaging funnel — blocked on an open decision below, not effort (§5.5, §8 #11)
- [ ] DST Lab testing/teardown content hub — methodology page (`how-we-test.md`) exists, no individual write-ups yet (§4.4, §8 #12)
- [ ] Interactive tools — only if a static guide proves the underlying decision is genuinely complex enough to deserve one (§4.5, §8 #13)
- [ ] Video, creator/sample outreach, paid advertising — deliberately deferred until earlier phases are running and proven (§5.4, §5.6, §5.7, §8 #14–16)

## Open decisions only I can make (`Planning/dst-growth-strategy.md` §10)

- [ ] Whether to pursue a real, physical combined-SKU kit (new Amazon listing, packaging, inventory commitment) vs. the content-only bundles already live
- [ ] Which products DST actually controls packaging for, to unblock the QR-code funnel
- [ ] Creator/sample outreach budget and timing
- [ ] Whether/when to pursue an own-hardware product line (speculative, long-term — §9)
