# KLEEN AM! Cleaning Services — Website

Live domain (to deploy to): https://kleenam.name.ng
Business: KLEEN AM! Cleaning Services, Ibadan, Oyo State, Nigeria
Phone / WhatsApp: +234 907 982 4891 | Email: contact@kleenam.name.ng
Tagline: "We clean am. You enjoy am." Secondary: "Kleen Am... because you deserve it."

## What is in this folder

- 10 public pages: `index.html`, `services.html`, `home-cleaning.html`, `office-cleaning.html`, `deep-cleaning.html`, `upholstery-cleaning.html`, `move-in-move-out.html`, `about.html`, `contact.html`, `booking.html`
- `admin.html` — owner-only booking review (NOT linked in nav, NOT in sitemap, `noindex`). Reads bookings from this browser's localStorage only.
- `assets/css/style.css`, `assets/js/main.js`, `assets/js/pricing.js`, `assets/js/booking.js`, `assets/js/supabase-config.js`
- `assets/data/pricing.json` — single source of truth for prices. Only `approved: true` rates are rendered or calculated.
- Photos are loaded from stable Unsplash URLs (images.unsplash.com) in build.py, so the repo stays text-only and deploys cleanly. `assets/img/` holds local backup copies of the same photos and is NOT pushed to GitHub.
- `sitemap.xml` (10 pages), `robots.txt` (allows AI crawlers GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, CCBot), `llms.txt`, `vercel.json` (clean URLs + security headers)
- `supabase/schema.sql` — bookings table + RLS
- `build.py` — generator that produced the HTML pages from shared header/footer/logo/templates. Re-run with `python3 build.py` after editing it; do not hand-edit generated HTML unless you also update build.py.

## Run locally

```bash
cd kleen-am-website
python3 -m http.server 8000
# open http://localhost:8000
```

## Deploy to Vercel

Option A (recommended): push this folder to a GitHub repo, then in Vercel import the repo, framework preset "Other", no build command, output directory ".". `vercel.json` handles clean URLs (e.g. `/home-cleaning` works as well as `/home-cleaning.html`).
Option B: `vercel` CLI from this folder (`vercel --prod`).
Then point the domain `kleenam.name.ng` at Vercel and submit `https://kleenam.name.ng/sitemap.xml` in Google Search Console and Bing Webmaster Tools.

## Pricing rules implemented

- Home Cleaning (approved): Studio ₦10,000; 1 Bed ₦15,000; 2 Bed ₦22,000; 3 Bed ₦30,000; 4 Bed ₦40,000. Recurring calculated, never hardcoded: Essential 4 visits = 4x single rate; Plus 8 visits less 5% discount (configurable in pricing.json, up to 5%); Complete 12 visits = custom quotation, no fixed total.
- Deep Cleaning (approved): 1 Bed ₦30,000; 2 Bed ₦40,000; 3 Bed ₦55,000. No 4-bed rate; calculator shows "ask for a quote".
- Office Cleaning: custom quotation only, no fixed rates anywhere.
- Upholstery: NO prices published. Furniture-based quote engine only (single / 2 / 3-seater, larger/sectional, other). Bedroom count is never used.
- Move-in / Move-out: NO rates are approved and NO draft figures are stored in this repo or in the public pricing file. Page says price depends on property type/size, request a quote.
- Competitor research figures are never published as KLEEN AM prices.

To change a price: edit `assets/data/pricing.json`, keep `approved: true` only for owner-approved rates, rebuild/redeploy. The calculators fetch pricing.json at runtime.

## Booking system — how it works today

- `booking.html` + `assets/js/booking.js`: full name, Nigerian phone validation (+234 / 0...), email, service, area, date (no past dates), time, notes, plus conditional fields per service (see booking.js `collectDetails`).
- On submit: validates inline, generates reference `KLN-YYYY-XXXXXX`, blocks duplicate submissions (same phone + service + date within 10 minutes), disables the submit button, saves to localStorage (`kleenam_bookings_v1`), shows a confirmation screen with reference + summary and the notice "request is received, not yet confirmed — KLEEN AM will confirm by phone/WhatsApp", plus WhatsApp (`wa.me/2349079824891`, prefilled summary) and mailto (`contact@kleenam.name.ng`) actions.
- Contact form works the same way (saved as an enquiry, with WhatsApp + mailto actions).
- Owner review: open `admin.html` in the same browser that received the booking, change status (Received / Confirmed / Completed / Cancelled), search/filter, export CSV.

## Supabase setup (NOT live yet — ready to connect)

1. Create a Supabase project. In the SQL Editor run `supabase/schema.sql` (creates `bookings` table; RLS: anon can INSERT only, authenticated owner can read/update/delete).
2. In Supabase Auth, create the owner user (email sign-in) and keep the password safe.
3. Copy the project URL and **anon/public key** (never the service_role key) into `assets/js/supabase-config.js` (`SUPABASE_URL` / `SUPABASE_ANON_KEY` placeholders, currently empty).
4. Redeploy. booking.js will then also POST each booking to Supabase REST (`/rest/v1/bookings`) and fall back to localStorage if that fails.
5. Test with a real booking, then check it in Supabase Table Editor. After that, replace admin.html with a Supabase-backed admin view behind owner sign-in; the current admin page only sees per-browser localStorage.

## Email notifications — NOT automatic yet

- WhatsApp send and mailto links work today (customer taps to send).
- Automatic email to contact@kleenam.name.ng does NOT happen yet. To add it: create a Supabase Edge Function (or Resend) triggered on new rows in `bookings`, sending to contact@kleenam.name.ng and an acknowledgement to the customer. Do not claim it works until it is tested end to end.

## QA performed (11 Dec 2026)

- Served locally with `python3 -m http.server`, all 10 pages + admin + sitemap/robots/llms returned 200.
- All internal links checked against files on disk; no broken local links.
- All JSON-LD blocks parsed as valid JSON (LocalBusiness/CleaningService on every page, Service + FAQPage on service pages, FAQPage on home and booking).
- Pricing calculations checked against the rate cards: Home 2-bed single ₦22,000; Home Essential 2-bed 4 x ₦22,000 = ₦88,000; Home Plus 2-bed 8 x ₦22,000 = ₦176,000 less 5% (₦8,800) = ₦167,200; Home Complete returns custom quotation; Deep 3-bed ₦55,000; Deep 4-bed returns quote message.
- Booking logic reviewed: Nigerian phone regex, past-date block, conditional required fields per service, duplicate check, reference format, confirmation + WhatsApp/mailto links.
- Searched the public HTML for forbidden content: no competitor prices, no move-in/out draft prices, no invented testimonials/ratings/hours/address.
- Responsive CSS: hamburger menu under 900px, single-column under 560px, `overflow-x: hidden` on body, no fixed widths that force horizontal scroll at 390px (verify visually in a browser before launch).

## Owner approvals still needed

1. **Phone number — RESOLVED 11 Dec 2026:** owner confirmed +234 907 982 4891. Site uses this number everywhere (it differs from both the brief's +234 707 572 6654 and the screens' +234 907 972 4891 — if the 982/972 digits are a typo, say so and it is a one-line change in build.py).
2. **Move-in / Move-out rates:** draft rates are NOT approved and NOT published, and no draft figures are stored in this repo or in the public pricing file. Approve (or change) them in writing before they can be shown.
3. **Upholstery rates:** none set. Decide whether to publish furniture-based rates or keep quote-only.
4. **Operating hours / office address:** none published (none were supplied). Add them only if the owner wants them, with exact wording.
5. **Supabase + email:** connect Supabase (above) and decide on the email provider for automatic notifications.
6. **Photos:** images are stock Unsplash photos downloaded locally. Replace with real KLEEN AM photos when available.
7. **"Pricing" nav item:** the design screens show a Pricing nav link, but the brief says NO standalone pricing page, so pricing lives inside each service page and the nav has no Pricing link. Confirm this is intended.
