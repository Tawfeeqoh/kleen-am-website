# KLEEN AM! — Cleaning Services Website

Hi, I'm Tawfeeqoh. I built this website for **KLEEN AM! Cleaning Services**, a cleaning business based in Ibadan, Oyo State.

The idea was simple: a proper website for a local cleaning business, where someone in Ibadan can find the service they need, see the price upfront, and book in a few clicks, without calling around first.

**Live site:** https://kleen-am-website.vercel.app
**Live domain (to point here):** https://kleenam.name.ng
**Phone / WhatsApp:** +234 907 972 4891
**Email:** contact@kleenam.name.ng

> We clean am. You enjoy am.

## What the site does

- 11 pages: Home, Services, Home Cleaning, Office Cleaning, Deep Cleaning, Upholstery Cleaning, Move-in / Move-out Cleaning, About, Contact, Booking, and a Privacy page that explains in plain language what happens to your details when you book. No separate pricing page, the price lives inside each service page, where it makes sense.
- A booking form that actually works. You pick your service, tell us about your space, pick a date and time, and send the request. The form only shows you the fields that matter for the service you picked, so sofa cleaning asks about your sofas, not your bedrooms.
- Every booking gets its own reference, like `KLN-2026-XXXXXX`, and the customer gets a confirmation screen that says clearly: this is a request, not a confirmed appointment yet. KLEEN AM confirms by phone or WhatsApp. From that screen, the customer can also send the booking straight to WhatsApp or by email.
- Price calculators on the Home Cleaning and Deep Cleaning pages, so people can see what a visit will cost before they book.
- An owner page (`admin.html`, not linked anywhere public) where bookings can be reviewed, marked as Received, Confirmed, Completed or Cancelled, and exported as a CSV.
- Built for Ibadan first: the copy, the service areas, and the search setup are all aimed at people looking for a cleaner in Ibadan, Bodija, Akobo, Ring Road, Challenge, Oluyole, Jericho, Apata, Moniya, Eleyele, Ologuneru, and the rest of the city.

## Pricing

All the prices live in one place, `assets/data/pricing.json`, so changing a price means changing one file, not hunting through pages.

- Home Cleaning is priced by property size: Studio ₦10,000, 1 Bedroom ₦15,000, 2 Bedrooms ₦22,000, 3 Bedrooms ₦30,000, 4 Bedrooms ₦40,000. Recurring packages are calculated from the single-visit rate, Home Essential is 4 visits a month, Home Plus is 8 visits a month with a 5% discount, Home Complete is 12 visits a month on a custom quote.
- Deep Cleaning: 1 Bedroom ₦30,000, 2 Bedrooms ₦40,000, 3 Bedrooms ₦55,000.
- Office Cleaning is priced by custom quote, because no two workspaces are the same.
- Upholstery Cleaning is priced by the furniture, how many single-seaters, 2-seaters, 3-seaters, larger or sectional sofas, and anything else. Never by bedroom count.
- Move-in / Move-out Cleaning is priced by quote too, depending on the property type and size.

Only prices the owner has approved are shown on the site. If a price isn't approved yet, the page says to ask for a quote instead of showing a number.

## How it's built

- Plain HTML, CSS, and JavaScript. No framework, no build step to break.
- The pages are generated from `build.py`, which holds the shared header, footer, and logo, so a change in one place shows up everywhere. Edit `build.py`, run `python3 build.py`, and the pages rebuild. Don't hand-edit the HTML files on their own, or your change will get overwritten next time it runs.
- Fonts are Montserrat for headings, Nunito for body text, and Caveat for the script line in the footer. The fonts live inside the site's own CSS, so loading a page doesn't send visitor details off to Google Fonts. The booking and contact forms also ask for permission before we contact you, and there are no trackers or ad cookies anywhere on the site. Colours are the KLEEN AM green `#0B5D3B` and lime `#D9FF4F`.
- Photos are stock photos for now, hosted on Pexels. When KLEEN AM has real photos of their own team at work, those should replace them, they'll match the brand far better than any stock photo can.
- Clean URLs, so `/booking` works as well as `/booking.html`, plus a sitemap, `robots.txt`, and `llms.txt`, and structured data on every page so the business shows up properly in search and in AI answers.

## Run it locally

```bash
cd kleen-am-website
python3 -m http.server 8000
# open http://localhost:8000
```

## Deploy

This repo is connected to Vercel, so pushing to `main` deploys it automatically. The Vercel project is `kleen-am-website`, production branch `main`, no build command, output directory `.`.

To point the real domain at it, add `kleenam.name.ng` in the Vercel project, then submit `https://kleenam.name.ng/sitemap.xml` in Google Search Console and Bing Webmaster Tools.

## Bookings and what's next

Right now, bookings save in the customer's browser and go out through WhatsApp or email when the customer taps to send. That works, but for the business to see every booking in one place, the next step is connecting Supabase:

1. Create a Supabase project and run `supabase/schema.sql` in the SQL Editor. That creates the `bookings` table, with access set so anyone can send a booking in, but only the signed-in owner can read them.
2. In Supabase Auth, create the owner account.
3. Put the project URL and the anon key (never the service role key) into `assets/js/supabase-config.js`.
4. Redeploy, then send a test booking and check it lands in the Supabase Table Editor.

Email runs through Resend now. The domain kleenam.name.ng is verified there for sending and receiving, so when someone books or sends an enquiry, the business gets an email straight away and the customer gets a copy with their reference. Mail sent to contact@kleenam.name.ng also lands in the business inbox, with reply-to set to whoever wrote in, so replying feels like normal email. The Resend key lives in Vercel as an environment variable, never in this repo, and if the email ever cannot send, the form tells the customer honestly and points them to WhatsApp instead of pretending.

## About the work

I designed and built this from the client's UI screens, in their brand colours and their voice, with the copy written the way people in Ibadan actually talk about getting their house cleaned. No made-up testimonials, no fake reviews, no invented prices, just the real business, presented properly.

If you want a website like this for your business, you can reach me through my site at https://tawfeeqoh.name.ng.
