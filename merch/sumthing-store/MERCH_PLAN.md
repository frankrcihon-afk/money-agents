# SumThing Store — Plan (Amaze Commerce, all-channel fleet store)

Prepared Dec 12, 2026 for Frank's request: "make a sumthing store with all
channels too" — a second store alongside the Coupler & Cockpit store
(`../coupler-cockpit/`), covering all eight fleet channels.

**Platform:** Amaze Commerce (Spring/Teespring's successor; Spring closed
Oct 28, 2026). Same verified facts as the Coupler plan — see
`../coupler-cockpit/MERCH_PLAN.md` for sources: free plan is enough, you set
profit per sale (retail = production cost + profit, production costs shown
in the editor only), payouts to PayPal/Payoneer on request, title ≤ 50
chars, description ≤ 200 chars, product URL permanent after launch.
**Front + back print support is still unconfirmed** on Amaze's public pages —
whatever the Coupler store setup finds in the editor applies here too. Front
and back files are both ready either way. **No store has been created yet** —
the parent/browser creates it after the Coupler & Cockpit setup.

## Store name / URL

- Store name: **SumThing Store**
- Slug options, in order of preference:
  1. `sumthing` → sumthing.amazecommerce.com
  2. `sumthingstore`
  3. `sumthingdata`

## Product lineup, profit (margin), and expected retail

Frank (Dec 12, 2026 evening): "do hoodies and mugs and hats too if it
allows." Full 36-product list with titles/slugs/descriptions is in
`STORE_COPY.md`, organized by channel. Summary:

Layout: **front = channel logo + channel name, back = logo + @handle** on
every tee/hoodie. Mug wrap: logo + name + @handle (dark text for white
glossy mug). Hat: logo only, centered on the front. Fleet design: all 8
logos in a grid on the front; SUMTHING + linktr.ee/sumthingdata + all
handles on the back.

Garment colors: **navy, black, charcoal** only (white text — will not read
on white garments). Mug: **white glossy only**. Hat: navy/black. Sizes
S–3XL where offered.

| Products | Count | Profit = margin/sale | Expected retail* |
|---|---|---|---|
| Channel logo tees (8) + Fleet tee | 9 | $8.00 | ~$20–24 |
| Channel logo hoodies (8, reuse tee files) + Fleet hoodie | 9 | $10.00 | ~$34–40 |
| Channel logo mugs (8) + Fleet mug | 9 | $5.00 | ~$14–16 |
| Channel logo hats (8) + Fleet hat — **if Amaze offers hats** | 9 | $8.00 | check editor |

\* Retail = production cost (editor-only) + profit; bands from live Amaze
stores observed Dec 12, 2026 (see Coupler plan). Adjust profit in the editor
if retail lands outside the band. **Hat availability on Amaze is
unconfirmed** — the Coupler plan's catalog notes mention hats/beanies in
live stores, but the parent/browser must confirm at setup; hat designs are
prepared either way.

## Designs (in `designs/`, previews in `previews/`)

Logo sources in `~/workspace/imagine_media/`: `cihonworks-logo.png` (Data
bar-chart badge), `sumthingmath-logo.png`, `gateglobe-logo.png` (Travel),
`sumthingsports-logo.png`, `sumthingpets-logo.png`, `sumthingasmr-logo.png`,
`inksprocket-logo.png`, `coupler-cockpit-logo.png` (OG logo; the new channel
logo lives in the Coupler store). Backgrounds extracted to transparency by
edge flood-fill, so badge shapes (Data rounded square, Math/Travel/Sports
circles) and interior details stay intact.

All apparel files: transparent PNG, 4500×5400 px, 300 DPI. Brand colors:
navy #0e1420, SumThing green, white text, per-channel accent. Original
artwork only; no third-party logos or trademarks. Each design
preview-checked on navy/black/white (`previews/` — white is only to prove
the white text needs dark garments; do not enable light colors).

- 8 channel pairs: `<channel>-front.png` (logo hero + channel name +
  tagline) and `<channel>-back.png` (logo + @handle + tagline). Hoodies
  reuse these files.
- Fleet pair: `sumthing-fleet-front.png` (SUMTHING + 8-logo grid +
  linktr.ee/sumthingdata) and `sumthing-fleet-back.png` (SUMTHING +
  linktr.ee/sumthingdata + all 8 handles).
- Mug wraps: `<channel>-mug-wrap.png` + `sumthing-fleet-mug-wrap.png`
  (4500×2025, dark text for white glossy mug).
- Hat fronts: `<channel>-hat.png` (logo only) + `sumthing-fleet-hat.png`
  (SUMTHING wordmark), 3000×1500 transparent.
- 36 design files total, each < 1 MB. Rebuild anytime:
  `python3 build_designs.py && python3 build_expansion.py` (then quantize
  any apparel front over ~950 KB to 256 colors).

## Launch checklist

**Frank-only steps (Muse must not enter these):**
1. Confirm a second store can live on the same Amaze account as the Coupler
   & Cockpit store; if Amaze allows only one store per account, Frank
   decides (second account with his email vs. folding these products into
   the Coupler store). Account credentials are always Frank's to enter.
2. Claim the slug (try `sumthing` first) and confirm store name
   "SumThing Store".
3. Payout setup: connect PayPal or Payoneer + any tax/identity info
   (may carry over from the Coupler store if same account).
4. Approve the profit values above before publishing.
5. Optional: order one sample tee to check print quality (his money).

**Setup steps (Muse drives, Frank approves):**
6. Upload all `designs/*.png` to the Amaze Library. Front+back placement:
   follow whatever the Coupler setup verified. If front-only, STOP for
   Frank's call — do not publish without the back handle, since that was
   his spec.
7. For each product: Unisex Classic Tee / Unisex Heavy Blend Hoodie /
   White Glossy Mug / hat (only if the catalog offers hats — confirm
   first), place designs, enable only navy/black/charcoal (mug: white
   glossy; hat: navy/black), sizes S–3XL, featured color navy, paste
   title/description/URL slug from `STORE_COPY.md` (slugs permanent —
   double-check), set profit, preview, launch.
8. Paste the store bio from `STORE_COPY.md`.
9. After launch: add the store link to Linktree (linktr.ee/sumthingdata),
   channel About links, and future video descriptions on all channels
   (line in `STORE_COPY.md`); post the community-tab launch post.
10. Log the live store URL + product URLs in `shorts/INDEX.md` and
    `metrics.md`.

## Risks / open questions

- Second-store-per-account support unconfirmed — checklist step 1.
- Back-print support unconfirmed (same unknown as the Coupler store).
- Production costs unconfirmed until the editor shows them.
- No sales promised: this is a fan-support storefront that grows with the
  fleet, priced to convert first buyers.
