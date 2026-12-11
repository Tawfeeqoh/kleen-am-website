#!/usr/bin/env python3
"""Generate KLEEN AM! static site. Run: python3 build.py (writes *.html in this folder)."""
import os
BASE = "https://kleenam.name.ng"
PHONE = "+234 907 982 4891"
PHONE_TEL = "tel:+2349079824891"
WA = "https://wa.me/2349079824891"
EMAIL = "contact@kleenam.name.ng"

LOGO_SVG = """<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M10 32 L32 12 L54 32 V56 H10 Z" fill="none" stroke="#fff" stroke-width="3.5" stroke-linejoin="round"/><rect x="26" y="36" width="13" height="13" fill="#D9FF4F"/><path d="M32.5 36v13M26 42.5h13" stroke="#0B5D3B" stroke-width="1.6"/><path d="M48 52c6-1 9-5 9-10-5 0-9 3-9 10z" fill="#D9FF4F"/></svg>"""

def logo():
    return ('<a class="logo" href="index.html" aria-label="KLEEN AM! Cleaning Services, home">'
            + LOGO_SVG + '<span class="word"><span>KLEEN AM!</span><small>CLEANING SERVICES</small></span></a>')

def header(active):
    def a(page, label):
        cls = ' class="active"' if page == active else ''
        return f'<a href="{page}"{cls}>{label}</a>'
    return ('<header class="site-header"><div class="container header-inner">' + logo() +
            '<button class="hamburger" aria-label="Open menu" aria-expanded="false" aria-controls="mainNav">&#9776;</button>'
            '<nav class="main-nav" id="mainNav" aria-label="Main navigation">'
            + a('index.html','Home') + a('services.html','Services') + a('about.html','About') + a('contact.html','Contact') +
            '</nav><div class="nav-cta"><a class="btn" href="booking.html">Book a Cleaning &rarr;</a></div>'
            '</div></header>')

FOOTER = ('<footer class="site-footer"><div class="container"><div class="footer-grid">'
 '<div>' + LOGO_SVG.replace('viewBox','style="width:52px;height:52px" viewBox') +
 '<p style="margin-top:.8rem;color:#d7e8dd">Home and business cleaning across Ibadan, done with care and attention.</p>'
 '<p class="script" style="margin-top:1rem">Kleen Am... <span class="lime">because you deserve it.</span></p></div>'
 '<div><h4>Services</h4><a href="home-cleaning.html">Home Cleaning</a><a href="office-cleaning.html">Office Cleaning</a><a href="deep-cleaning.html">Deep Cleaning</a><a href="upholstery-cleaning.html">Upholstery Cleaning</a><a href="move-in-move-out.html">Move-in / Move-out Cleaning</a></div>'
 '<div><h4>Company</h4><a href="index.html">Home</a><a href="services.html">All Services</a><a href="about.html">About KLEEN AM</a><a href="contact.html">Contact</a><a href="booking.html">Book a Cleaning</a></div>'
 '<div><h4>Contact</h4><a href="tel:+2349079824891">+234 907 982 4891</a><a href="mailto:contact@kleenam.name.ng">contact@kleenam.name.ng</a><a href="contact.html">Ibadan, Oyo State, Nigeria</a><a href="https://wa.me/2349079824891">Chat on WhatsApp</a></div>'
 '</div><div class="footer-bottom"><span>&copy; <span data-year>2026</span> KLEEN AM! Cleaning Services. Ibadan, Oyo State, Nigeria.</span><span>We clean am. You enjoy am.</span></div>'
 '</div></footer><a class="whatsapp-float" href="https://wa.me/2349079824891" aria-label="Chat with KLEEN AM on WhatsApp">&#9990;</a>'
 '<script src="assets/js/main.js"></script>')

def jsonld_business(extra=""):
    return ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"CleaningService",'
            '"name":"KLEEN AM! Cleaning Services","alternateName":"KLEEN AM","url":"https://kleenam.name.ng",'
            '"email":"contact@kleenam.name.ng","telephone":"+2349079824891",'
            '"slogan":"We clean am. You enjoy am.",'
            '"description":"KLEEN AM! is a cleaning service in Ibadan, Oyo State, Nigeria, offering home cleaning, office cleaning, deep cleaning, upholstery cleaning and move-in / move-out cleaning.",'
            '"areaServed":[{"@type":"City","name":"Ibadan"},{"@type":"State","name":"Oyo State"},{"@type":"Country","name":"Nigeria"}],'
            '"address":{"@type":"PostalAddress","addressLocality":"Ibadan","addressRegion":"Oyo State","addressCountry":"NG"},'
            '"priceRange":"₦₦","currenciesAccepted":"NGN"'
            + extra + '}</script>')

def service_jsonld(name, desc, url):
    return ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Service",'
            '"name":"' + name + '","description":"' + desc + '",'
            '"url":"' + url + '","provider":{"@type":"CleaningService","name":"KLEEN AM! Cleaning Services","telephone":"+2349079824891","email":"contact@kleenam.name.ng"},'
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
            '<a class="btn" href="booking.html">Book Now &rarr;</a></div></section>')

def hero(page_label, h1, lead, img, alt):
    return ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">'
            '<p class="eyebrow">' + page_label + '</p><h1>' + h1 + '</h1><p class="lead">' + lead + '</p>'
            '<div class="hero-actions"><a class="btn" href="booking.html">Book a Cleaning &rarr;</a>'
            '<a class="link-under" href="services.html">Explore our services</a></div></div>'
            '<div class="hero-img"><img src="' + img + '" alt="' + alt + '" fetchpriority="high"></div></div></div></section>'
            '<div class="hero-curve" aria-hidden="true"><svg viewBox="0 0 1200 46" preserveAspectRatio="none"><path d="M0 46 C 300 0 900 0 1200 46 L1200 46 L0 46 Z" fill="#fff"/></svg></div>')

def page_hero(page_label, h1, lead, img, alt, crumbs):
    return ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">'
            '<nav class="breadcrumb" aria-label="Breadcrumb">' + crumbs + '</nav>'
            '<p class="eyebrow">' + page_label + '</p><h1>' + h1 + '</h1><p class="lead">' + lead + '</p>'
            '<div class="hero-actions"><a class="btn" href="booking.html">Book a Cleaning &rarr;</a></div></div>'
            '<div class="hero-img"><img src="' + img + '" alt="' + alt + '"></div></div></div></section>'
            '<div class="hero-curve" aria-hidden="true"><svg viewBox="0 0 1200 46" preserveAspectRatio="none"><path d="M0 46 C 300 0 900 0 1200 46 L1200 46 L0 46 Z" fill="#fff"/></svg></div>')

def write_page(filename, title, desc, canonical, active, body, scripts="", extra_jsonld=""):
    html = ('<!DOCTYPE html><html lang="en-NG"><head><meta charset="utf-8">'
      '<meta name="viewport" content="width=device-width, initial-scale=1">'
      '<title>' + title + '</title><meta name="description" content="' + desc + '">'
      '<link rel="canonical" href="' + canonical + '">'
      '<meta property="og:type" content="website"><meta property="og:title" content="' + title + '">'
      '<meta property="og:description" content="' + desc + '"><meta property="og:url" content="' + canonical + '">'
      '<meta property="og:site_name" content="KLEEN AM! Cleaning Services">'
      '<meta name="geo.region" content="NG-OY"><meta name="geo.placename" content="Ibadan">'
      '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
      '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800;900&family=Nunito:wght@400;600;700;800&display=swap" rel="stylesheet">'
      '<link rel="stylesheet" href="assets/css/style.css">'
      '<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 64 64%22><rect width=%2264%22 height=%2264%22 fill=%22%230B5D3B%22/><text x=%2232%22 y=%2242%22 font-size=%2230%22 text-anchor=%22middle%22 fill=%22%23D9FF4F%22 font-family=%22sans-serif%22 font-weight=%22bold%22>K</text></svg>">'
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
      '<li><span class="ic">&#10003;</span><span><strong>Trusted and professional</strong>A team you can rely on, in your home or your office.</span></li>'
      '<li><span class="ic">&#10003;</span><span><strong>Eco-friendly products</strong>Safe for your family and the environment.</span></li></ul>'
      '<ul class="icon-list"><li><span class="ic">&#10003;</span><span><strong>Flexible scheduling</strong>Book at a time that works for you.</span></li>'
      '<li><span class="ic">&#10003;</span><span><strong>Satisfaction guaranteed</strong>We are not happy until you are.</span></li></ul></div></div></section>')

def how_section():
    return ('<section class="section tint"><div class="container"><div class="section-head"><p class="kicker">How it works</p><h2>Four steps, no wahala</h2></div>'
      '<div class="steps"><div class="step"><b>1</b><h3>Book</h3><p>Choose your service, pick a date and time, and send your request.</p></div>'
      '<div class="step"><b>2</b><h3>We confirm</h3><p>We call or WhatsApp you to confirm the price, the date and what is included.</p></div>'
      '<div class="step"><b>3</b><h3>We clean</h3><p>Our team comes with what is needed and gets to work.</p></div>'
      '<div class="step"><b>4</b><h3>You enjoy am</h3><p>Walk into a clean space and get on with your day.</p></div></div></div></section>')

# ---------------- HOMEPAGE ----------------
home_body = (
 hero("KLEEN AM! Cleaning Services", "A cleaner space.<br><span class=\"lime\">More room to enjoy life.</span>",
      "Home and business cleaning across Ibadan, done with care and attention.",
      "https://images.unsplash.com/photo-1581578731548-c64695cc6952?w=1200&q=80&auto=format&fit=crop", "A KLEEN AM cleaner wiping a table in a bright living room in Ibadan")
 + '<nav class="service-strip" aria-label="Services"><a href="home-cleaning.html"><span class="ic">&#8962;</span><strong>Home Cleaning</strong><span>A fresh, spotless home.</span></a>'
   '<a href="office-cleaning.html"><span class="ic">&#127970;</span><strong>Office Cleaning</strong><span>A healthier workspace.</span></a>'
   '<a href="deep-cleaning.html"><span class="ic">&#10022;</span><strong>Deep Cleaning</strong><span>A deeper level of clean.</span></a>'
   '<a href="upholstery-cleaning.html"><span class="ic">&#128715;</span><strong>Upholstery Cleaning</strong><span>Clean furniture, longer life.</span></a></nav>'
 + '<section class="section"><div class="container"><div class="split"><div class="photo"><img src="https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=1200&q=80&auto=format&fit=crop" alt="A clean, bright living room with a grey sofa and plants in Ibadan"></div>'
   '<div class="panel-pale"><p class="kicker">We clean am. You enjoy am.</p><h2>We clean am.<br>You enjoy am.</h2>'
   '<p>KLEEN AM! is a professional cleaning service committed to giving you a cleaner, healthier and more comfortable space. '
   'Whether it is your flat, your family house or your office, we handle the cleaning so you can focus on other things.</p>'
   '<a class="btn dark" href="about.html">Learn more &rarr;</a></div></div></div></section>'
 + '<section class="section tint"><div class="container"><div class="section-head"><p class="kicker">Our services</p><h2>What we clean, and how</h2>'
   '<p>Five services, each with its own scope and price. No hidden charges, and we confirm the price with you before we come.</p></div>'
   '<div class="grid-3">'
   '<article class="card"><img src="https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=1200&q=80&auto=format&fit=crop" alt="Clean living room after home cleaning in Ibadan"><div class="card-body"><h3>Home Cleaning</h3><p>Regular cleaning for flats and houses, dusting, sweeping, mopping, kitchen and bathroom.</p><a class="learn" href="home-cleaning.html">Learn more <span class="dot">&rarr;</span></a></div></article>'
   '<article class="card"><img src="https://images.unsplash.com/photo-1497366216548-37526070297c?w=1200&q=80&auto=format&fit=crop" alt="Clean modern office with desks and chairs in Ibadan"><div class="card-body"><h3>Office Cleaning</h3><p>Desks, floors, common areas and washrooms, so your team can work in a clean space.</p><a class="learn" href="office-cleaning.html">Learn more <span class="dot">&rarr;</span></a></div></article>'
   '<article class="card"><img src="https://images.unsplash.com/photo-1583947215259-38e31be8751f?w=1200&q=80&auto=format&fit=crop" alt="Deep cleaning a home, wiping surfaces thoroughly"><div class="card-body"><h3>Deep Cleaning</h3><p>A deeper level of clean for lasting freshness, for homes that need more than a regular clean.</p><a class="learn" href="deep-cleaning.html">Learn more <span class="dot">&rarr;</span></a></div></article>'
   '</div><div class="grid-2" style="margin-top:1.4rem">'
   '<article class="card"><img src="https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=1200&q=80&auto=format&fit=crop" alt="Grey fabric sofa being cleaned, upholstery cleaning in Ibadan"><div class="card-body"><h3>Upholstery Cleaning</h3><p>Clean furniture, longer life. Sofas, chairs and other upholstered furniture, priced by the furniture, not by bedrooms.</p><a class="learn" href="upholstery-cleaning.html">Learn more <span class="dot">&rarr;</span></a></div></article>'
   '<article class="card"><img src="https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=1200&q=80&auto=format&fit=crop" alt="Clean empty bedroom ready for moving in, Ibadan"><div class="card-body"><h3>Move-in / Move-out Cleaning</h3><p>Moving into a new place, or handing one back? We clean it properly before or after the move.</p><a class="learn" href="move-in-move-out.html">Learn more <span class="dot">&rarr;</span></a></div></article>'
   '</div></div></section>'
 + why_section() + how_section()
 + '<section class="section"><div class="container"><div class="grid-2"><div><p class="kicker">Homes and businesses</p><h2>For your house, and for your office</h2>'
   '<p>Most of our work is residential cleaning: flats, self-contained apartments and family houses across Ibadan. '
   'We also clean offices, shops and other workspaces. Office cleaning is priced by quotation, because every workspace is different.</p>'
   '<p><a class="btn dark" href="services.html">See all services &rarr;</a></p></div>'
   '<div class="panel-lime" style="border-radius:14px;padding:2rem"><h3>Straightforward pricing for everyday cleaning.</h3>'
   '<p>Get clear, honest pricing for the services you need. Home cleaning starts at &#8358;10,000 for a studio or self-contained apartment.</p>'
   '<p><a href="home-cleaning.html" style="font-weight:800;color:var(--green-deep)">View prices &rarr;</a></p></div></div></div></section>'
 + areas_section()
 + faq_html([
   ("Who provides home cleaning in Ibadan?", "KLEEN AM! Cleaning Services provides home cleaning across Ibadan, Oyo State. Book on this website, or call or WhatsApp +234 907 982 4891, and we will confirm your booking by phone or WhatsApp."),
   ("How much does it cost to clean a two-bedroom apartment in Ibadan?", "A single regular home cleaning visit for a 2-bedroom home is ₦22,000. A deep cleaning visit for a 2-bedroom home is ₦40,000. Prices are confirmed before the visit."),
   ("How do I book a cleaner in Ibadan?", "Go to the booking page, choose your service, tell us your area, date and time, and send the request. We will call or WhatsApp you to confirm. A request is not a confirmed appointment until we confirm it."),
   ("Do you clean in Bodija, Akobo, Ring Road and other parts of Ibadan?", "We work across Ibadan, including Bodija, Akobo, Ring Road, Challenge, Oluyole, Jericho, Apata, Moniya, Eleyele and Ologuneru. Confirm your area when you book and we will confirm if we can come."),
   ("What is the difference between regular cleaning and deep cleaning?", "Regular cleaning is routine upkeep: dusting, sweeping, mopping, kitchen and bathroom cleaning. Deep cleaning goes further, with intensive kitchen and bathroom cleaning, hard-to-reach areas and detailed surfaces. See the Deep Cleaning page for the full list."),
 ])
 + cta_band("Ready to book a cleaning?")
)
write_page("index.html", "KLEEN AM! Cleaning Services in Ibadan | Home, Office, Deep & Sofa Cleaning",
 "KLEEN AM! is a cleaning service in Ibadan, Oyo State. Home cleaning, office cleaning, deep cleaning, sofa and upholstery cleaning, and move-in / move-out cleaning. Book online or call +234 907 982 4891.",
 BASE + "/", "index.html", home_body, extra_jsonld=',"hasOfferCatalog":{"@type":"OfferCatalog","name":"Cleaning services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":"Home Cleaning"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"Office Cleaning"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"Deep Cleaning"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"Upholstery Cleaning"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"Move-in / Move-out Cleaning"}}]}')

# ---------------- SERVICES OVERVIEW ----------------
def svc_card(img, alt, title, text, href):
    return (f'<article class="card"><img src="{img}" alt="{alt}"><div class="card-body"><h3>{title}</h3><p>{text}</p>'
            f'<a class="learn" href="{href}">Learn more <span class="dot">&rarr;</span></a></div></article>')
services_body = (
 page_hero("Services", "Our Cleaning<br><span class=\"lime\">Services</span>",
   "Professional cleaning solutions for your home, office and more.",
   "https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=1200&q=80&auto=format&fit=crop", "Clean living room with a grey sofa in Ibadan",
   '<a href="index.html">Home</a> &gt; <span class="current">Services</span>')
 + '<section class="section"><div class="container"><div class="grid-3">'
 + svc_card("https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=1200&q=80&auto=format&fit=crop","Clean living room after home cleaning","Home Cleaning","A fresh, spotless home for you and your family. Regular cleaning, priced by property size.","home-cleaning.html")
 + svc_card("https://images.unsplash.com/photo-1497366216548-37526070297c?w=1200&q=80&auto=format&fit=crop","Clean office with desks","Office Cleaning","A healthier workspace for greater productivity. Priced by quotation.","office-cleaning.html")
 + svc_card("https://images.unsplash.com/photo-1583947215259-38e31be8751f?w=1200&q=80&auto=format&fit=crop","Deep cleaning a home","Deep Cleaning","A deeper level of clean for lasting freshness.","deep-cleaning.html")
 + '</div><div class="grid-2" style="margin-top:1.4rem">'
 + svc_card("https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=1200&q=80&auto=format&fit=crop","Sofa being cleaned","Upholstery Cleaning","Clean furniture, longer life. Priced by your furniture, by quote.","upholstery-cleaning.html")
 + svc_card("https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=1200&q=80&auto=format&fit=crop","Empty clean bedroom ready to move into","Move-in / Move-out Cleaning","A proper clean before you move in, or after you move out. Priced by quote.","move-in-move-out.html")
 + '</div><div class="panel-green" style="border-radius:14px;padding:2rem;margin-top:1.4rem"><h3>Not sure which one you need?</h3>'
   '<p style="color:#d7e8dd">Tell us what your space looks like and what you want done. We will advise you honestly, and confirm the price before we come. No payment is taken when you book.</p>'
   '<p><a class="btn" href="booking.html">Book a Cleaning &rarr;</a> <a class="link-under" href="contact.html">Ask us a question</a></p></div>'
 + '</div></section>' + cta_band("Ready to book a cleaning?")
)
write_page("services.html", "Cleaning Services in Ibadan | KLEEN AM! Home, Office, Deep & Sofa Cleaning",
 "All KLEEN AM! cleaning services in Ibadan: regular home cleaning, office cleaning, deep cleaning, upholstery cleaning and move-in / move-out cleaning.",
 BASE + "/services.html", "services.html", services_body)

# ---------------- SERVICE PAGE TEMPLATE ----------------
def service_page(fname, title, desc, canonical, label, h1, lead, img, alt, intro, included, pricing_html, faq, service_name, service_desc):
    crumbs = '<a href="index.html">Home</a> &gt; <a href="services.html">Services</a> &gt; <span class="current">' + label + '</span>'
    checks = "".join(f"<li><span class=\"tick\">&#10003;</span><span>{x}</span></li>" for x in included)
    body = (page_hero(label, h1, lead, img, alt, crumbs)
      + '<section class="section"><div class="container"><div class="grid-2-1"><div>'
      + '<p style="font-size:1.12rem">' + intro + '</p>'
      + '<h2 style="font-size:1.4rem;margin-top:1.6rem"><span style="background:var(--lime);padding:.2rem .7rem;border-radius:999px">What\'s Included?</span></h2>'
      + '<ul class="check-list">' + checks + '</ul>'
      + '<p><a class="btn" href="booking.html?service=' + fname.replace('.html','').replace('-cleaning','').replace('move-in-move-out','move') + '">Book ' + label + ' &rarr;</a></p>'
      + '</div><div><div class="panel-pale" style="border-radius:14px;padding:1.6rem"><h3>Why Choose KLEEN AM!?</h3>'
      '<ul class="icon-list"><li><span class="ic">&#10003;</span><span><strong>Safe and effective cleaning</strong></span></li>'
      '<li><span class="ic">&#10003;</span><span><strong>Trusted and professional</strong></span></li>'
      '<li><span class="ic">&#10003;</span><span><strong>Eco-friendly products</strong></span></li></ul>'
      '<a class="btn dark" href="booking.html">Book Now &rarr;</a></div></div></div></div></section>'
      + '<section class="section tint"><div class="container"><div class="section-head"><p class="kicker">Pricing</p><h2>Pricing for ' + label.lower() + '</h2></div>'
      + pricing_html + '</div></section>'
      + faq_html(faq) + cta_band("Ready to book a cleaning?"))
    write_page(fname, title, desc, canonical, "services.html", body,
               scripts='<script src="assets/js/pricing.js"></script>')
    # append Service + FAQ JSON-LD as separate scripts
    with open(fname, encoding='utf-8') as f: content = f.read()
    content = content.replace('</head>', service_jsonld(service_name, service_desc, canonical) + faq_jsonld(faq) + '</head>')
    with open(fname, 'w', encoding='utf-8') as f: f.write(content)

# Home Cleaning
service_page("home-cleaning.html",
 "Home Cleaning in Ibadan | Regular House Cleaning Prices | KLEEN AM!",
 "Regular home cleaning in Ibadan from ₦10,000 for a studio, ₦15,000 for 1 bedroom, ₦22,000 for 2 bedrooms, ₦30,000 for 3 bedrooms and ₦40,000 for 4 bedrooms. Book online or call +234 907 982 4891.",
 BASE + "/home-cleaning.html", "Home Cleaning", "Home <span class=\"lime\">Cleaning</span>",
 "A fresher, cleaner home for you and your family.",
 "https://images.unsplash.com/photo-1581578731548-c64695cc6952?w=1200&q=80&auto=format&fit=crop", "A KLEEN AM cleaner wiping a table in a living room in Ibadan",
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
 BASE + "/office-cleaning.html", "Office Cleaning", "Office <span class=\"lime\">Cleaning</span>",
 "A clean workspace. A more productive you.",
 "https://images.unsplash.com/photo-1497366216548-37526070297c?w=1200&q=80&auto=format&fit=crop", "A KLEEN AM cleaner wiping a desk in a bright office in Ibadan",
 "Our office cleaning service is designed to keep your workspace fresh, hygienic and professional. We handle the cleaning, so you can focus on what matters. Whether it is a small office, a shop or a larger workspace, we agree the scope and the price with you first.",
 ["Desks, surfaces and equipment","Bins and waste disposal","Floors and common areas","Restrooms and wash areas"],
 '<div class="panel-pale" style="border-radius:14px;padding:1.6rem"><h3>Custom quotation</h3><p>Office cleaning is priced by quotation, based on the size of your premises, how often you want cleaning, and what you need done. There is no fixed rate card for offices, because no two workspaces are the same.</p><p>Send a booking request with your premises type, approximate size and frequency, and we will confirm your quote before any work starts.</p><p><a class="btn dark" href="booking.html?service=office">Request an office quote &rarr;</a></p></div>',
 [("How much does office cleaning cost in Ibadan?", "Office cleaning is priced by custom quotation. It depends on the size of your premises, how often you want cleaning, and what is included. Send a booking request and we will confirm your quote before any work starts."),
  ("What does office cleaning include?", "Desks and work surfaces, floors, common areas, washrooms and waste disposal. Tell us if you need anything else and we will include it in the quote."),
  ("Can you clean our office after work hours?", "Tell us your preferred time when you book. We will confirm what is possible when we call you back."),
  ("How do I arrange office cleaning in Ibadan?", "Use the booking page, choose Office Cleaning, and tell us about your premises and how often you want cleaning. We will call or WhatsApp you to discuss the quote.")],
 "Office Cleaning", "Office and commercial cleaning in Ibadan, priced by custom quotation.")

# Deep Cleaning
service_page("deep-cleaning.html",
 "Deep Cleaning in Ibadan | Intensive House Cleaning Prices | KLEEN AM!",
 "Deep cleaning in Ibadan: 1 bedroom ₦30,000, 2 bedrooms ₦40,000, 3 bedrooms ₦55,000. Intensive kitchen and bathroom cleaning, hard-to-reach areas and detailed surfaces.",
 BASE + "/deep-cleaning.html", "Deep Cleaning", "Deep <span class=\"lime\">Cleaning</span>",
 "A deeper clean for a healthier, fresher space.",
 "https://images.unsplash.com/photo-1583947215259-38e31be8751f?w=1200&q=80&auto=format&fit=crop", "Deep cleaning a home in Ibadan, wiping surfaces thoroughly",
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
 BASE + "/upholstery-cleaning.html", "Upholstery Cleaning", "Upholstery <span class=\"lime\">Cleaning</span>",
 "Refresh your furniture. Enjoy a cleaner, healthier home.",
 "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=1200&q=80&auto=format&fit=crop", "Upholstery cleaning a grey fabric sofa in Ibadan",
 "Our upholstery cleaning service removes dirt, stains and allergens from your sofas, chairs and other upholstered furniture, leaving them fresh, soft and long-lasting. If your sofa has seen better days, if there are stains the children or visitors left behind, or if the dust is starting to bother you, this is the service for it.",
 ["Sofa and chair cleaning","Mattress cleaning","Stain removal","Odour elimination"],
 '<div class="panel-pale" style="border-radius:14px;padding:1.6rem"><h3>Priced by your furniture, not by bedrooms</h3><p>Upholstery cleaning is priced from the furniture itself: how many single-seaters, 2-seaters, 3-seaters, larger or sectional sofas you have, and any other upholstered furniture. We never use bedroom count for sofa cleaning. There is no fixed price list here, because the price depends on what you actually have.</p></div>'
 '<div class="calculator" id="uphCalc" style="margin-top:1.2rem"><h3>Build your furniture list</h3><p>Tell us what you have. We will confirm your price when we call you back.</p>'
 '<div class="form-row"><div><label for="uphSingle">Single-seaters</label><input type="number" id="uphSingle" min="0" value="0"></div><div><label for="uphTwo">2-seaters</label><input type="number" id="uphTwo" min="0" value="0"></div></div>'
 '<div class="form-row"><div><label for="uphThree">3-seaters</label><input type="number" id="uphThree" min="0" value="0"></div><div><label for="uphLarger">Larger / sectional sofas</label><input type="number" id="uphLarger" min="0" value="0"></div></div>'
 '<label for="uphOther">Other furniture (e.g. dining chairs, mattress)</label><input type="text" id="uphOther" placeholder="Describe any other upholstered furniture">'
 '<div class="calc-result" id="uphResult"><p>Add your furniture above to build your list.</p></div>'
 '<p style="margin-top:1rem"><a class="btn" href="booking.html?service=upholstery">Book with this furniture list &rarr;</a></p></div>',
 [("How do I book sofa cleaning in Ibadan?", "Use the booking page, choose Upholstery Cleaning, and list your sofas: how many single-seaters, 2-seaters, 3-seaters, larger or sectional sofas, and any other furniture. We will call or WhatsApp you to confirm your price."),
  ("How is upholstery cleaning priced?", "By the furniture, not by the size of your house. The price depends on how many seats and what type of furniture you have. There is no fixed published price, so we confirm your quote before the visit."),
  ("What is included in upholstery cleaning?", "Sofa and chair cleaning, mattress cleaning, stain removal and odour elimination."),
  ("Can you clean a sectional or L-shaped sofa?", "Yes. Tell us it is a sectional or L-shaped sofa when you book, and describe its size if you can.")],
 "Upholstery Cleaning", "Sofa and upholstery cleaning in Ibadan, priced by furniture.")

# Move-in / Move-out
service_page("move-in-move-out.html",
 "Move-in & Move-out Cleaning in Ibadan | KLEEN AM!",
 "Move-in and move-out cleaning in Ibadan. A proper clean before you move into a new place, or after you move out. Price depends on property type and size, request a quote.",
 BASE + "/move-in-move-out.html", "Move-in / Move-out Cleaning", "Move-in /<br><span class=\"lime\">Move-out Cleaning</span>",
 "Moving in, or moving out? Start clean, or leave it clean.",
 "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=1200&q=80&auto=format&fit=crop", "A clean empty bedroom ready for moving in, Ibadan",
 "Moving is stressful enough without cleaning on top of it. Our move-in / move-out cleaning gives a new place a proper clean before you settle in, or leaves the place you are leaving in good shape. This is different from regular cleaning and from deep cleaning: it covers the whole empty space, including the areas you only see properly when the furniture is gone.",
 ["Full clean of the empty property","Kitchen and bathroom cleaning","Floors, walls and surfaces","Hard-to-reach areas","Ready for new occupants, or ready to hand back"],
 '<div class="panel-pale" style="border-radius:14px;padding:1.6rem"><h3>Price depends on your property</h3><p>Move-in / move-out cleaning is priced by property type and size. Tell us whether you are moving in or moving out, the property type, the number of bedrooms and the condition of the place, and we will confirm your price before we come. No payment is taken when you book.</p><p><a class="btn dark" href="booking.html?service=move">Request a move-in / move-out quote &rarr;</a></p></div>'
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
   "https://images.unsplash.com/photo-1581578731548-c64695cc6952?w=1200&q=80&auto=format&fit=crop", "A KLEEN AM cleaner at work in a living room in Ibadan",
   '<a href="index.html">Home</a> &gt; <span class="current">About</span>')
 + '<section class="section"><div class="container"><div class="grid-2-1"><div><p class="kicker">Our story</p><h2>Built on Trust,<br>Driven by Care.</h2>'
   '<p>KLEEN AM! was founded with a simple goal, to make professional cleaning accessible, reliable and stress-free. '
   'We understand the value of a clean space, and we are here to deliver that with excellence.</p>'
   '<p>We started in Ibadan because this is home, and because finding someone reliable to clean your house should not be hard. '
   'You should be able to book, know what you are paying, know who is coming, and come back to a space that feels good to live in.</p>'
   '<h3 style="margin-top:1.6rem">How we work</h3><p>We keep it simple. You tell us what you need, we confirm the price and the date, we come and do the work properly, '
   'and we check that you are happy with it. If something is not right, tell us. We would rather fix it than lose your trust.</p></div>'
   '<div><img src="https://images.unsplash.com/photo-1521737604893-d14cc237f11d?w=1200&q=80&auto=format&fit=crop" alt="KLEEN AM cleaning team in green uniforms" style="border-radius:14px;height:100%;object-fit:cover">'
   '<div style="margin-top:1.4rem"><p class="kicker">Our values</p><ul class="icon-list">'
   '<li><span class="ic">&#10003;</span><span><strong>Reliability</strong>You can count on us.</span></li>'
   '<li><span class="ic">&#10003;</span><span><strong>Quality</strong>We never compromise.</span></li>'
   '<li><span class="ic">&#10003;</span><span><strong>Care</strong>Your space matters.</span></li>'
   '<li><span class="ic">&#10003;</span><span><strong>Professionalism</strong>Always, in all we do.</span></li></ul></div></div></div></div></section>'
 + '<section class="section green"><div class="container"><div class="grid-2"><div><h2>Cleaner Spaces.<br><span class="lime">Greater Peace of Mind.</span></h2>'
   '<p>Whether at home or in the office, KLEEN AM! is your trusted partner for a cleaner, healthier environment.</p></div>'
   '<div style="display:flex;align-items:center;gap:1rem;flex-wrap:wrap"><a class="btn" href="booking.html">Book a Cleaning &rarr;</a><a class="link-under" href="services.html">See what we do</a></div></div></div></section>'
 + '<section class="section"><div class="container"><div class="grid-2"><div><h2>What we believe</h2><p>A clean home is not a luxury. It is part of living well. '
   'It helps you rest better, work better and welcome people without thinking twice about the state of the place.</p></div>'
   '<div><h2>What we will not do</h2><p>We will not quote one price and charge another. We will not rush a job and call it done. '
   'And we will not make promises we cannot keep. If we cannot do something, we will say so plainly.</p></div></div></div></section>'
 + cta_band("Cleaner Spaces. Greater Peace of Mind.")
)
write_page("about.html", "About KLEEN AM! | Cleaning Service in Ibadan, Oyo State",
 "About KLEEN AM! Cleaning Services in Ibadan: a professional cleaning service built on trust, driven by care. Home, office, deep and upholstery cleaning.",
 BASE + "/about.html", "about.html", about_body)

# ---------------- CONTACT ----------------
contact_body = (
 page_hero("Get in touch", "We\'re Here<br><span class=\"lime\">to Help</span>",
   "Have a question, need a quote, or want to book a service? Reach out to us.",
   "https://images.unsplash.com/photo-1563453392212-326f5e854473?w=1200&q=80&auto=format&fit=crop", "Cleaning supplies, bucket, spray bottle and green cloth",
   '<a href="index.html">Home</a> &gt; <span class="current">Contact</span>')
 + '<section class="section"><div class="container"><div class="grid-2"><div><h2>Contact Information</h2><p>Reach us through any of the channels below.</p>'
   '<ul class="icon-list"><li><span class="ic">&#9742;</span><span><strong><a href="tel:+2349079824891">+234 907 982 4891</a></strong>Call or WhatsApp</span></li>'
   '<li><span class="ic">&#9993;</span><span><strong><a href="mailto:contact@kleenam.name.ng">contact@kleenam.name.ng</a></strong>Send us an email</span></li>'
   '<li><span class="ic">&#9873;</span><span><strong>Ibadan and Beyond</strong>Serving homes and businesses in Ibadan, Oyo State</span></li></ul>'
   '<p style="margin-top:1rem"><a class="btn dark" href="https://wa.me/2349079824891">Chat on WhatsApp &rarr;</a></p>'
   '<div class="panel-pale" style="border-radius:14px;padding:1.4rem;margin-top:1.4rem"><h3>Service area</h3><p>We work across Ibadan, including Bodija, Akobo, Ring Road, Challenge, Oluyole, Jericho, Apata, Moniya, Eleyele and Ologuneru. '
   'Confirm your area when you book and we will confirm if we can come. We do not publish a street address or fixed operating hours, because we come to you.</p></div></div>'
   '<div><h2>Send Us a Message</h2><p>We will get back to you as soon as possible.</p>'
   '<form id="contactForm" novalidate><div class="form-row"><div><label for="cName">Your Name</label><input id="cName" name="name" required autocomplete="name"></div>'
   '<div><label for="cEmail">Your Email</label><input id="cEmail" name="email" type="email" required autocomplete="email"></div></div>'
   '<label for="cService">Service (optional)</label><select id="cService"><option value="">General enquiry</option><option>Home Cleaning</option><option>Office Cleaning</option><option>Deep Cleaning</option><option>Upholstery Cleaning</option><option>Move-in / Move-out Cleaning</option></select>'
   '<label for="cSubject">Subject</label><input id="cSubject" name="subject">'
   '<label for="cMessage">Your Message</label><textarea id="cMessage" name="message" required></textarea>'
   '<p class="form-error" id="contactError">Please fill in your name, a valid email and your message.</p>'
   '<p style="margin-top:1rem"><button class="btn dark" type="submit" style="width:100%;justify-content:center">Send Message &rarr;</button></p></form>'
   '<div class="confirm-box" id="contactConfirmation" style="display:none"><h3>Message received.</h3><p>Thank you, we have your message. To reach us faster, send it on WhatsApp or email as well:</p>'
   '<p style="margin-top:1rem"><a class="btn" id="contactWhatsApp" href="#" target="_blank" rel="noopener">Send on WhatsApp</a> <a class="btn dark" id="contactEmailLink" href="#">Send by Email</a></p></div>'
   '</div></div></div></section>' + cta_band("Let\'s Keep Your Space Clean!")
)
write_page("contact.html", "Contact KLEEN AM! Cleaning Services in Ibadan | +234 907 982 4891",
 "Contact KLEEN AM! Cleaning Services in Ibadan: call or WhatsApp +234 907 982 4891, email contact@kleenam.name.ng, or send an enquiry. Serving homes and businesses across Ibadan.",
 BASE + "/contact.html", "contact.html", contact_body, scripts='<script src="assets/js/booking.js"></script>')

# ---------------- BOOKING ----------------
booking_body = (
 page_hero("Book a cleaning", "Let\'s Get<br><span class=\"lime\">Your Space Clean!</span>",
   "Schedule your cleaning service in just a few clicks. Fast. Easy. Reliable.",
   "https://images.unsplash.com/photo-1581578731548-c64695cc6952?w=1200&q=80&auto=format&fit=crop", "A KLEEN AM cleaner wiping a table in a living room in Ibadan",
   '<a href="index.html">Home</a> &gt; <span class="current">Booking</span>')
 + '<section class="section"><div class="container"><div class="grid-2-1"><div id="bookingFormWrap">'
   '<form id="bookingForm" novalidate>'
   '<h2 style="font-size:1.3rem">1. Select Service</h2><p style="color:var(--muted)">Choose the cleaning service you need.</p>'
   '<div class="service-pick" role="group" aria-label="Select service">'
   '<button type="button" data-service="home"><span class="ic">&#8962;</span>Home Cleaning</button>'
   '<button type="button" data-service="office"><span class="ic">&#128188;</span>Office Cleaning</button>'
   '<button type="button" data-service="deep"><span class="ic">&#10022;</span>Deep Cleaning</button>'
   '<button type="button" data-service="upholstery"><span class="ic">&#128715;</span>Upholstery Cleaning</button>'
   '<button type="button" data-service="move"><span class="ic">&#128230;</span>Move-in / Move-out</button></div>'
   '<label for="fService">Service</label><select id="fService" required><option value="home">Home Cleaning</option><option value="office">Office Cleaning</option><option value="deep">Deep Cleaning</option><option value="upholstery">Upholstery Cleaning</option><option value="move">Move-in / Move-out Cleaning</option></select>'
   '<div id="estimateBox" class="note"><p>See the price calculator on the service page before you book, or ask us to confirm the price when we call you.</p></div>'
   '<h2 style="font-size:1.3rem;margin-top:1.6rem">2. Your details</h2>'
   '<div class="form-row"><div><label for="fName">Full name</label><input id="fName" autocomplete="name" required><p class="field-error" data-error-for="fName"></p></div>'
   '<div><label for="fPhone">Phone number</label><input id="fPhone" type="tel" autocomplete="tel" placeholder="0907 982 4891" required><p class="field-error" data-error-for="fPhone"></p></div></div>'
   '<label for="fEmail">Email</label><input id="fEmail" type="email" autocomplete="email" required><p class="field-error" data-error-for="fEmail"></p>'
   '<label for="fArea">Location / area in Ibadan</label><input id="fArea" placeholder="e.g. Bodija, Akobo, Ring Road" required><p class="field-error" data-error-for="fArea"></p>'
   '<h2 style="font-size:1.3rem;margin-top:1.6rem">3. Service details</h2>'
   '<div class="cond-fields" id="cond-home"><label for="fPropertyType">Property type</label><select id="fPropertyType"><option value="">Select property type</option><option>Studio / Self-contained</option><option>Flat</option><option>House</option><option>Duplex</option></select><p class="field-error" data-error-for="fPropertyType"></p><label for="fBedrooms">Bedroom count</label><select id="fBedrooms"><option value="">Select bedrooms</option><option>Studio / Self-contained</option><option>1 Bedroom</option><option>2 Bedrooms</option><option>3 Bedrooms</option><option>4 Bedrooms</option><option>5+ Bedrooms</option></select><p class="field-error" data-error-for="fBedrooms"></p></div>'
   '<div class="cond-fields" id="cond-deep"><label for="fPropertyType2">Property type</label><select id="fPropertyType2"><option value="">Select property type</option><option>Studio / Self-contained</option><option>Flat</option><option>House</option><option>Duplex</option></select><label for="fBedrooms2">Bedroom count</label><select id="fBedrooms2"><option value="">Select bedrooms</option><option>1 Bedroom</option><option>2 Bedrooms</option><option>3 Bedrooms</option><option>4+ Bedrooms</option></select><label for="fCondition">Property condition</label><select id="fCondition"><option value="">Select condition</option><option>Regularly cleaned</option><option>Not cleaned in a while</option><option>After renovation</option><option>Heavy dirt / stains</option></select><p class="field-error" data-error-for="fCondition"></p><label for="fSpecial">Special requirements</label><textarea id="fSpecial" placeholder="e.g. focus on kitchen, pet-friendly, etc."></textarea></div>'
   '<div class="cond-fields" id="cond-office"><label for="fPremisesType">Premises type</label><select id="fPremisesType"><option value="">Select premises type</option><option>Office</option><option>Shop</option><option>Restaurant / cafe</option><option>School / training centre</option><option>Other workspace</option></select><p class="field-error" data-error-for="fPremisesType"></p><label for="fApproxSize">Approximate size (optional)</label><input id="fApproxSize" placeholder="e.g. 3 rooms, about 120 sqm"><label for="fFrequency">Cleaning frequency</label><select id="fFrequency"><option value="">Select frequency</option><option>One-off</option><option>Daily</option><option>Weekly</option><option>Twice a week</option><option>Monthly</option></select><p class="field-error" data-error-for="fFrequency"></p><label for="fRequirements">Requirements</label><textarea id="fRequirements" placeholder="Tell us what you need cleaned and how often."></textarea></div>'
   '<div class="cond-fields" id="cond-upholstery"><div class="form-row"><div><label for="fSingle">Single-seaters</label><input id="fSingle" type="number" min="0" value="0"></div><div><label for="fTwo">2-seaters</label><input id="fTwo" type="number" min="0" value="0"></div></div><div class="form-row"><div><label for="fThree">3-seaters</label><input id="fThree" type="number" min="0" value="0"></div><div><label for="fLarger">Larger / sectional sofas</label><input id="fLarger" type="number" min="0" value="0"></div></div><label for="fOtherFurniture">Other furniture</label><input id="fOtherFurniture" placeholder="e.g. 4 dining chairs, 1 mattress"></div>'
   '<div class="cond-fields" id="cond-move"><label for="fMoveType">Move-in or move-out?</label><select id="fMoveType"><option value="">Select one</option><option>Move-in cleaning</option><option>Move-out cleaning</option></select><p class="field-error" data-error-for="fMoveType"></p><label for="fPropertyType3">Property type</label><select id="fPropertyType3"><option value="">Select property type</option><option>Studio / Self-contained</option><option>Flat</option><option>House</option><option>Duplex</option></select><label for="fBedrooms3">Bedroom count</label><select id="fBedrooms3"><option value="">Select bedrooms</option><option>Studio / Self-contained</option><option>1 Bedroom</option><option>2 Bedrooms</option><option>3 Bedrooms</option><option>4 Bedrooms</option><option>5+ Bedrooms</option></select><label for="fCondition2">Property condition</label><select id="fCondition2"><option value="">Select condition</option><option>Empty and fairly clean</option><option>Needs a proper clean</option><option>Heavy dirt / stains</option><option>After renovation</option></select></div>'
   '<h2 style="font-size:1.3rem;margin-top:1.6rem">4. Preferred Date and Time</h2><p style="color:var(--muted)">When would you like us to come?</p>'
   '<div class="form-row"><div><label for="fDate">Select Date</label><input id="fDate" type="date" required><p class="field-error" data-error-for="fDate"></p></div>'
   '<div><label for="fTime">Select Time</label><select id="fTime" required><option value="">Select time</option><option>Morning (8am - 11am)</option><option>Midday (11am - 2pm)</option><option>Afternoon (2pm - 5pm)</option><option>Evening (5pm - 7pm)</option></select><p class="field-error" data-error-for="fTime"></p></div></div>'
   '<label for="fNotes">Additional notes (optional)</label><textarea id="fNotes" placeholder="e.g. focus on kitchen, pet-friendly, etc."></textarea>'
   '<p class="form-error" id="formError"></p>'
   '<p style="margin-top:1.2rem"><button class="btn dark" id="submitBooking" type="submit" style="width:100%;justify-content:center">Confirm Booking &rarr;</button></p>'
   '<p style="font-size:.92rem;color:var(--muted);margin-top:.8rem">Sending this form is a booking request, not a confirmed appointment. KLEEN AM! will call or WhatsApp you to confirm the price, date and time.</p>'
   '</form></div>'
   '<div class="confirm-box" id="bookingConfirmation" style="display:none"><h2>Request received.</h2><p>Thank you. Your booking reference is:</p><p class="ref" id="confRef"></p>'
   '<table class="summary-table" id="confSummary"></table>'
   '<p><strong>This request is received, not yet confirmed.</strong> KLEEN AM! will confirm by phone or WhatsApp. To speed things up, send your booking on WhatsApp now:</p>'
   '<p style="margin-top:1rem"><a class="btn" id="confWhatsApp" href="#" target="_blank" rel="noopener">Send on WhatsApp</a> <a class="btn dark" id="confEmail" href="#">Send by Email</a></p>'
   '<p style="margin-top:1rem"><a href="booking.html">Make another booking</a></p></div>'
   '</div><aside><div class="panel-pale" style="border-radius:14px;padding:1.6rem"><h3>Why Book With KLEEN AM?</h3>'
   '<ul class="icon-list"><li><span class="ic">&#10003;</span><span><strong>Trusted and Professional</strong>A team you can rely on.</span></li>'
   '<li><span class="ic">&#10003;</span><span><strong>Eco-Friendly Products</strong>Safe for your family and the environment.</span></li>'
   '<li><span class="ic">&#10003;</span><span><strong>Flexible Scheduling</strong>Book at your convenience.</span></li>'
   '<li><span class="ic">&#10003;</span><span><strong>Satisfaction Guaranteed</strong>We are not happy until you are.</span></li></ul></div>'
   '<div class="panel-green" style="border-radius:14px;padding:1.6rem;margin-top:1.2rem"><h3 style="color:#fff">Cleaner Space.<br><span class="lime">Healthier You.</span></h3>'
   '<p style="color:#d7e8dd">Questions? Call or WhatsApp <a href="tel:+2349079824891" style="color:#fff">+234 907 982 4891</a> or email <a href="mailto:contact@kleenam.name.ng" style="color:#fff">contact@kleenam.name.ng</a>.</p></div></aside></div></div></section>'
 + faq_html([
   ("How do I book a cleaner in Ibadan?", "Choose your service on this page, fill in your name, phone, area, date and time, and send the request. We will call or WhatsApp you to confirm. A request is not a confirmed appointment until we confirm it."),
   ("Do I pay when I book?", "No. No payment is taken when you book. We confirm the price with you first, by phone or WhatsApp."),
   ("What if I need to change or cancel my booking?", "Call or WhatsApp +234 907 982 4891 with your booking reference and we will sort it out."),
   ("How much does it cost to clean a two-bedroom apartment in Ibadan?", "A single regular home cleaning visit for a 2-bedroom home is ₦22,000. A deep cleaning visit for a 2-bedroom home is ₦40,000."),
   ("How do I book sofa cleaning in Ibadan?", "Choose Upholstery Cleaning, list your sofas and chairs, and send the request. We will confirm your price before the visit."),
 ])
)
write_page("booking.html", "Book a Cleaning in Ibadan | KLEEN AM! Booking",
 "Book a cleaning in Ibadan with KLEEN AM!: home, office, deep, upholstery or move-in / move-out cleaning. Choose your service, date and time, and we will confirm by phone or WhatsApp.",
 BASE + "/booking.html", "booking.html", booking_body,
 scripts='<script src="assets/js/supabase-config.js"></script><script src="assets/js/booking.js"></script>')

# Fix booking conditional field IDs: deep/move/home share fPropertyType etc.
# The JS collectDetails reads fPropertyType/fBedrooms/fCondition; deep/move panels use suffixed IDs,
# so normalise by adding hidden mirrors via a small inline script is complex.
# Instead patch: in booking.js collectDetails, also check suffixed IDs. Do that in a post-step below.
print("pages done")

# FAQPage schema for index + booking (kept here so a rebuild does not lose it)
import json as _json
def _faq_ld(qa):
    items = ",".join('{"@type":"Question","name":' + _json.dumps(q) + ',"acceptedAnswer":{"@type":"Answer","text":' + _json.dumps(a) + '}}' for q, a in qa)
    return '<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[' + items + ']}</script>'
for _fname, _qa in [
    ("index.html", [("Who provides home cleaning in Ibadan?", "KLEEN AM! Cleaning Services provides home cleaning across Ibadan, Oyo State. Book on this website, or call or WhatsApp +234 907 982 4891, and we will confirm your booking by phone or WhatsApp."), ("How much does it cost to clean a two-bedroom apartment in Ibadan?", "A single regular home cleaning visit for a 2-bedroom home is ₦22,000. A deep cleaning visit for a 2-bedroom home is ₦40,000. Prices are confirmed before the visit.")]),
    ("booking.html", [("How do I book a cleaner in Ibadan?", "Choose your service on this page, fill in your name, phone, area, date and time, and send the request. We will call or WhatsApp you to confirm. A request is not a confirmed appointment until we confirm it."), ("Do I pay when I book?", "No. No payment is taken when you book. We confirm the price with you first, by phone or WhatsApp.")]),
]:
    _t = open(_fname, encoding="utf-8").read()
    if "FAQPage" not in _t:
        open(_fname, "w", encoding="utf-8").write(_t.replace("</head>", _faq_ld(_qa) + "</head>"))
        print("injected FAQ into", _fname)
