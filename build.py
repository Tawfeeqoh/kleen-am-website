#!/usr/bin/env python3
"""Generate KLEEN AM! static site. Run: python3 build.py (writes *.html in this folder)."""
import os
BASE = "https://kleenam.name.ng"
PHONE = "+234 907 972 4891"
PHONE_TEL = "tel:+2349079724891"
WA = "https://wa.me/2349079724891"
EMAIL = "contact@kleenam.name.ng"

# Consistent inline SVG icon set (stroke icons, currentColor). No emoji icons anywhere.
ICON_PATHS = {
 "home": '<path d="M4 11l8-7 8 7"/><path d="M6 9.5V20h12V9.5"/><path d="M10 20v-5h4v5"/>',
 "building": '<path d="M5 21V5a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v16"/><path d="M3 21h18"/><path d="M9 7h.01M9 11h.01M9 15h.01M13 7h.01M13 11h.01M13 15h.01"/>',
 "briefcase": '<rect x="3" y="8" width="18" height="12" rx="2"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/><path d="M3 13h18"/>',
 "sparkles": '<path d="M11 4l1.7 4.8L17.5 10.5l-4.8 1.7L11 17l-1.7-4.8L4.5 10.5l4.8-1.7z"/><path d="M18.5 15l.8 2.2 2.2.8-2.2.8-.8 2.2-.8-2.2-2.2-.8 2.2-.8z"/>',
 "sofa": '<path d="M5 11V8a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v3"/><path d="M3 13a2 2 0 0 1 4 0v1h10v-1a2 2 0 0 1 4 0v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M5 18v2M19 18v2"/>',
 "box": '<path d="M3 8l9-4 9 4v8l-9 4-9-4z"/><path d="M3 8l9 4 9-4"/><path d="M12 12v8"/>',
 "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18"/><path d="M8 3v4M16 3v4"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12.5h5"/>',
 "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "leaf": '<path d="M5 19C5 10 12 4 20 4c0 8-5 15-14 15"/><path d="M5 19c3-6 7-10 12-12"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a12 12 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-5.5-7-11a7 7 0 0 1 14 0c0 5.5-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
 "broom": '<path d="M15 3l6 6"/><path d="M14 8l2 2-5 3-2-2z"/><path d="M9 11L4 16c-1 1.5-1.2 3-1.2 4.2 1.2 0 2.7-.2 4.2-1.2l5-5"/><path d="M7.5 14.5L5 19M10 12.5L8 18"/>',
 "bucket": '<path d="M5 9h14l-1.5 11h-11z"/><path d="M7 9c0-3.2 2.2-5 5-5s5 1.8 5 5"/><path d="M5 13h13.6"/>',
 "kitchen": '<path d="M4 12h16v5a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3z"/><path d="M2.5 12h19"/><path d="M8 12a4 4 0 0 1 8 0"/><path d="M12 6.5V5"/>',
 "bath": '<path d="M4 12h16v2a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M6 12V6a2 2 0 0 1 4 0"/><path d="M7 19l-1 2M17 19l1 2"/>',
 "heart": '<path d="M12 20s-7-4.5-9-9a5 5 0 0 1 9-3 5 5 0 0 1 9 3c-2 4.5-9 9-9 9z"/>',
 "star": '<path d="M12 3l2.7 5.6 6.1.8-4.5 4.2 1.1 6L12 16.8 6.6 19.6l1.1-6L3.2 9.4l6.1-.8z"/>',
 "monitor": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M9 20h6M12 16v4"/>',
 "trash": '<path d="M4 7h16"/><path d="M9 7V4h6v3"/><path d="M6 7l1 13h10l1-13"/><path d="M10 11v6M14 11v6"/>',
 "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
 "expand": '<path d="M9 4H4v5M15 4h5v5M9 20H4v-5M15 20h5v-5"/>',
 "droplet": '<path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z"/>',
 "wind": '<path d="M3 8h10a3 3 0 1 0-3-3"/><path d="M2 12.5h14a3 3 0 1 1-3 3"/><path d="M3 17h7"/>',
 "bed": '<path d="M3 19v-9"/><path d="M3 15h18v4"/><path d="M3 13a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v2"/><path d="M6 11V9.5A1.5 1.5 0 0 1 7.5 8h3A1.5 1.5 0 0 1 12 9.5V11"/>',
 "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9"/><path d="M17 6l3 3M14 9l2 2"/>',
 "list": '<path d="M10 6h10M10 12h10M10 18h10"/><path d="M3.5 6l1.2 1.2L7 5M3.5 12l1.2 1.2L7 11M3.5 18l1.2 1.2L7 17"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "refresh": '<path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 3v5h-5"/>',
}
def icon(name, cls="ic"):
    return ('<span class="' + cls + '" aria-hidden="true"><svg class="icon-svg" viewBox="0 0 24 24" fill="none" '
            'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" '
            'aria-hidden="true" focusable="false">' + ICON_PATHS[name] + '</svg></span>')

LOGO_SVG = """<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M10 32 L32 12 L54 32 V56 H10 Z" fill="none" stroke="#fff" stroke-width="3.5" stroke-linejoin="round"/><rect x="26" y="36" width="13" height="13" fill="#D9FF4F"/><path d="M32.5 36v13M26 42.5h13" stroke="#0B5D3B" stroke-width="1.6"/><path d="M45 57c8-1 14-8 15-19-9 1-15 8-15 19z" fill="#D9FF4F"/><path d="M46 55c3-6 7-11 12-14" fill="none" stroke="#0B5D3B" stroke-width="1.6" stroke-linecap="round"/></svg>"""

def logo():
    return ('<a class="logo" href="/" aria-label="KLEEN AM! Cleaning Services, home">'
            '<img class="logo-img" src="/api/email-image?img=lockup" alt="KLEEN AM! Cleaning Services" width="900" height="613"></a>')

def header(active):
    def a(page, label):
        cls = ' class="active"' if page == active else ''
        href='/' if page=='index.html' else '/'+page[:-5]
        return f'<a href="{href}"{cls}>{label}</a>'
    return ('<header class="site-header"><div class="container header-inner">' + logo() +
            '<button class="hamburger" aria-label="Open menu" aria-expanded="false" aria-controls="mainNav">' + icon('menu', 'menu-ic') + '</button>'
            '<nav class="main-nav" id="mainNav" aria-label="Main navigation">'
            + a('index.html','Home') + a('services.html','Services') + a('about.html','About') + a('contact.html','Contact') +
            '</nav><div class="nav-cta"><a class="btn" href="/booking">Book a Cleaning &rarr;</a></div>'
            '</div></header>')

FOOTER = ('<footer class="site-footer"><div class="container"><div class="footer-row">'
 '<div class="footer-brand">' + logo() + '</div>'
 '<nav class="footer-nav" aria-label="Footer navigation"><a href="/">Home</a><a href="/services">Services</a><a href="/about">About</a><a href="/contact">Contact</a><a href="/privacy">Privacy</a></nav>'
 '<div class="footer-contact"><span class="footer-place">' + icon('pin', 'inline-ic') + 'Ibadan and beyond</span>'
 '<a class="footer-phone" href="tel:+2349079724891">' + icon('phone', 'inline-ic') + '+234 907 972 4891</a></div>'
 '<p class="script">Kleen Am... <span class="lime">because you deserve it.</span></p></div>'
 '<p class="footer-copy">&copy; <span data-year>2026</span> KLEEN AM! Cleaning Services, Ibadan, Oyo State, Nigeria.</p>'
 '</div></footer>'
 '<script src="assets/js/main.js"></script>')

def jsonld_business(extra=""):
    return ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"CleaningService",'
            '"name":"KLEEN AM! Cleaning Services","alternateName":"KLEEN AM","url":"https://kleenam.name.ng",'
            '"email":"contact@kleenam.name.ng","telephone":"+2349079724891",'
            '"slogan":"We clean am. You enjoy am.","logo":"https://kleenam.name.ng/api/email-image?img=lockup","image":"https://kleenam.name.ng/api/email-image?img=og",'
            '"description":"KLEEN AM! is a cleaning service in Ibadan, Oyo State, Nigeria, offering home cleaning, office cleaning, deep cleaning, upholstery cleaning and move-in / move-out cleaning.",'
            '"areaServed":[{"@type":"City","name":"Ibadan"},{"@type":"State","name":"Oyo State"},{"@type":"Country","name":"Nigeria"}],'
            '"address":{"@type":"PostalAddress","addressLocality":"Ibadan","addressRegion":"Oyo State","addressCountry":"NG"},'
            '"priceRange":"₦₦","currenciesAccepted":"NGN","sameAs":["https://www.tiktok.com/@kleenamcleaning"]'
            + extra + '}</script>')

def service_jsonld(name, desc, url):
    return ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Service",'
            '"name":"' + name + '","description":"' + desc + '",'
            '"url":"' + url + '","provider":{"@type":"CleaningService","name":"KLEEN AM! Cleaning Services","telephone":"+2349079724891","email":"contact@kleenam.name.ng"},'
            '"areaServed":{"@type":"City","name":"Ibadan"},"serviceType":"' + name + '"}</script>')

def faq_jsonld(qa):
    items = ",".join('{"@type":"Question","name":"' + q + '","acceptedAnswer":{"@type":"Answer","text":"' + a + '"}}' for q, a in qa)
    return '<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[' + items + ']}</script>'

def faq_html(qa):
    out = '<section class="section"><div class="container"><div class="section-head"><p class="kicker">Questions, answered</p><h2>Frequently asked questions</h2></div>'
    for q, a in qa:
        out += f'<details><summary>{q}</summary><p>{a}</p></details>'
    return out + '</div></section>'

def cta_band(title, text="Book a cleaning today and come back to a fresher, healthier space."):
    return ('<section class="trust-band"><div class="container"><div><h3>' + title + '</h3><p>' + text + '</p></div>'
            '<a class="btn" href="/booking">Book Now &rarr;</a></div></section>')

def hero(page_label, h1, lead, img, alt):
    return ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">'
            '<p class="eyebrow">' + page_label + '</p><h1>' + h1 + '</h1><p class="lead">' + lead + '</p>'
            '<div class="hero-actions"><a class="btn" href="/booking">Book a Cleaning &rarr;</a>'
            '<a class="link-under" href="/services">Explore our services</a></div></div>'
            '<div class="hero-img"><img src="' + img + '" alt="' + alt + '" fetchpriority="high"></div></div></div></section>'
            '<div class="hero-curve" aria-hidden="true"><svg viewBox="0 0 1200 72" preserveAspectRatio="none"><path d="M0 72 C 300 4 900 4 1200 72 L1200 72 L0 72 Z" fill="#fff"/></svg></div>')

def video_hero():
    # Homepage hero: owner's cinematic video full-bleed, minimal overlay only.
    return ('<section class="hero hero-video">'
            '<video class="hero-video-media" autoplay muted loop playsinline preload="auto" '
            'poster="/api/hero-video?poster=1" aria-label="KLEEN AM cleaning video: water, soap and a mop at work">'
            '<source src="/api/hero-video" type="video/mp4"></video>'
            '<div class="hero-video-shade" aria-hidden="true"></div>'
            '<div class="container hero-video-inner"><div class="hero-video-copy">'
            '<p class="eyebrow">KLEEN AM! Cleaning Services, Ibadan</p>'
            '<h1>We clean am.<br><span class="lime">You enjoy am.</span></h1>'
            '<div class="hero-actions"><a class="btn" href="/booking">Book a Cleaning &rarr;</a>'
            '<a class="link-under" href="/services">Explore our services</a></div>'
            '</div></div></section>'
            '<div class="hero-curve hero-video-curve" aria-hidden="true"><svg viewBox="0 0 1200 72" preserveAspectRatio="none"><path d="M0 72 C 300 4 900 4 1200 72 L1200 72 L0 72 Z" fill="#fff"/></svg></div>')

def page_hero(page_label, h1, lead, img, alt, crumbs):
    eyebrow = ('<p class="eyebrow">' + page_label + '</p>') if page_label else ''
    return ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">'
            '<nav class="breadcrumb" aria-label="Breadcrumb">' + crumbs + '</nav>'
            + eyebrow + '<h1>' + h1 + '</h1><p class="lead">' + lead + '</p>'
            '<div class="hero-rule" aria-hidden="true"></div></div>'
            '<div class="hero-img"><img src="' + img + '" alt="' + alt + '"></div></div></div></section>'
            '<div class="hero-curve" aria-hidden="true"><svg viewBox="0 0 1200 72" preserveAspectRatio="none"><path d="M0 72 C 300 4 900 4 1200 72 L1200 72 L0 72 Z" fill="#fff"/></svg></div>')

def write_page(filename, title, desc, canonical, active, body, scripts="", extra_jsonld=""):
    html = ('<!DOCTYPE html><html lang="en-NG"><head><meta charset="utf-8">'
      '<meta name="viewport" content="width=device-width, initial-scale=1">'
      '<title>' + title + '</title><meta name="description" content="' + desc + '">'
      '<link rel="canonical" href="' + canonical + '">'
      '<meta property="og:type" content="website"><meta property="og:title" content="' + title + '">'
      '<meta property="og:description" content="' + desc + '"><meta property="og:url" content="' + canonical + '">'
      '<meta property="og:site_name" content="KLEEN AM! Cleaning Services">'
      '<meta property="og:image" content="https://kleenam.name.ng/api/email-image?img=og"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
      '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://kleenam.name.ng/api/email-image?img=og">'
      '<meta name="geo.region" content="NG-OY"><meta name="geo.placename" content="Ibadan">'
      '<link rel="stylesheet" href="assets/css/style.css?v=20261217">'
      '<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">'
      '<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">'
      '<link rel="icon" type="image/png" sizes="512x512" href="/favicon-512.png">'
      '<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">'
      + jsonld_business(extra_jsonld) + '</head><body><a class="skip-link" href="#main">Skip to main content</a>'
      + header(active) + '<main id="main">' + body + '</main>' + FOOTER + scripts + '</body></html>')
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html)
    print("wrote", filename, len(html), "bytes")

AREAS = ["Bodija","Akobo","Ring Road","Challenge","Oluyole","Jericho","Apata","Moniya","Eleyele","Ologuneru"]
def areas_section():
    chips = "".join(f"<li>{a}</li>" for a in AREAS)
    return ('<section class="section tint"><div class="container"><div class="section-head"><p class="kicker">Where we work</p>'
      '<h2>Cleaning across Ibadan</h2><p>Our main work is in Ibadan, Oyo State. These are some of the areas we cover. '
      'If your area is not listed, tell us where you are when you book and we will confirm if we can come.</p></div>'
      '<ul class="area-chips">' + chips + '</ul>'
      '<p style="margin-top:1.2rem;color:var(--muted)">Confirm your area when you book. We do not publish a street address because we come to you.</p></div></section>')

def why_section():
    return ('<section class="section"><div class="container"><div class="section-head"><p class="kicker">Why book with KLEEN AM</p>'
      '<h2>Why people in Ibadan book us</h2></div><div class="grid-2"><ul class="icon-list">'
      '<li>' + icon('shield') + '<span><strong>Trusted and professional</strong>A team you can rely on, in your home or your office.</span></li>'
      '<li>' + icon('leaf') + '<span><strong>Eco-friendly products</strong>Safe for your family and the environment.</span></li></ul>'
      '<ul class="icon-list"><li>' + icon('clock') + '<span><strong>Flexible scheduling</strong>Book at a time that works for you.</span></li>'
      '<li>' + icon('star') + '<span><strong>Satisfaction guaranteed</strong>We are not happy until you are.</span></li></ul></div></div></section>')

def how_section():
    return ('<section class="section tint"><div class="container"><div class="section-head"><p class="kicker">How it works</p><h2>Four steps, no wahala</h2></div>'
      '<div class="steps"><div class="step"><b>1</b><h3>Book</h3><p>Choose your service, pick a date and time, and send your request.</p></div>'
      '<div class="step"><b>2</b><h3>We confirm</h3><p>We call or WhatsApp you to confirm the price, the date and what is included.</p></div>'
      '<div class="step"><b>3</b><h3>We clean</h3><p>Our team comes with what is needed and gets to work.</p></div>'
      '<div class="step"><b>4</b><h3>You enjoy am</h3><p>Walk into a clean space and get on with your day.</p></div></div></div></section>')

# ---------------- HOMEPAGE ----------------
home_body = (
 video_hero()
 + '<nav class="service-strip" aria-label="Services"><a href="/home-cleaning">' + icon('home') + '<strong>Home Cleaning</strong><span>A fresh, spotless home.</span></a>'
   '<a href="/office-cleaning">' + icon('building') + '<strong>Office Cleaning</strong><span>A healthier workspace.</span></a>'
   '<a href="/deep-cleaning">' + icon('sparkles') + '<strong>Deep Cleaning</strong><span>A deeper level of clean.</span></a>'
   '<a href="/upholstery-cleaning">' + icon('sofa') + '<strong>Upholstery Cleaning</strong><span>Clean furniture, longer life.</span></a></nav>'
 + '<section class="section"><div class="container"><div class="home-split"><div class="split"><div class="photo"><img src="https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=1200&q=80&auto=format&fit=crop" alt="A clean, bright living room with a grey sofa and plants in Ibadan"></div>'
   '<div class="panel-pale"><p class="kicker">We clean am. You enjoy am.</p><h2>We clean am.<br>You enjoy am.</h2>'
   '<p>KLEEN AM! is a professional cleaning service committed to giving you a cleaner, healthier and more comfortable space. '
   'Whether it is your flat, your family house or your office, we handle the cleaning so you can focus on other things.</p>'
   '<a class="btn dark" href="/about">Learn more &rarr;</a></div></div>'
   '<div class="panel-lime home-price-panel"><h3>Straightforward pricing for everyday cleaning.</h3>'
   '<p>Get clear, honest pricing for the services you need. Home cleaning starts at &#8358;10,000 for a studio or self-contained apartment.</p>'
   '<p><a href="/home-cleaning" style="font-weight:800;color:var(--green-deep)">View prices &rarr;</a></p></div></div></div></section>'
 + '<section class="section tint"><div class="container"><div class="section-head"><p class="kicker">Our services</p><h2>What we clean, and how</h2>'
   '<p>Five services, each with its own scope and price. No hidden charges, and we confirm the price with you before we come.</p></div>'
   '<div class="grid-3">'
   '<article class="card"><img src="https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=1200&q=80&auto=format&fit=crop" alt="Clean living room after home cleaning in Ibadan"><div class="card-body"><h3>Home Cleaning</h3><p>Regular cleaning for flats and houses, dusting, sweeping, mopping, kitchen and bathroom.</p><a class="learn" href="/home-cleaning">Learn more <span class="dot">&rarr;</span></a></div></article>'
   '<article class="card"><img src="https://images.pexels.com/photos/10567271/pexels-photo-10567271.jpeg?auto=compress&cs=tinysrgb&w=1200" alt="A cleaner spraying and wiping an office desk"><div class="card-body"><h3>Office Cleaning</h3><p>Desks, floors, common areas and washrooms, so your team can work in a clean space.</p><a class="learn" href="/office-cleaning">Learn more <span class="dot">&rarr;</span></a></div></article>'
   '<article class="card"><img src="https://images.pexels.com/photos/6197108/pexels-photo-6197108.jpeg?auto=compress&cs=tinysrgb&w=1200" alt="Cleaners deep cleaning a home together"><div class="card-body"><h3>Deep Cleaning</h3><p>A deeper level of clean for lasting freshness, for homes that need more than a regular clean.</p><a class="learn" href="/deep-cleaning">Learn more <span class="dot">&rarr;</span></a></div></article>'
   '</div><div class="grid-2" style="margin-top:1.4rem">'
   '<article class="card"><img src="https://images.pexels.com/photos/4401538/pexels-photo-4401538.jpeg?auto=compress&cs=tinysrgb&w=1200" alt="Vacuuming a fabric chair during upholstery cleaning"><div class="card-body"><h3>Upholstery Cleaning</h3><p>Clean furniture, longer life. Sofas, chairs and other upholstered furniture, priced by the furniture, not by bedrooms.</p><a class="learn" href="/upholstery-cleaning">Learn more <span class="dot">&rarr;</span></a></div></article>'
   '<article class="card"><img src="https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=1200&q=80&auto=format&fit=crop" alt="Clean empty bedroom ready for moving in, Ibadan"><div class="card-body"><h3>Move-in / Move-out Cleaning</h3><p>Moving into a new place, or handing one back? We clean it properly before or after the move.</p><a class="learn" href="/move-in-move-out">Learn more <span class="dot">&rarr;</span></a></div></article>'
   '</div></div></section>'
 + why_section() + how_section()
 + areas_section()
 + faq_html([
   ("Who provides home cleaning in Ibadan?", "KLEEN AM! Cleaning Services provides home cleaning across Ibadan, Oyo State. Book on this website, or call or WhatsApp +234 907 972 4891, and we will confirm your booking by phone or WhatsApp."),
   ("How much does it cost to clean a two-bedroom apartment in Ibadan?", "A single regular home cleaning visit for a 2-bedroom home is ₦22,000. A deep cleaning visit for a 2-bedroom home is ₦40,000. Prices are confirmed before the visit."),
   ("How do I book a cleaner in Ibadan?", "Go to the booking page, choose your service, tell us your area, date and time, and send the request. We will call or WhatsApp you to confirm. A request is not a confirmed appointment until we confirm it."),
   ("Do you clean in Bodija, Akobo, Ring Road and other parts of Ibadan?", "We work across Ibadan, including Bodija, Akobo, Ring Road, Challenge, Oluyole, Jericho, Apata, Moniya, Eleyele and Ologuneru. Confirm your area when you book and we will confirm if we can come."),
   ("What is the difference between regular cleaning and deep cleaning?", "Regular cleaning is routine upkeep: dusting, sweeping, mopping, kitchen and bathroom cleaning. Deep cleaning goes further, with intensive kitchen and bathroom cleaning, hard-to-reach areas and detailed surfaces. See the Deep Cleaning page for the full list."),
 ])
 + cta_band("Ready to book a cleaning?")
)
write_page("index.html", "KLEEN AM! Cleaning Services in Ibadan | Home, Office, Deep & Sofa Cleaning",
 "KLEEN AM! is a cleaning service in Ibadan, Oyo State. Home cleaning, office cleaning, deep cleaning, sofa and upholstery cleaning, and move-in / move-out cleaning. Book online or call +234 907 972 4891.",
 BASE + "/", "index.html", home_body, extra_jsonld=',"hasOfferCatalog":{"@type":"OfferCatalog","name":"Cleaning services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":"Home Cleaning"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"Office Cleaning"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"Deep Cleaning"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"Upholstery Cleaning"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"Move-in / Move-out Cleaning"}}]}')

# ---------------- SERVICES OVERVIEW ----------------
def svc_card(img, alt, title, text, href):
    return (f'<article class="card"><img src="{img}" alt="{alt}"><div class="card-body"><h3>{title}</h3><p>{text}</p>'
            f'<a class="learn" href="{href}">Learn more <span class="dot">&rarr;</span></a></div></article>')
services_body = (
 page_hero("", "Our Cleaning<br><span class=\"lime\">Services</span>",
   "Professional cleaning solutions for your home, office and more.",
   "https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=1200&q=80&auto=format&fit=crop", "Clean living room with a grey sofa in Ibadan",
   '<a href="/">Home</a> &gt; <span class="current">Services</span>')
 + '<section class="section"><div class="container"><div class="grid-3">'
 + svc_card("https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=1200&q=80&auto=format&fit=crop","Clean living room after home cleaning","Home Cleaning","A fresh, spotless home for you and your family. Regular cleaning, priced by property size.","/home-cleaning")
 + svc_card("https://images.pexels.com/photos/10567271/pexels-photo-10567271.jpeg?auto=compress&cs=tinysrgb&w=1200","A cleaner spraying and wiping an office desk","Office Cleaning","A healthier workspace for greater productivity. Priced by quotation.","/office-cleaning")
 + svc_card("https://images.pexels.com/photos/6197108/pexels-photo-6197108.jpeg?auto=compress&cs=tinysrgb&w=1200","Cleaners deep cleaning a home together","Deep Cleaning","A deeper level of clean for lasting freshness.","/deep-cleaning")
 + '</div><div class="grid-3" style="margin-top:1.4rem">'
 + svc_card("https://images.pexels.com/photos/4401538/pexels-photo-4401538.jpeg?auto=compress&cs=tinysrgb&w=1200","Vacuuming a fabric chair during upholstery cleaning","Upholstery Cleaning","Clean furniture, longer life. Priced by your furniture, by quote.","/upholstery-cleaning")
 + svc_card("https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=1200&q=80&auto=format&fit=crop","Empty clean bedroom ready to move into","Move-in / Move-out Cleaning","A proper clean before you move in, or after you move out. Priced by quote.","/move-in-move-out")
 + '<div class="panel-green trusted-panel">' + icon('shield', 'trust-shield') + '<h3>Trusted. Professional. Reliable.</h3><p>With KLEEN AM!, you get more than a clean space. You get peace of mind.</p><p><a class="btn" href="/booking">Book a Cleaning &rarr;</a></p></div>'
 + '</div></div></section>'
 + '<section class="ready-band"><div class="container ready-band-inner"><div class="ready-text">' + icon('calendar', 'ready-ic') + '<div><h3>Ready to book a cleaning?</h3><p>Let&rsquo;s get your space looking its best.</p></div></div><a class="btn dark" href="/booking">Book Now &rarr;</a></div></section>'
)
write_page("services.html", "Cleaning Services in Ibadan | KLEEN AM! Home, Office, Deep & Sofa Cleaning",
 "All KLEEN AM! cleaning services in Ibadan: regular home cleaning, office cleaning, deep cleaning, upholstery cleaning and move-in / move-out cleaning.",
 BASE + "/services", "services.html", services_body)

# ---------------- SERVICE PAGE TEMPLATE ----------------
SVC_CENTRE = {
 "Home Cleaning": ('<div class="svc-photo-stack"><img class="svc-photo-main" src="https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=1200&q=80&auto=format&fit=crop" alt="Clean living room with a grey sofa and plants">'
   '<div class="svc-photo-row"><img src="https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=1200&q=80&auto=format&fit=crop" alt="Clean bedroom with fresh bedding">'
   '<img src="https://images.unsplash.com/photo-1556911220-bff31c812dba?w=1200&q=80&auto=format&fit=crop" alt="Clean modern kitchen"></div></div>'),
 "Office Cleaning": '<img class="svc-photo" src="https://images.pexels.com/photos/10567271/pexels-photo-10567271.jpeg?auto=compress&cs=tinysrgb&w=1200" alt="A cleaner spraying and wiping an office desk">',
 "Deep Cleaning": '<img class="svc-photo" src="https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=1200&q=80&auto=format&fit=crop" alt="Living room after a deep clean, with a beige sofa and plants">',
 "Upholstery Cleaning": '<img class="svc-photo" src="https://images.pexels.com/photos/4401538/pexels-photo-4401538.jpeg?auto=compress&cs=tinysrgb&w=1200" alt="A vacuum nozzle cleaning a fabric chair">',
 "Move-in / Move-out Cleaning": '<img class="svc-photo" src="https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=1200&q=80&auto=format&fit=crop" alt="Clean empty bedroom ready for moving in">',
}
SVC_WHY = {
 "Home Cleaning": ["Safe & effective cleaning", "Trusted & professional", "Eco-friendly products"],
 "Office Cleaning": ["Safe & effective cleaning", "Trusted & professional", "Eco-friendly products"],
 "Deep Cleaning": ["Thorough & professional", "Healthier living space", "Longer-lasting cleanliness"],
 "Upholstery Cleaning": ["Safe & effective cleaning", "Prolongs the life of your furniture", "Eco-friendly products"],
 "Move-in / Move-out Cleaning": ["Safe & effective cleaning", "Trusted & professional", "Eco-friendly products"],
}
SVC_ICONS = {
 "Home Cleaning": ["sparkles", "broom", "layers", "kitchen", "bath"],
 "Office Cleaning": ["monitor", "trash", "broom", "bath"],
 "Deep Cleaning": ["kitchen", "bath", "expand", "sparkles", "broom", "shield"],
 "Upholstery Cleaning": ["sofa", "bed", "droplet", "wind"],
 "Move-in / Move-out Cleaning": ["box", "sparkles", "layers", "expand", "key"],
}
WHY_ICONS = {
 "Safe & effective cleaning": "shield",
 "Trusted & professional": "shield",
 "Eco-friendly products": "leaf",
 "Thorough & professional": "sparkles",
 "Healthier living space": "heart",
 "Longer-lasting cleanliness": "clock",
 "Prolongs the life of your furniture": "refresh",
}
def svc_band(label, slug):
    if label == "Home Cleaning":
        return ('<section class="bottom-band"><div class="container bottom-band-inner"><div class="band-text">' + icon('shield', 'band-ic') + '<div><strong>Trusted. Professional. Reliable.</strong><p>With KLEEN AM!, you get more than a clean space. You get peace of mind.</p></div></div>'
                '<a class="btn" href="/booking?service=home">Book Now &rarr;</a></div></section>')
    if label == "Office Cleaning":
        return ('<section class="bottom-band"><div class="container bottom-band-inner"><div class="band-text">' + icon('shield', 'band-ic') + '<div><strong>Trusted. Professional. Reliable.</strong><p>A cleaner workspace for greater productivity.</p></div></div>'
                '<a class="btn" href="/booking?service=office">Book Now &rarr;</a></div></section>')
    taglines = {"Deep Cleaning": "A deeper clean. A healthier you.", "Upholstery Cleaning": "A cleaner home. A healthier you.", "Move-in / Move-out Cleaning": "A fresh start, in a clean space."}
    return ('<section class="bottom-band"><div class="container bottom-band-inner"><div class="band-text">' + icon('leaf', 'band-leaf') + '<p class="band-tagline">' + taglines.get(label, "A cleaner home. A healthier you.") + '</p></div>'
            '<a class="band-phone" href="tel:+2349079724891">' + icon('phone', 'inline-ic') + '+234 907 972 4891</a></div></section>')

def service_page(fname, title, desc, canonical, label, h1, lead, img, alt, intro, included, pricing_html, faq, service_name, service_desc):
    crumbs = '<a href="/">Home</a> &gt; <a href="/services">Services</a> &gt; <span class="current">' + label + '</span>'
    slug = fname.replace('.html','').replace('-cleaning','').replace('move-in-move-out','move')
    icons = SVC_ICONS.get(label)
    if icons:
        checks = "".join(f"<li>{icon(ic)}<span>{x}</span></li>" for ic, x in zip(icons, included))
        check_class = "icon-list"
    else:
        checks = "".join(f"<li>{icon('check', 'tick')}<span>{x}</span></li>" for x in included)
        check_class = "check-list"
    book_btn = ('<p><a class="btn" href="/booking?service=' + slug + '">Book ' + label + ' &rarr;</a></p>') if label in ("Home Cleaning", "Office Cleaning") else ''
    why_items = "".join(f"<li>{icon(WHY_ICONS.get(w, 'check'))}<span><strong>{w}</strong></span></li>" for w in SVC_WHY.get(label, SVC_WHY["Home Cleaning"]))
    body = (page_hero("", h1, lead, img, alt, crumbs)
      + '<section class="section"><div class="container"><div class="svc-body"><div>'
      + '<p style="font-size:1.12rem">' + intro + '</p>'
      + "<h2 style=\"font-size:1.4rem;margin-top:1.6rem\"><span style=\"background:var(--lime);padding:.2rem .7rem;border-radius:999px\">What's Included?</span></h2>"
      + '<ul class="' + check_class + '">' + checks + '</ul>'
      + book_btn
      + '</div><div>' + SVC_CENTRE.get(label, "") + '</div>'
      + '<div><div class="panel-pale why-panel"><h3>Why Choose KLEEN AM!?</h3>'
      '<ul class="icon-list">' + why_items + '</ul>'
      '<a class="btn dark" href="/booking?service=' + slug + '">Book Now &rarr;</a></div></div></div></div></section>'
      + '<section class="section tint"><div class="container"><div class="section-head"><p class="kicker">Pricing</p><h2>Pricing for ' + label.lower() + '</h2></div>'
      + pricing_html + '</div></section>'
      + faq_html(faq) + svc_band(label, slug))
    write_page(fname, title, desc, canonical, "services.html", body,
               scripts='<script src="assets/js/pricing.js"></script>')
    with open(fname, encoding='utf-8') as f: content = f.read()
    content = content.replace('</head>', service_jsonld(service_name, service_desc, canonical) + faq_jsonld(faq) + '</head>')
    with open(fname, 'w', encoding='utf-8') as f: f.write(content)


service_page("home-cleaning.html",
 "Home Cleaning in Ibadan | Regular House Cleaning Prices | KLEEN AM!",
 "Regular home cleaning in Ibadan from ₦10,000 for a studio, ₦15,000 for 1 bedroom, ₦22,000 for 2 bedrooms, ₦30,000 for 3 bedrooms and ₦40,000 for 4 bedrooms. Book online or call +234 907 972 4891.",
 BASE + "/home-cleaning", "Home Cleaning", "Home <span class=\"lime\">Cleaning</span>",
 "A fresher, cleaner home for you and your family.",
 "https://images.pexels.com/photos/6197046/pexels-photo-6197046.jpeg?auto=compress&cs=tinysrgb&w=1200", "A woman in orange gloves wiping a table in a bright living room",
 "Our home cleaning service is designed to keep your living space fresh, tidy and healthy. From dusting and mopping to detailed cleaning, we handle the work so you can enjoy a cleaner, more comfortable home. This is routine cleaning for homes that are already lived in and looked after, not a one-off heavy clean. If your place has not been cleaned in a long time, look at Deep Cleaning instead.",
 ["Dusting and surface cleaning","Sweeping and mopping","General tidying","Kitchen cleaning","Bathroom cleaning"],
 '<div data-price-table="homeCleaning"><p>Loading prices...</p></div>'
 '<p style="margin-top:1rem;color:var(--muted)">Prices are per single visit, based on property size. We confirm the price with you before the visit.</p>'
 '<h3 style="margin-top:2rem">Recurring packages</h3><div data-recurring-table="homeCleaning"></div>'
 '<p style="margin-top:1rem;color:var(--muted)">Home Essential is one visit a week, 4 visits a month, at 4 times the single-visit rate. Home Plus is two visits a week, 8 visits a month, with a 5% discount. Home Complete is three visits a week, 12 visits a month, priced as a custom quotation.</p>'
 '<div class="calculator" id="homeCalc"><h3>Price calculator</h3><div class="form-row"><div><label for="calcProperty">Property size</label><select id="calcProperty"><option value="">Select property size</option><option value="studio">Studio / Self-contained</option><option value="1bed">1 Bedroom</option><option value="2bed">2 Bedrooms</option><option value="3bed">3 Bedrooms</option><option value="4bed">4 Bedrooms</option></select></div><div><label for="calcPlan">Package</label><select id="calcPlan"><option value="">Select package</option><option>Single visit</option><option>Home Essential</option><option>Home Plus</option><option>Home Complete</option></select></div></div><div class="calc-result" id="calcResult"><p>Choose your property size and a package to see the price.</p></div></div>',
 [("How much does it cost to clean a two-bedroom apartment in Ibadan?", "A single regular home cleaning visit for a 2-bedroom home is ₦22,000. For 1 bedroom it is ₦15,000, for 3 bedrooms ₦30,000, and for 4 bedrooms ₦40,000. A studio or self-contained apartment is ₦10,000."),
  ("What is included in regular home cleaning?", "Dusting and surface cleaning, sweeping and mopping, general tidying, kitchen cleaning and bathroom cleaning."),
  ("What is the difference between regular cleaning and deep cleaning?", "Regular cleaning is routine upkeep for a home that is already looked after. Deep cleaning is intensive: detailed kitchen and bathroom cleaning, hard-to-reach areas and detailed surfaces. Deep cleaning costs more because it takes longer and goes further."),
  ("Can I book the same cleaner every week?", "Yes. Home Essential is one visit a week (4 a month), Home Plus is two visits a week (8 a month, with a 5% discount), and Home Complete is three visits a week (12 a month, custom quotation). Tell us what you need when you book."),
  ("How do I book home cleaning in Ibadan?", "Use the booking page, choose Home Cleaning, tell us your property size, area, date and time, and send the request. We will call or WhatsApp you to confirm before the visit.")],
 "Home Cleaning", "Regular home cleaning in Ibadan, priced by property size.")

# Office Cleaning
service_page("office-cleaning.html",
 "Office Cleaning in Ibadan | Commercial Cleaning | KLEEN AM!",
 "Office cleaning in Ibadan for desks, floors, common areas, washrooms and waste disposal. Priced by custom quotation, based on your premises and requirements.",
 BASE + "/office-cleaning", "Office Cleaning", "Office <span class=\"lime\">Cleaning</span>",
 "A clean workspace. A more productive you.",
 "https://images.pexels.com/photos/10567271/pexels-photo-10567271.jpeg?auto=compress&cs=tinysrgb&w=1200", "A cleaner spraying and wiping an office desk",
 "Our office cleaning service is designed to keep your workspace fresh, hygienic and professional. We handle the cleaning, so you can focus on what matters. Whether it is a small office, a shop or a larger workspace, we agree the scope and the price with you first.",
 ["Desks, surfaces and equipment","Bins and waste disposal","Floors and common areas","Restrooms and wash areas"],
 '<div class="panel-pale" style="border-radius:14px;padding:1.6rem"><h3>Custom quotation</h3><p>Office cleaning is priced by quotation, based on the size of your premises, how often you want cleaning, and what you need done. There is no fixed rate card for offices, because no two workspaces are the same.</p><p>Send a booking request with your premises type, approximate size and frequency, and we will confirm your quote before any work starts.</p><p><a class="btn dark" href="/booking?service=office">Request an office quote &rarr;</a></p></div>',
 [("How much does office cleaning cost in Ibadan?", "Office cleaning is priced by custom quotation. It depends on the size of your premises, how often you want cleaning, and what is included. Send a booking request and we will confirm your quote before any work starts."),
  ("What does office cleaning include?", "Desks and work surfaces, floors, common areas, washrooms and waste disposal. Tell us if you need anything else and we will include it in the quote."),
  ("Can you clean our office after work hours?", "Tell us your preferred time when you book. We will confirm what is possible when we call you back."),
  ("How do I arrange office cleaning in Ibadan?", "Use the booking page, choose Office Cleaning, and tell us about your premises and how often you want cleaning. We will call or WhatsApp you to discuss the quote.")],
 "Office Cleaning", "Office and commercial cleaning in Ibadan, priced by custom quotation.")

# Deep Cleaning
service_page("deep-cleaning.html",
 "Deep Cleaning in Ibadan | Intensive House Cleaning Prices | KLEEN AM!",
 "Deep cleaning in Ibadan: 1 bedroom ₦30,000, 2 bedrooms ₦40,000, 3 bedrooms ₦55,000. Intensive kitchen and bathroom cleaning, hard-to-reach areas and detailed surfaces.",
 BASE + "/deep-cleaning", "Deep Cleaning", "Deep <span class=\"lime\">Cleaning</span>",
 "A deeper clean for a healthier, fresher space.",
 "https://images.pexels.com/photos/6197108/pexels-photo-6197108.jpeg?auto=compress&cs=tinysrgb&w=1200", "Three cleaners deep cleaning a kitchen and dining room together",
 "Our Deep Cleaning service goes beyond the surface. We remove built-up dirt, bacteria and hidden grime, giving your space a truly fresh start. Choose deep cleaning when your home has not had a proper clean in a while, after renovation or dust build-up, or before a new season. It is not the same as regular cleaning, it takes longer and it goes further.",
 ["Intensive kitchen cleaning","Detailed bathroom cleaning","Hard-to-reach areas","Detailed surfaces","Intensive floor cleaning","Sanitization of high-touch surfaces"],
 '<div data-price-table="deepCleaning"><p>Loading prices...</p></div>'
 '<p style="margin-top:1rem;color:var(--muted)">Prices are per visit, based on property size. There is no fixed rate for a 4-bedroom deep clean yet, ask for a quote and we will confirm the price before we come.</p>'
 '<div class="calculator" id="deepCalc"><h3>Price calculator</h3><label for="deepProperty">Property size</label><select id="deepProperty"><option value="">Select property size</option><option value="1bed">1 Bedroom</option><option value="2bed">2 Bedrooms</option><option value="3bed">3 Bedrooms</option></select><div class="calc-result" id="deepResult"><p>Choose your property size to see the price.</p></div></div>',
 [("What is included in deep cleaning?", "Intensive kitchen cleaning, detailed bathroom cleaning, hard-to-reach areas, detailed surfaces, intensive floor cleaning and sanitization of high-touch surfaces."),
  ("How much does deep cleaning cost in Ibadan?", "For a 1-bedroom home it is ₦30,000, for 2 bedrooms ₦40,000, and for 3 bedrooms ₦55,000. There is no fixed 4-bedroom rate yet, so ask for a quote."),
  ("What is the difference between regular cleaning and deep cleaning?", "Regular cleaning is routine upkeep: dusting, sweeping, mopping, kitchen and bathroom. Deep cleaning is intensive and takes longer, covering built-up dirt, hard-to-reach areas and detailed surfaces."),
  ("When should I book deep cleaning instead of regular cleaning?", "When your home has not had a proper clean in a long time, after renovation or heavy dust, when you are moving in, or when you want a proper reset before going back to regular cleaning.")],
 "Deep Cleaning", "Intensive deep cleaning in Ibadan, priced by property size.")

# Upholstery Cleaning
service_page("upholstery-cleaning.html",
 "Sofa & Upholstery Cleaning in Ibadan | KLEEN AM!",
 "Sofa and upholstery cleaning in Ibadan for single-seaters, 2-seaters, 3-seaters, larger and sectional sofas, chairs and mattresses. Priced by your furniture, by quote.",
 BASE + "/upholstery-cleaning", "Upholstery Cleaning", "Upholstery <span class=\"lime\">Cleaning</span>",
 "Refresh your furniture. Enjoy a cleaner, healthier home.",
 "https://images.pexels.com/photos/4401538/pexels-photo-4401538.jpeg?auto=compress&cs=tinysrgb&w=1200", "Vacuuming a fabric chair during upholstery cleaning",
 "Our upholstery cleaning service removes dirt, stains and allergens from your sofas, chairs and other upholstered furniture, leaving them fresh, soft and long-lasting. If your sofa has seen better days, if there are stains the children or visitors left behind, or if the dust is starting to bother you, this is the service for it.",
 ["Sofa and chair cleaning","Mattress cleaning","Stain removal","Odour elimination"],
 '<div class="panel-pale" style="border-radius:14px;padding:1.6rem"><h3>Priced by your furniture, not by bedrooms</h3><p>Upholstery cleaning is priced from the furniture itself: how many single-seaters, 2-seaters, 3-seaters, larger or sectional sofas you have, and any other upholstered furniture. We never use bedroom count for sofa cleaning. There is no fixed price list here, because the price depends on what you actually have.</p></div>'
 '<div class="calculator" id="uphCalc" style="margin-top:1.2rem"><h3>Build your furniture list</h3><p>Tell us what you have. We will confirm your price when we call you back.</p>'
 '<div class="form-row"><div><label for="uphSingle">Single-seaters</label><input type="number" id="uphSingle" min="0" value="0"></div><div><label for="uphTwo">2-seaters</label><input type="number" id="uphTwo" min="0" value="0"></div></div>'
 '<div class="form-row"><div><label for="uphThree">3-seaters</label><input type="number" id="uphThree" min="0" value="0"></div><div><label for="uphLarger">Larger / sectional sofas</label><input type="number" id="uphLarger" min="0" value="0"></div></div>'
 '<label for="uphOther">Other furniture (e.g. dining chairs, mattress)</label><input type="text" id="uphOther" placeholder="Describe any other upholstered furniture">'
 '<div class="calc-result" id="uphResult"><p>Add your furniture above to build your list.</p></div>'
 '<p style="margin-top:1rem"><a class="btn" href="/booking?service=upholstery">Book with this furniture list &rarr;</a></p></div>',
 [("How do I book sofa cleaning in Ibadan?", "Use the booking page, choose Upholstery Cleaning, and list your sofas: how many single-seaters, 2-seaters, 3-seaters, larger or sectional sofas, and any other furniture. We will call or WhatsApp you to confirm your price."),
  ("How is upholstery cleaning priced?", "By the furniture, not by the size of your house. The price depends on how many seats and what type of furniture you have. There is no fixed published price, so we confirm your quote before the visit."),
  ("What is included in upholstery cleaning?", "Sofa and chair cleaning, mattress cleaning, stain removal and odour elimination."),
  ("Can you clean a sectional or L-shaped sofa?", "Yes. Tell us it is a sectional or L-shaped sofa when you book, and describe its size if you can.")],
 "Upholstery Cleaning", "Sofa and upholstery cleaning in Ibadan, priced by furniture.")

# Move-in / Move-out
service_page("move-in-move-out.html",
 "Move-in & Move-out Cleaning in Ibadan | KLEEN AM!",
 "Move-in and move-out cleaning in Ibadan. A proper clean before you move into a new place, or after you move out. Price depends on property type and size, request a quote.",
 BASE + "/move-in-move-out", "Move-in / Move-out Cleaning", "Move-in /<br><span class=\"lime\">Move-out Cleaning</span>",
 "Moving in, or moving out? Start clean, or leave it clean.",
 "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=1200&q=80&auto=format&fit=crop", "A clean empty bedroom ready for moving in, Ibadan",
 "Moving is stressful enough without cleaning on top of it. Our move-in / move-out cleaning gives a new place a proper clean before you settle in, or leaves the place you are leaving in good shape. This is different from regular cleaning and from deep cleaning: it covers the whole empty space, including the areas you only see properly when the furniture is gone.",
 ["Full clean of the empty property","Kitchen and bathroom cleaning","Floors, walls and surfaces","Hard-to-reach areas","Ready for new occupants, or ready to hand back"],
 '<div class="panel-pale" style="border-radius:14px;padding:1.6rem"><h3>Price depends on your property</h3><p>Move-in / move-out cleaning is priced by property type and size. Tell us whether you are moving in or moving out, the property type, the number of bedrooms and the condition of the place, and we will confirm your price before we come. No payment is taken when you book.</p><p><a class="btn dark" href="/booking?service=move">Request a move-in / move-out quote &rarr;</a></p></div>'
 '<div class="note"><strong>How this is different:</strong> Regular cleaning is routine upkeep for a lived-in home. Deep cleaning is an intensive clean of a lived-in home. Move-in / move-out cleaning is a full clean of an empty property, before you move in or after you move out.</div>',
 [("How do I arrange move-out cleaning in Ibadan?", "Use the booking page, choose Move-in / Move-out Cleaning, select move-out, and tell us the property type, bedrooms and condition. We will call or WhatsApp you to confirm the price and the date."),
  ("What is the difference between move-out cleaning and deep cleaning?", "Deep cleaning is an intensive clean of a home you still live in. Move-in / move-out cleaning is a full clean of an empty property, including areas that are only reachable when the furniture is out."),
  ("How much does move-in cleaning cost?", "The price depends on the property type and size. There is no fixed price published for this service yet. Send a booking request and we will confirm your price before the visit."),
  ("When should I book move-in cleaning?", "As soon as you have the keys and a date. Book early so we can clean before your furniture and boxes arrive.")],
 "Move-in / Move-out Cleaning", "Move-in and move-out cleaning in Ibadan, priced by quote.")

# ---------------- ABOUT ----------------
about_body = (
 page_hero("About KLEEN AM!", "A Cleaner Space.<br><span class=\"lime\">A Healthier You.</span>",
   "KLEEN AM! is a professional cleaning service committed to creating clean, fresh and healthy spaces for homes and businesses.",
   "https://images.pexels.com/photos/6197046/pexels-photo-6197046.jpeg?auto=compress&cs=tinysrgb&w=1200", "A woman in orange gloves wiping a table in a bright living room",
   '<a href="/">Home</a> &gt; <span class="current">About</span>')
 + '<section class="section"><div class="container"><div class="about-grid"><div><p class="kicker">Our story</p><h2>Built on Trust,<br>Driven by Care.</h2>'
   '<p>KLEEN AM! was founded with a simple goal, to make professional cleaning accessible, reliable and stress-free. '
   'We understand the value of a clean space, and we are here to deliver that with excellence.</p>'
   '<p>We started in Ibadan because this is home, and because finding someone reliable to clean your house should not be hard. '
   'You should be able to book, know what you are paying, know who is coming, and come back to a space that feels good to live in.</p>'
   '<h3 style="margin-top:1.6rem">How we work</h3><p>We keep it simple. You tell us what you need, we confirm the price and the date, we come and do the work properly, '
   'and we check that you are happy with it. If something is not right, tell us. We would rather fix it than lose your trust.</p></div>'
   '<div><img class="about-team" src="https://images.pexels.com/photos/6197108/pexels-photo-6197108.jpeg?auto=compress&cs=tinysrgb&w=1200" alt="Three cleaners in matching uniforms cleaning a kitchen and dining room together"></div>'
   '<div><p class="kicker">Our values</p><ul class="icon-list">'
   '<li>' + icon('clock') + '<span><strong>Reliability</strong>You can count on us.</span></li>'
   '<li>' + icon('star') + '<span><strong>Quality</strong>We never compromise.</span></li>'
   '<li>' + icon('heart') + '<span><strong>Care</strong>Your space matters.</span></li>'
   '<li>' + icon('briefcase') + '<span><strong>Professionalism</strong>Always, in all we do.</span></li></ul></div></div></div></section>'
 + '<section class="about-band"><div class="container about-band-inner">' + icon('leaf', 'about-leaf') + '<div><h2>Cleaner Spaces.<br><span class=\"lime\">Greater Peace of Mind.</span></h2>'
   '<p>Whether at home or in the office, KLEEN AM! is your trusted partner for a cleaner, healthier environment.</p></div>'
   '<a class="btn" href="/booking">Book a Cleaning &rarr;</a>'
   '<span class="about-band-logo"><img src="/api/email-image?img=icon" alt="KLEEN AM! house and leaf logo" width="512" height="386"></span></div></section>'
 + '<section class="trust-strip"><div class="container trust-strip-inner"><span>' + icon('shield', 'inline-ic') + 'Trusted &amp; Professional</span><span>' + icon('leaf', 'inline-ic') + 'Eco-Friendly Products</span><span>' + icon('clock', 'inline-ic') + 'Flexible Scheduling</span><span>' + icon('pin', 'inline-ic') + 'Ibadan &amp; Beyond</span></div></section>'
)
write_page("about.html", "About KLEEN AM! | Cleaning Service in Ibadan, Oyo State",
 "About KLEEN AM! Cleaning Services in Ibadan: a professional cleaning service built on trust, driven by care. Home, office, deep and upholstery cleaning.",
 BASE + "/about", "about.html", about_body)

# ---------------- CONTACT ----------------
contact_body = (
 page_hero("Get in touch", "We&rsquo;re Here<br><span class=\"lime\">to Help</span>",
   "Have a question, need a quote, or want to book a service? Reach out to us.",
   "https://images.pexels.com/photos/7513111/pexels-photo-7513111.jpeg?auto=compress&cs=tinysrgb&w=1200", "Rubber gloves, a cloth and a spray bottle on a table",
   '<a href="/">Home</a> &gt; <span class="current">Contact</span>')
 + '<section class="section"><div class="container"><div class="grid-2"><div><h2>Contact Information</h2><p>Reach us through any of the channels below.</p>'
   '<ul class="icon-list"><li>' + icon('phone') + '<span><strong><a href="tel:+2349079724891">+234 907 972 4891</a></strong>Call or WhatsApp</span></li>'
   '<li>' + icon('mail') + '<span><strong><a href="mailto:contact@kleenam.name.ng">contact@kleenam.name.ng</a></strong>Send us an email</span></li>'
   '<li>' + icon('pin') + '<span><strong>Ibadan and Beyond</strong>Serving homes and businesses in Ibadan, Oyo State</span></li></ul>'
   '<p style="margin-top:1rem"><a class="btn dark" href="https://wa.me/2349079724891">Chat on WhatsApp &rarr;</a></p>'
   '<p class="follow-title"><strong>Follow Us</strong></p><div class="follow-us">'
   '<a href="#" aria-label="KLEEN AM on Instagram"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="#fff" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="#fff" stroke-width="2"/><circle cx="17.2" cy="6.8" r="1.3" fill="#fff"/></svg></a>'
   '<a href="#" aria-label="KLEEN AM on X"><svg viewBox="0 0 24 24"><path d="M4 4 L20 20 M20 4 L4 20" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/></svg></a>'
   '<a href="#" aria-label="KLEEN AM on YouTube"><svg viewBox="0 0 24 24"><rect x="2.5" y="5" width="19" height="14" rx="4" fill="none" stroke="#fff" stroke-width="2"/><path d="M10 9.5 L15.5 12 L10 14.5 Z" fill="#fff"/></svg></a></div>'
   '<div class="panel-pale" style="border-radius:14px;padding:1.4rem;margin-top:1.4rem"><h3>Service area</h3><p>We work across Ibadan, including Bodija, Akobo, Ring Road, Challenge, Oluyole, Jericho, Apata, Moniya, Eleyele and Ologuneru. '
   'Confirm your area when you book and we will confirm if we can come. We do not publish a street address or fixed operating hours, because we come to you.</p></div></div>'
   '<div><h2>Send Us a Message</h2><p>We will get back to you as soon as possible.</p>'
   '<form id="contactForm" novalidate><div class="form-row"><div><label for="cName">Your Name</label><input id="cName" name="name" required autocomplete="name"></div>'
   '<div><label for="cEmail">Your Email</label><input id="cEmail" name="email" type="email" required autocomplete="email"></div></div>'
   '<label for="cService">Service (optional)</label><select id="cService"><option value="">General enquiry</option><option>Home Cleaning</option><option>Office Cleaning</option><option>Deep Cleaning</option><option>Upholstery Cleaning</option><option>Move-in / Move-out Cleaning</option></select>'
   '<label for="cSubject">Subject</label><input id="cSubject" name="subject">'
   '<label for="cMessage">Your Message</label><textarea id="cMessage" name="message" required></textarea>'
   '<div style="position:absolute;left:-9999px" aria-hidden="true"><label>Website<input id="cWebsite" name="website" tabindex="-1" autocomplete="off"></label></div>'
   '<label class="consent" for="cConsent"><input id="cConsent" type="checkbox" required><span>I agree that KLEEN AM! can contact me about this enquiry by email, phone or WhatsApp, as explained in the <a href="/privacy" target="_blank" rel="noopener">privacy policy</a>.</span></label>'
   '<p class="form-error" id="contactError">Please fill in your name, a valid email and your message.</p>'
   '<p style="margin-top:1rem"><button class="btn dark" id="cSubmit" type="submit" style="width:100%;justify-content:center">Send Message &rarr;</button></p></form>'
   '<div class="confirm-box" id="contactConfirmation" style="display:none"><h3>Message received.</h3><p id="contactEmailStatus">Thank you, we have your message. To reach us faster, send it on WhatsApp or email as well:</p>'
   '<p style="margin-top:1rem"><a class="btn" id="contactWhatsApp" href="#" target="_blank" rel="noopener">Send on WhatsApp</a> <a class="btn dark" id="contactEmailLink" href="#">Send by Email</a></p></div>'
   '</div></div></div></section>'
 + '<section class="map-band"><div class="container map-band-inner">'
   '<div class="map-card"><svg viewBox="0 0 400 190" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="190" fill="#dcefe4"/><path d="M0 60 H400 M0 120 H400 M80 0 V190 M200 0 V190 M320 0 V190" stroke="#ffffff" stroke-width="10" fill="none"/><path d="M0 90 H400 M140 0 V190 M260 0 V190" stroke="#ffffff" stroke-width="5" fill="none"/><rect x="30" y="30" width="40" height="24" fill="#b8dcc4"/><rect x="240" y="140" width="52" height="30" fill="#b8dcc4"/><circle cx="200" cy="95" r="14" fill="#0B5D3B"/><circle cx="200" cy="95" r="6" fill="#D9FF4F"/></svg><span class="map-pin">' + icon('pin', 'inline-ic') + 'Ibadan, Nigeria</span></div>'
   '<div class="map-cta"><h2>Let&rsquo;s Keep<br><span class=\"lime\">Your Space Clean!</span></h2><p>Book a cleaning today and enjoy a fresher, healthier environment.</p><a class="btn" href="/booking">Book a Cleaning &rarr;</a></div>'
   '</div></section>'
)
write_page("contact.html", "Contact KLEEN AM! Cleaning Services in Ibadan | +234 907 972 4891",
 "Contact KLEEN AM! Cleaning Services in Ibadan: call or WhatsApp +234 907 972 4891, email contact@kleenam.name.ng, or send an enquiry. Serving homes and businesses across Ibadan.",
 BASE + "/contact", "contact.html", contact_body, scripts='<script src="assets/js/booking.js"></script>')

# ---------------- BOOKING ----------------
booking_body = (
 page_hero('Book a cleaning', 'Let&rsquo;s Get<br><span class="lime">Your Space Clean!</span>',
   'Schedule your cleaning service in just a few clicks. Fast. Easy. Reliable.',
   'https://images.pexels.com/photos/6197046/pexels-photo-6197046.jpeg?auto=compress&cs=tinysrgb&w=1200', 'A woman in orange gloves wiping a table in a bright living room',
   '<a href="/">Home</a> &gt; <span class="current">Booking</span>')
 + '<section class="booking-section"><div class="container"><div class="booking-card"><div class="booking-grid"><div class="booking-main"><div id="bookingFormWrap">'
   '<form id="bookingForm" novalidate>'
   '<h2 class="step-title">' + icon('list', 'step-ic') + '1. Select Service</h2><p class="step-sub">Choose the cleaning service you need.</p>'
   '<div class="service-pick" role="group" aria-label="Select service">'
   '<button type="button" data-service="home">' + icon('home') + 'Home Cleaning</button>'
   '<button type="button" data-service="office">' + icon('building') + 'Office Cleaning</button>'
   '<button type="button" data-service="deep">' + icon('sparkles') + 'Deep Cleaning</button>'
   '<button type="button" data-service="upholstery">' + icon('sofa') + 'Upholstery Cleaning</button>'
   '<button type="button" data-service="move">' + icon('box') + 'Move-in / Move-out</button></div>'
   '<div class="svc-select-wrap"><label for="fService">Service</label><select id="fService" required><option value="home">Home Cleaning</option><option value="office">Office Cleaning</option><option value="deep">Deep Cleaning</option><option value="upholstery">Upholstery Cleaning</option><option value="move">Move-in / Move-out Cleaning</option></select></div>'
   '<div id="estimateBox" class="note"><p>See the price calculator on the service page before you book, or ask us to confirm the price when we call you.</p></div>'
   '<h2 class="step-title">' + icon('home', 'step-ic') + '2. Property Details</h2><p class="step-sub">Tell us about your space.</p>'
   '<div class="cond-fields" id="cond-home"><label for="fPropertyType">Apartment type</label><select id="fPropertyType"><option value="">Select Apartment Type</option><option>Studio / Self-contained</option><option>Flat</option><option>House</option><option>Duplex</option></select><p class="field-error" data-error-for="fPropertyType"></p><label for="fBedrooms">Bedroom count</label><select id="fBedrooms"><option value="">Select bedrooms</option><option>Studio / Self-contained</option><option>1 Bedroom</option><option>2 Bedrooms</option><option>3 Bedrooms</option><option>4 Bedrooms</option><option>5+ Bedrooms</option></select><p class="field-error" data-error-for="fBedrooms"></p><label for="fSizeHome">Approximate size</label><div class="size-input"><input id="fSizeHome" type="number" min="0" inputmode="numeric" placeholder="e.g. 85"><span>m&sup2;</span></div></div>'
   '<div class="cond-fields" id="cond-deep"><label for="fPropertyType2">Property type</label><select id="fPropertyType2"><option value="">Select property type</option><option>Studio / Self-contained</option><option>Flat</option><option>House</option><option>Duplex</option></select><label for="fBedrooms2">Bedroom count</label><select id="fBedrooms2"><option value="">Select bedrooms</option><option>1 Bedroom</option><option>2 Bedrooms</option><option>3 Bedrooms</option><option>4+ Bedrooms</option></select><label for="fCondition">Property condition</label><select id="fCondition"><option value="">Select condition</option><option>Regularly cleaned</option><option>Not cleaned in a while</option><option>After renovation</option><option>Heavy dirt / stains</option></select><p class="field-error" data-error-for="fCondition"></p><label for="fSpecial">Special requirements</label><textarea id="fSpecial" placeholder="e.g. focus on kitchen, pet-friendly, etc."></textarea><label for="fSizeDeep">Approximate size</label><div class="size-input"><input id="fSizeDeep" type="number" min="0" inputmode="numeric" placeholder="e.g. 85"><span>m&sup2;</span></div></div>'
   '<div class="cond-fields" id="cond-office"><label for="fPremisesType">Premises type</label><select id="fPremisesType"><option value="">Select premises type</option><option>Office</option><option>Shop</option><option>Restaurant / cafe</option><option>School / training centre</option><option>Other workspace</option></select><p class="field-error" data-error-for="fPremisesType"></p><label for="fApproxSize">Approximate size (optional)</label><input id="fApproxSize" placeholder="e.g. 3 rooms, about 120 sqm"><label for="fFrequency">Cleaning frequency</label><select id="fFrequency"><option value="">Select frequency</option><option>One-off</option><option>Daily</option><option>Weekly</option><option>Twice a week</option><option>Monthly</option></select><p class="field-error" data-error-for="fFrequency"></p><label for="fRequirements">Requirements</label><textarea id="fRequirements" placeholder="Tell us what you need cleaned and how often."></textarea></div>'
   '<div class="cond-fields" id="cond-upholstery"><div class="form-row"><div><label for="fSingle">Single-seaters</label><input id="fSingle" type="number" min="0" value="0"></div><div><label for="fTwo">2-seaters</label><input id="fTwo" type="number" min="0" value="0"></div></div><div class="form-row"><div><label for="fThree">3-seaters</label><input id="fThree" type="number" min="0" value="0"></div><div><label for="fLarger">Larger / sectional sofas</label><input id="fLarger" type="number" min="0" value="0"></div></div><label for="fOtherFurniture">Other furniture</label><input id="fOtherFurniture" placeholder="e.g. 4 dining chairs, 1 mattress"></div>'
   '<div class="cond-fields" id="cond-move"><label for="fMoveType">Move-in or move-out?</label><select id="fMoveType"><option value="">Select one</option><option>Move-in cleaning</option><option>Move-out cleaning</option></select><p class="field-error" data-error-for="fMoveType"></p><label for="fPropertyType3">Property type</label><select id="fPropertyType3"><option value="">Select property type</option><option>Studio / Self-contained</option><option>Flat</option><option>House</option><option>Duplex</option></select><label for="fBedrooms3">Bedroom count</label><select id="fBedrooms3"><option value="">Select bedrooms</option><option>Studio / Self-contained</option><option>1 Bedroom</option><option>2 Bedrooms</option><option>3 Bedrooms</option><option>4 Bedrooms</option><option>5+ Bedrooms</option></select><label for="fCondition2">Property condition</label><select id="fCondition2"><option value="">Select condition</option><option>Empty and fairly clean</option><option>Needs a proper clean</option><option>Heavy dirt / stains</option><option>After renovation</option></select><label for="fSizeMove">Approximate size</label><div class="size-input"><input id="fSizeMove" type="number" min="0" inputmode="numeric" placeholder="e.g. 85"><span>m&sup2;</span></div></div>'
   '<h3 class="subhead">Your details</h3>'
   '<div class="form-row"><div><label for="fName">Full name</label><input id="fName" autocomplete="name" required><p class="field-error" data-error-for="fName"></p></div>'
   '<div><label for="fPhone">Phone number</label><input id="fPhone" type="tel" autocomplete="tel" placeholder="0907 972 4891" required><p class="field-error" data-error-for="fPhone"></p></div></div>'
   '<label for="fEmail">Email</label><input id="fEmail" type="email" autocomplete="email" required><p class="field-error" data-error-for="fEmail"></p>'
   '<label for="fArea">Location / area in Ibadan</label><input id="fArea" placeholder="e.g. Bodija, Akobo, Ring Road" required><p class="field-error" data-error-for="fArea"></p>'
   '<h2 class="step-title">' + icon('calendar', 'step-ic') + '3. Preferred Date &amp; Time</h2><p class="step-sub">When would you like us to come?</p>'
   '<div class="form-row"><div><label for="fDate">Select Date</label><input id="fDate" type="date" required><p class="field-error" data-error-for="fDate"></p></div>'
   '<div><label for="fTime">Select Time</label><select id="fTime" required><option value="">Select time</option><option>Morning (8am - 11am)</option><option>Midday (11am - 2pm)</option><option>Afternoon (2pm - 5pm)</option><option>Evening (5pm - 7pm)</option></select><p class="field-error" data-error-for="fTime"></p></div></div>'
   '<h2 class="step-title">' + icon('chat', 'step-ic') + '4. Additional Notes</h2><p class="step-sub">Any special requests? (Optional)</p>'
   '<label for="fNotes">Additional notes (optional)</label><textarea id="fNotes" placeholder="e.g. focus on kitchen, pet-friendly, etc."></textarea>'
   '<div style="position:absolute;left:-9999px" aria-hidden="true"><label>Website<input id="fWebsite" name="website" tabindex="-1" autocomplete="off"></label></div>'
   '<label class="consent" for="fConsent"><input id="fConsent" type="checkbox" required><span>I agree that KLEEN AM! can contact me about this booking by phone, WhatsApp and email, and I have read the <a href="/privacy" target="_blank" rel="noopener">privacy policy</a>.</span></label>'
   '<p class="field-error" data-error-for="fConsent"></p>'
   '<p class="form-error" id="formError"></p>'
   '<p style="margin-top:1.2rem"><button class="btn dark" id="submitBooking" type="submit" style="width:100%;justify-content:center">Confirm Booking &rarr;</button></p>'
   '<div class="booking-trust"><span>' + icon('shield', 'inline-ic') + 'Trusted &amp; Professional</span><span>' + icon('leaf', 'inline-ic') + 'Eco-Friendly Products</span><span>' + icon('clock', 'inline-ic') + 'Flexible Scheduling</span><span>' + icon('star', 'inline-ic') + 'Satisfaction Guaranteed</span></div>'
   '<p style="font-size:.92rem;color:var(--muted);margin-top:.8rem">Sending this form is a booking request, not a confirmed appointment. KLEEN AM! will call or WhatsApp you to confirm the price, date and time.</p>'
   '</form></div>'
   '<div class="confirm-box" id="bookingConfirmation" style="display:none"><h2>Request received.</h2><p>Thank you. Your booking reference is:</p><p class="ref" id="confRef"></p>'
   '<table class="summary-table" id="confSummary"></table>'
   '<p><strong>This request is received, not yet confirmed.</strong> KLEEN AM! will confirm by phone or WhatsApp. To speed things up, send your booking on WhatsApp now:</p>'
   '<p id="confEmailStatus"></p>'
   '<p style="margin-top:1rem"><a class="btn" id="confWhatsApp" href="#" target="_blank" rel="noopener">Send on WhatsApp</a> <a class="btn dark" id="confEmail" href="#">Send by Email</a></p>'
   '<p style="margin-top:1rem"><a href="/booking">Make another booking</a></p></div>'
   '</div><aside class="booking-aside"><div class="panel-pale booking-why"><h3>Why Book With KLEEN AM?</h3>'
   '<ul class="icon-list"><li>' + icon('shield') + '<span><strong>Trusted and Professional</strong>A team you can rely on.</span></li>'
   '<li>' + icon('leaf') + '<span><strong>Eco-Friendly Products</strong>Safe for your family and the environment.</span></li>'
   '<li>' + icon('clock') + '<span><strong>Flexible Scheduling</strong>Book at your convenience.</span></li>'
   '<li>' + icon('star') + '<span><strong>Satisfaction Guaranteed</strong>We are not happy until you are.</span></li></ul></div>'
   '<div class="panel-green booking-panel"><h3 style="color:#fff">Cleaner Space.<br><span class="lime">Healthier You.</span></h3>'
   '<p style="color:#d7e8dd">Questions? Call or WhatsApp <a href="tel:+2349079724891" style="color:#fff">+234 907 972 4891</a> or email <a href="mailto:contact@kleenam.name.ng" style="color:#fff">contact@kleenam.name.ng</a>.</p></div></aside>'
   '</div></div></div></section>'
 + faq_html([
   ("How do I book a cleaner in Ibadan?", "Choose your service on this page, fill in your name, phone, area, date and time, and send the request. We will call or WhatsApp you to confirm. A request is not a confirmed appointment until we confirm it."),
   ("Do I pay when I book?", "No. No payment is taken when you book. We confirm the price with you first, by phone or WhatsApp."),
   ("What if I need to change or cancel my booking?", "Call or WhatsApp +234 907 972 4891 with your booking reference and we will sort it out."),
   ("How much does it cost to clean a two-bedroom apartment in Ibadan?", "A single regular home cleaning visit for a 2-bedroom home is ₦22,000. A deep cleaning visit for a 2-bedroom home is ₦40,000."),
   ("How do I book sofa cleaning in Ibadan?", "Choose Upholstery Cleaning, list your sofas and chairs, and send the request. We will confirm your price before the visit."),
 ])
)
write_page("booking.html", "Book a Cleaning in Ibadan | KLEEN AM! Booking",
 "Book a cleaning in Ibadan with KLEEN AM!: home, office, deep, upholstery or move-in / move-out cleaning. Choose your service, date and time, and we will confirm by phone or WhatsApp.",
 BASE + "/booking", "booking.html", booking_body,
 scripts='<script src="assets/js/supabase-config.js"></script><script src="assets/js/booking.js"></script>')

# ---------------- PRIVACY ----------------
privacy_body = (
 page_hero("Privacy", "Your privacy,<br><span class=\"lime\">kept simple</span>",
   "What we collect when you book or message us, why we collect it, and the choices you have. No long legal talk.",
   "https://images.pexels.com/photos/7513111/pexels-photo-7513111.jpeg?auto=compress&cs=tinysrgb&w=1200", "Rubber gloves, a cloth and a spray bottle on a table",
   '<a href="/">Home</a> &gt; <span class="current">Privacy</span>')
 + '<section class="section"><div class="container"><div class="privacy-body">'
   '<p class="updated">Last updated: 17 December 2026</p>'
   '<p>KLEEN AM! Cleaning Services is a cleaning service in Ibadan, Oyo State, Nigeria. This page explains how we handle your personal information when you use kleenam.name.ng, in line with the Nigeria Data Protection Act 2023. We only collect what we need to arrange your cleaning. We do not sell your information, and we do not use it for advertising.</p>'
   '<h2>What we collect</h2>'
   '<p>When you send a booking request, we collect your name, phone number, email address, your area in Ibadan, the service you want, details about your property or furniture, your preferred date and time, and any notes you add. When you send a message through the contact form, we collect your name, email address, the service you are asking about, and your message.</p>'
   '<p>That is all. We do not ask for payment details on this website, and no payment is taken when you book.</p>'
   '<h2>Why we collect it</h2>'
   '<ul><li>To confirm your booking and agree the price, date and time with you by phone or WhatsApp.</li>'
   '<li>To send you a booking request email from bookings@kleenam.name.ng, so you have your booking reference in writing.</li>'
   '<li>To reply to your enquiry if you message us.</li>'
   '<li>To plan the visit itself, so the team knows where to come and what to clean.</li></ul>'
   '<p>We contact you about your booking or enquiry only. We will not add you to a marketing list or send you promotional messages unless you ask us to.</p>'
   '<h2>Who else handles your information</h2>'
   '<p>A few services help this website run. Our website is hosted by Vercel. Booking and contact emails are sent through Resend. If you tap a WhatsApp button, your message goes through WhatsApp, under WhatsApp&rsquo;s own privacy terms. Some photos on this site load from Pexels. These providers may process basic technical information, like your IP address, on servers outside Nigeria, only so the page, email or message can reach you. We share your booking details with nobody else, except where the law requires it.</p>'
   '<h2>Cookies and tracking</h2>'
   '<p>This website does not use advertising cookies, analytics trackers, or session-recording tools like Hotjar. Our fonts are hosted on this website itself, so loading a page does not send your details to Google Fonts.</p>'
   '<p>When you submit a booking or a message, a copy is saved in your own browser&rsquo;s local storage, on your device only. That is how the confirmation screen and your booking reference work. You can clear it at any time by clearing your browser&rsquo;s site data for kleenam.name.ng.</p>'
   '<h2>How long we keep it</h2>'
   '<p>We keep booking and enquiry details only for as long as we need them to arrange and complete your cleaning and to answer any follow-up questions. After that, we delete them, normally within 12 months of your last contact with us, unless we need to keep a record for a dispute or a legal reason. You can ask us to delete your details sooner, at any time.</p>'
   '<h2>Children</h2>'
   '<p>Cleaning bookings are for adults. If you are under 18, please ask a parent or guardian to book for you, so we have their permission to hold the booking details and contact them about the visit.</p>'
   '<h2>Your rights</h2>'
   '<p>Under the Nigeria Data Protection Act 2023, you can ask us to show you the personal information we hold about you, correct anything that is wrong, delete it, or stop using it. You can also withdraw your permission for us to contact you about a booking at any time, although that may mean we cannot complete the booking.</p>'
   '<p>To use any of these rights, email <a href="mailto:contact@kleenam.name.ng">contact@kleenam.name.ng</a> or call or WhatsApp <a href="tel:+2349079724891">+234 907 972 4891</a>. If you are not happy with how we have handled your information, you can complain to the Nigeria Data Protection Commission at <a href="https://ndpc.gov.ng" target="_blank" rel="noopener">ndpc.gov.ng</a>.</p>'
   '<h2>Changes to this page</h2>'
   '<p>If how we handle your information changes, we will update this page and change the date at the top.</p>'
   '<p style="margin-top:1.6rem"><a class="btn dark" href="/booking">Book a Cleaning &rarr;</a></p>'
   '</div></div></section>'
)
write_page("privacy.html", "Privacy Policy | KLEEN AM! Cleaning Services in Ibadan",
 "How KLEEN AM! Cleaning Services in Ibadan handles your personal information when you book a cleaning or send an enquiry, under the Nigeria Data Protection Act 2023.",
 BASE + "/privacy", "privacy.html", privacy_body)

print("pages done")

# FAQPage schema for index + booking (kept here so a rebuild does not lose it)
import json as _json
def _faq_ld(qa):
    items = ",".join('{"@type":"Question","name":' + _json.dumps(q) + ',"acceptedAnswer":{"@type":"Answer","text":' + _json.dumps(a) + '}}' for q, a in qa)
    return '<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[' + items + ']}</script>'
for _fname, _qa in [
    ("index.html", [("Who provides home cleaning in Ibadan?", "KLEEN AM! Cleaning Services provides home cleaning across Ibadan, Oyo State. Book on this website, or call or WhatsApp +234 907 972 4891, and we will confirm your booking by phone or WhatsApp."), ("How much does it cost to clean a two-bedroom apartment in Ibadan?", "A single regular home cleaning visit for a 2-bedroom home is ₦22,000. A deep cleaning visit for a 2-bedroom home is ₦40,000. Prices are confirmed before the visit.")]),
    ("booking.html", [("How do I book a cleaner in Ibadan?", "Choose your service on this page, fill in your name, phone, area, date and time, and send the request. We will call or WhatsApp you to confirm. A request is not a confirmed appointment until we confirm it."), ("Do I pay when I book?", "No. No payment is taken when you book. We confirm the price with you first, by phone or WhatsApp.")]),
]:
    _t = open(_fname, encoding="utf-8").read()
    if "FAQPage" not in _t:
        open(_fname, "w", encoding="utf-8").write(_t.replace("</head>", _faq_ld(_qa) + "</head>"))
        print("injected FAQ into", _fname)
