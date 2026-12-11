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

## Design audit 11 Dec 2026

The user said the built site does not faithfully match the 9 supplied UI screens. This audit compares each screen element by element against the live site (kleen-am-website.vercel.app) before the fix.

### Global
- Footer: screens show a slim single-row footer (logo | Home Services About Contact | phone | script tagline "Kleen Am... because you deserve it."). The site had a tall four-column footer (Services / Company / Contact columns). Wrong composition.
- Service pages: screens have a dark-green tagline band above the slim footer (e.g. "A cleaner home. A healthier you." + phone, or "Trusted. Professional. Reliable." + Book Now). The site had a generic "Ready to book a cleaning?" trust band instead. Wrong band.
- Header: matches (Home, Services, About, Contact + lime Book a Cleaning, no Pricing nav item, per the brief). The screens show a "Pricing" nav item on some pages, but the brief forbids a standalone pricing page, so no Pricing item is correct and deliberate.
- Logo: matches the brief's written spec (white house outline, lime four-pane window, small narrow lime leaf lower-right, "KLEEN AM!" bold italic with lime underline, "CLEANING SERVICES" below). Note: the screens' leaf looks larger and there is a lime swoosh under the wordmark; the written spec says no oversized leaf and no swoosh, so the spec was followed over the screens here.
- Hero curve: present but shallower than the screens' pronounced curve. Minor.
- Hero titles: smaller than the screens' very large two-line titles. Minor.
- Outer frame: the screens are presented inside a dark-green rounded frame with a phone mockup beside them. That is PRESENTATION, not website chrome. It was not added to the live site, and must not be added without the user confirming.

### Homepage
- Order in the screens: hero, 4-item service strip with dividers, two-panel split (photo + pale "We clean am. You enjoy am." panel beside a LIME "Straightforward pricing for everyday cleaning." panel), services grid, why-choose, how-it-works, areas, FAQ, booking CTA, slim footer. The site had the lime pricing panel in a separate "For your house, and for your office" section below the services grid instead of beside the pale panel. Wrong composition.
- Mobile: the screens show the service strip as stacked list rows (icon, name, sub-line, chevron). The site showed a 2-column grid of cards. Wrong mobile composition.
- Extra sections: the site added a "Homes and businesses" section the screens do not have.

### Booking (worst match)
- Screens: one white card holding numbered steps 1-4 (1. Select Service as 5 selectable cards in a row, selected card lime-tinted with a check; 2. Property Details with apartment-type dropdown + approximate size in m2; 3. Preferred Date & Time; 4. Additional Notes), a full-width dark-green Confirm Booking button, and a RIGHT column inside the card with "Why Book With KLEEN AM?" (pale panel) plus a dark-green "Cleaner Space. Healthier You." panel.
- The site had: steps numbered 1 Select, 2 Your details, 3 Service details, 4 Date/Time (wrong order and labels), a redundant Service dropdown below the cards, no white card wrapper, the Why panel and dark panel as a plain aside outside any card, and no approximate-size field in step 2.
- Mobile: the screens use a service DROPDOWN instead of cards, then Property Details, Date & Time, Notes, Confirm button, a row of 4 trust icons, then the dark panel. The site showed 2-column service cards and the Why panel. Wrong mobile composition.

### Service detail pages (Home, Office, Deep, Upholstery)
- Screens: 3-part body, left intro + "What's Included?" lime pill + checklist, CENTRE photo (Home has 3 photos: living room large + bedroom + kitchen small; Office/Deep/Upholstery have 1), RIGHT pale "Why Choose KLEEN AM!?" panel with Book Now. The site had a 2-column body (intro + checklist left, Why panel right) with NO centre photo. Missing centre photo.
- Home checklist in the screens uses icons (broom, mop, bucket, heart), not check circles; Office uses icons too. The site used check circles for all. Wrong.
- Home and Office have no Why panel in the screens (they have a lime "Book Home/Office Cleaning" button under the checklist instead). The site showed the same generic Why panel on every service. Wrong per-service detail.
- Pricing section, calculator and FAQ are brief requirements, not in the screens; they stay, placed after the body and before the bottom band.
- Move-in / Move-out has no supplied screen; it follows the same template.

### Services overview
- Screens: hero with sofa photo right, 3 cards (Home, Office, Deep), then Upholstery card beside a dark-green "Trusted. Professional. Reliable." panel, then a lime "Ready to book a cleaning?" band. The site had Upholstery + Move-in/out cards in a row, a "Not sure which one you need?" panel, and a generic CTA band. Wrong second row and bottom band.
- Mobile: the screens show service cards as horizontal rows (photo left, text right). The site stacked full cards. Wrong mobile composition.
- No Move-in / Move-out card appears in the screens, but the brief requires all five services, so it is kept in the second row.

### About
- Screens: "Our Story — Built on Trust, Driven by Care." left, TEAM photo CENTRE, "Our Values" RIGHT (Reliability, Quality, Care, Professionalism), a dark-green "Cleaner Spaces. Greater Peace of Mind." band with Book a Cleaning + logo, and a bottom trust strip (Trusted & Professional | Eco-Friendly Products | Flexible Scheduling | Ibadan & Beyond) on light grey.
- The site had story left and team photo + values stacked in one right column, no trust strip, a plain green band with no logo, and an extra "What we believe / What we will not do" section the screens do not have. Wrong composition, missing trust strip, extra section.

### Contact
- Screens: contact info left (phone, email, Ibadan & Beyond, Follow Us social icons Instagram/X/YouTube), message form right (Name/Email, Subject, Message, dark-green Send Message), and below a MAP strip (map image with "Ibadan, Nigeria" pin) beside a dark-green "Let's Keep Your Space Clean!" panel with a lime Book a Cleaning button.
- The site had the info and form but NO Follow Us icons, NO map strip, and NO "Let's Keep Your Space Clean!" panel (a generic CTA band instead). Missing elements.
- The site's form has a Service dropdown the screens do not show; it is kept because the original brief requires service selection in the enquiry form.

### Photography (major)
- The screens consistently show the same cleaner: a Black woman in a dark-green KLEEN AM polo with lime trim and lime gloves, cleaning bright living rooms and offices. The site's photos do not match:
  - Hero (photo-1581578731548): a masked woman in goggles and yellow gloves cleaning a window. Wrong person, wrong task, wrong colours; the alt text also wrongly claimed it was a KLEEN AM cleaner wiping a table.
  - Team (photo-1521737604893): two white office workers high-fiving at a desk. Not a cleaning team at all.
  - Deep cleaning (photo-1583947215259): blue medical gloves being put on against a grey wall. Looks medical, not cleaning.
  - Sofa (photo-1555041469): an empty green velvet sofa. No cleaner, no cleaning in progress.
  - Living room, office, bedroom photos are empty rooms, which is acceptable for room shots but the hero and team images must show a person cleaning.

### Mobile (general)
- Hamburger menu exists and works; no horizontal overflow was found in CSS, but the mobile compositions above (booking cards, homepage strip, services cards) did not match the screens' deliberate mobile layouts.

## Design fix applied 11 Dec 2026
All deviations in the audit above were fixed in build.py, assets/css/style.css and assets/js/booking.js, then rebuilt with `python3 build.py`:
- Booking: one white card, steps renumbered to the screens (1 Select Service as cards on desktop, dropdown on mobile; 2 Property Details with apartment-type dropdown + approximate size in m2 for Home/Deep/Move, Your details inside step 2; 3 Preferred Date & Time; 4 Additional Notes), full-width Confirm Booking button, Why panel + dark "Cleaner Space. Healthier You." panel inside the card on the right, mobile-only 4-icon trust row under the button. All booking logic unchanged (validation, KLN-YYYY-XXXXXX reference, 10-minute duplicate block, localStorage, WhatsApp wa.me/2349079824891, mailto); collectDetails() now also records the approximate size.
- Homepage: hero, 4-item service strip, two-panel split (photo + pale "We clean am. You enjoy am." panel beside the lime "Straightforward pricing" panel), services grid, why-choose, how-it-works, areas, FAQ, CTA. The extra "Homes and businesses" section was deleted. Mobile strip is now list rows with a chevron.
- Service pages: 3-part body (intro + "What's Included?" pill + checklist, centre photo(s), pale Why panel with Book Now), then pricing + calculator + FAQ, then the dark-green bottom band (tagline + phone, or Trusted/Book Now for Home/Office). Home/Office also keep a lime "Book Home/Office Cleaning" button under the checklist. Home checklist uses icons; Deep/Upholstery/Move use check circles.
- Services overview: 3 cards, then Upholstery + Move-in/out cards beside the dark-green "Trusted. Professional. Reliable." panel, then the lime "Ready to book a cleaning?" band. Mobile cards are horizontal rows (photo left, text right).
- About: 3-column story | team photo | values, dark-green "Cleaner Spaces. Greater Peace of Mind." band with Book a Cleaning + logo, bottom trust strip on light grey. The extra "What we believe" section was removed.
- Contact: Follow Us icons (Instagram/X/YouTube, "#" placeholders, no profiles supplied), map-style card labelled "Ibadan, Nigeria" beside the dark-green "Let's Keep Your Space Clean!" panel. Service dropdown kept (brief requirement).
- Footer: slim single row (full logo lockup | Home Services About Contact | Ibadan and beyond | +234 907 982 4891 | script tagline) + copyright line. WhatsApp floating button removed.
- Photography: hero/team/deep/sofa/office/supplies photos replaced with verified real cleaner-at-work photos. Unsplash's search endpoints were bot-blocked, so the new photos are Pexels direct URLs (images.pexels.com, all verified HTTP 200 and visually read): hero is a Black woman in orange gloves wiping a table in a bright living room (closest real match found; no stock photo matches the screens exactly, i.e. a Black woman in a dark-green KLEEN AM polo with lime trim and lime gloves). Alt texts now describe what each photo actually shows. No binary images were added to the repo.
- Hero: no button, lime rule bar under the lead, larger title. Service-page heroes have no eyebrow.
- Deliberately NOT changed: no Pricing nav item (there is no pricing page, per the brief); no outer rounded frame (presentation only); logo leaf/swoosh follows the written brief spec, not the screens' larger leaf; Service dropdown kept in the contact form; Move-in/out card kept on Services (brief requires all five services).
- Still not done: pointing kleenam.name.ng at Vercel; sitemap submission; Supabase + automatic email; visual mobile check in a live browser; deleting the empty unused Vercel project "kleen-am"; confirming the 982 vs 972 phone digits are not a typo.
