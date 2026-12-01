# Builds the Wamuthere Gardens preview (4 pages). Run: python tools/build.py
import json, time
from pathlib import Path
from html import escape as e

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://storyfront-studio.github.io/wamuthere-gardens/"
WA = "254713469993"
PHONE = "0713 469 993"
V = str(int(time.time()))
meta = json.load(open(ROOT / "assets/img/meta.json"))
MAPS = "https://www.google.com/maps/search/?api=1&query=Wamuthere+gardens+Nakuru"

def img(k, alt, cls="", sizes="(max-width:700px) 100vw, 50vw"):
    m = meta[k]
    return (f'<img class="{cls}" src="assets/img/{k}-960.webp" srcset="assets/img/{k}-480.webp 480w, assets/img/{k}-960.webp 960w, assets/img/{k}-1600.webp 1600w" '
            f'sizes="{sizes}" width="{m["w"]}" height="{m["h"]}" alt="{e(alt)}" loading="lazy" decoding="async">')

WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7a10.7 10.7 0 0 1-5.5-1.5l-.4-.2-3.9 1 1-3.8-.3-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.5 6.5 0 0 0 1.4 3.4 14.8 14.8 0 0 0 5.7 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c0-.2-.3-.3-.6-.4z"/></svg>'
WA_HELLO = "https://wa.me/" + WA + "?text=Hello%20Wamuthere%20Gardens%2C%20I%27d%20like%20to%20ask%20about%20a%20visit."
NAV = [("index.html", "Home"), ("events.html", "Events"), ("retreats.html", "Retreats & Wellness"), ("visit.html", "Visit & Book")]
CTA_BOOK = '<a class="btn btn-primary" href="visit.html#book">Check a date</a>'
CTA_WA = f'<a class="btn btn-ghost" href="{WA_HELLO}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a>'
PLANS = ["Garden event", "Birthday or celebration", "Wedding or ruracio", "Corporate or team day", "Retreat day", "Counselling session", "Art, music & craft", "Day visit / picnic", "Overnight stay", "Other"]

def add_btn(ev, label="Add to my booking"):
    return f'<button class="add" type="button" data-ev="{e(ev)}" aria-pressed="false"><span class="plus">+</span><span class="lbl">{e(label)}</span></button>'

def card(i, k, title, text, ev, pts=None):
    ticks = ('<ul class="ticks sm">' + "".join(f"<li>{e(x)}</li>" for x in pts) + "</ul>") if pts else ""
    return f'''<article class="svc reveal" style="--d:{(i%3)*80}ms"><div class="svc-img">{img(k, title, sizes="(max-width:700px) 100vw, 33vw")}</div>
<div class="svc-body"><h3>{e(title)}</h3><p>{e(text)}</p>{ticks}{add_btn(ev)}</div></article>'''

def hero(k, eyebrow, h1, lede, ctas, home=False, pos="50% 55%"):
    proof = '<ul class="proof"><li><b>★ 5.0</b> on Google</li><li><b>Open</b> every day</li><li><b>Rutara</b>, Nakuru</li></ul>' if home else ""
    return f'''<section class="hero{' hero-home' if home else ' hero-page'}">
  <picture class="hero-ph"><img src="assets/img/{k}-1600.webp" srcset="assets/img/{k}-960.webp 960w, assets/img/{k}-1600.webp 1600w" sizes="100vw" alt="" fetchpriority="high" style="object-position:{pos}"></picture>
  <div class="wrap hero-in"><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="lede">{lede}</p><div class="ctas">{ctas}</div>{proof}</div>
</section>'''

def cta_band(t="Come and see the garden", p="Tell us your date and what you have in mind. We'll reply on WhatsApp."):
    return f'''<section class="cta-band"><div class="wrap cta-in reveal"><div><h2>{t}</h2><p>{p}</p></div>
<div class="ctas">{CTA_BOOK}<a class="btn btn-ghost" href="{WA_HELLO}" target="_blank" rel="noopener">{WA_SVG}WhatsApp {PHONE}</a></div></div></section>'''

def gallery(keys):
    return "\n".join(f'<button class="g-item" data-cat="g" data-full="assets/img/{k}-1600.webp" aria-label="Open photo">{img(k, "Wamuthere Gardens grounds", sizes="(max-width:700px) 50vw, 33vw")}</button>' for k in keys)

REVIEWS = '''<section class="sec reviews"><div class="wrap reveal">
  <p class="stars" aria-label="5 out of 5 stars">★★★★★</p><h2>Rated <em>5.0</em> on Google</h2>
  <div class="qs"><figure><p class="quote">“From counselling, to art, music and craft, chilling and vibes, all can be found here. Very calm environment.”</p><figcaption>Tatinomi · Google review</figcaption></figure>
  <figure><p class="quote">“A peaceful place ideal for meditation and rest.”</p><figcaption>Jay Mwaigamba · Google review</figcaption></figure>
  <figure><p class="quote">“The most amazing event venue in Kenya.”</p><figcaption>David Irungu · Google review</figcaption></figure></div>
</div></section>'''

def page(fname, title, desc, body, hk):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == fname else ""}>{t}</a>' for h, t in NAV)
    url = BASE + ("" if fname == "index.html" else fname)
    html = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="noindex"><meta name="theme-color" content="#1F3A2B">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:title" content="Wamuthere Gardens · A quiet garden in Rutara, Nakuru">
<meta property="og:description" content="Garden events, retreat days, counselling, art and music in a calm green space. Check a date on WhatsApp.">
<meta property="og:image" content="{BASE}assets/img/og-card.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}assets/img/og-card.jpg">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="assets/img/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,500;0,600;0,700;1,500;1,600&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="assets/img/{hk}-1600.webp">
<link rel="stylesheet" href="assets/css/style.css?v={V}">
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap hdr-in">
  <a class="brand" href="index.html" aria-label="Wamuthere Gardens home"><img src="assets/img/mark.svg" alt="" width="58" height="58"><span><b>Wamuthere</b><small>GARDENS · NAKURU</small></span></a>
  <nav class="nav" id="nav" aria-label="Main">{nav}<a href="visit.html#book" class="nav-cta">Check a date <b class="count" hidden>0</b></a></nav>
  <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span></button>
</div></header>
<main id="main">
{body}
</main>
<footer class="ftr"><div class="wrap ftr-in">
  <div><img src="assets/img/logo.svg" alt="Wamuthere Gardens" width="180" height="145" class="ftr-logo"><p class="tag">A quiet garden, minutes from Nakuru</p></div>
  <div><h4>Pages</h4><p>{"<br>".join(f'<a href="{h}">{t}</a>' for h, t in NAV)}</p></div>
  <div><h4>Contact</h4><p><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp {PHONE}</a><br><a href="tel:+{WA}">Call {PHONE}</a><br>Rutara, Nakuru</p></div>
  <div><h4>Find us</h4><p><a href="{MAPS}" target="_blank" rel="noopener">Directions on Google Maps</a><br>Open every day</p></div>
</div><p class="credit">Website preview by <a href="https://storyfront-studio.github.io/" target="_blank" rel="noopener">Storyfront</a></p></footer>
<a class="wa-float" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="Chat with Wamuthere Gardens on WhatsApp">{WA_SVG}</a>
<div class="lb" id="lb" hidden><button class="lb-x" aria-label="Close">×</button><button class="lb-p" aria-label="Previous">‹</button><img alt=""><button class="lb-n" aria-label="Next">›</button></div>
<div class="toast" id="toast" role="status"></div>
<script>window.SITE={{wa:"{WA}",hello:"Hello Wamuthere Gardens! I'd like to check a date.",evLabel:"Planning"}};</script>
<script src="assets/js/main.js?v={V}" defer></script>
</body></html>'''
    (ROOT / fname).write_text(html, encoding="utf-8")

home = hero("g1", "Garden venue · Retreat · Rutara, Nakuru", "A quiet garden,<br><em>minutes from Nakuru.</em>",
            "Lawns, shade trees and hedged corners for garden events, retreat days, counselling and creative sessions, open every day.",
            CTA_BOOK + CTA_WA, home=True, pos="50% 60%") + f'''
<section class="sec services"><div class="wrap">
  <header class="sec-hd reveal"><p class="eyebrow">What happens here</p><h2>One garden, <em>many reasons</em> to visit</h2>
  <p>Tap <b>Add to my booking</b> on what you're planning, then check your date in one WhatsApp message.</p></header>
  <div class="svc-grid">
  {card(0, "g5", "Garden events", "Open lawns for birthdays, family celebrations, ruracio and outdoor concerts like Park & Chill.", "Garden event")}
  {card(1, "g3", "Retreats & wellness", "A calm space for counselling, meditation, rest, and art, music and craft sessions.", "Retreat day")}
  {card(2, "g4", "Day visits & picnics", "Bring a book, a friend or a picnic, and spend a slow day under the trees.", "Day visit / picnic")}
  </div>
</div></section>
<section class="band"><div class="wrap band-in">
  <div class="band-ph reveal">{img("g2", "Shaded garden paths and topiary at Wamuthere Gardens")}</div>
  <div class="band-tx reveal"><p class="eyebrow">Why Wamuthere</p><h2>Room to breathe, <em>close to town</em></h2>
  <ul class="ticks"><li>Private, hedged garden: calm and secure</li><li>Lawns for events, quiet corners for one-on-one sessions</li><li>Open every day, in Rutara on the Nakuru side</li><li>Rated 5.0 by visitors on Google</li></ul>
  {CTA_BOOK}</div>
</div></section>
<section class="sec"><div class="wrap">
  <header class="sec-hd reveal"><p class="eyebrow">The grounds</p><h2>Take a <em>look around</em></h2></header>
  <div class="g-grid">{gallery(["g1","g3","g5","g2","g4","g6"])}</div>
</div></section>
{REVIEWS}
{cta_band()}'''
page("index.html", "Wamuthere Gardens · Garden Venue & Retreat in Rutara, Nakuru",
     f"Wamuthere Gardens: a private garden in Rutara, Nakuru for events, retreat days, counselling and creative sessions. WhatsApp {PHONE}.", home, "g1")

ev = hero("g5", "Events", "Celebrate <em>out in the open</em>",
          "A hedged lawn for birthdays, family days, ruracio, team days and small concerts, with shade trees for when the sun is out.", CTA_BOOK + CTA_WA, pos="50% 60%") + f'''
<section class="sec services"><div class="wrap">
  <header class="sec-hd reveal"><p class="eyebrow">Events we host</p><h2>Bring your people, <em>we'll bring the green</em></h2>
  <p>Add what you're planning and we'll confirm the date, guest numbers and what's included.</p></header>
  <div class="svc-grid">
  {card(0, "g6", "Birthdays & celebrations", "From kids' parties to milestone birthdays on the lawn.", "Birthday or celebration", ["Open lawn and shaded seating", "Bring your own decorator or caterer, or ask us"])}
  {card(1, "g1", "Weddings & ruracio", "Intimate ceremonies and family gatherings in a green, private setting.", "Wedding or ruracio", ["Garden ceremony space", "Room for tents on the lawn"])}
  {card(2, "g5", "Corporate & team days", "Team building, retreats and meetings away from the office.", "Corporate or team day", ["Quiet, secure grounds", "Half-day or full-day bookings"])}
  </div>
</div></section>
<section class="band"><div class="wrap band-in">
  <div class="band-ph reveal">{img("g6", "Open lawn bordered by hedges at Wamuthere Gardens")}</div>
  <div class="band-tx reveal"><p class="eyebrow">Concerts & community</p><h2>Music on <em>the lawn</em></h2>
  <p>Wamuthere has hosted Nakuru's Park & Chill, a relaxed day of music and good company on the lawn. Planning a gathering like it? Let's talk dates.</p>
  {CTA_BOOK}</div>
</div></section>
{cta_band("Got a date in mind?", "Send us the date and guest count and we'll confirm availability on WhatsApp.")}'''
page("events.html", "Garden Events · Wamuthere Gardens Nakuru", "Birthdays, weddings, ruracio, corporate team days and concerts in a private garden in Rutara, Nakuru.", ev, "g5")

rt = hero("g3", "Retreats & wellness", "Slow down, <em>breathe, create</em>",
          "Counselling, meditation, rest, and art, music and craft sessions in a calm, private garden.", CTA_BOOK + CTA_WA, pos="50% 50%") + f'''
<section class="sec services"><div class="wrap">
  <header class="sec-hd reveal"><p class="eyebrow">Ways to unwind</p><h2>A garden that <em>holds space</em></h2></header>
  <div class="svc-grid">
  {card(0, "g3", "Counselling sessions", "A private, peaceful setting for one-on-one and group counselling.", "Counselling session", ["Quiet corners away from noise", "Ask us about booking a session"])}
  {card(1, "g4", "Art, music & craft", "Creative afternoons outdoors, for groups, families and friends.", "Art, music & craft", ["Shaded tables and open lawn", "Great for groups and workshops"])}
  {card(2, "g2", "Meditation & rest", "Spend a slow day among the trees, alone or with your group.", "Retreat day", ["Day visits any day of the week", "Bring a book, journal or picnic"])}
  </div>
</div></section>
<section class="sec reviews"><div class="wrap rev-in reveal"><p class="quote">“A peaceful place ideal for meditation and rest.”</p><p>Jay Mwaigamba · Google review</p></div></section>
{cta_band("Book a quiet day", "Tell us when you'd like to come and what you'd like to do. We'll reply on WhatsApp.")}'''
page("retreats.html", "Retreats & Wellness · Wamuthere Gardens Nakuru", "Counselling, meditation, art, music and craft sessions in a calm garden in Rutara, Nakuru.", rt, "g3")

vi = hero("g6", "Visit & book", "Come and <em>see the garden</em>",
          "We're in Rutara, on the Nakuru side, and open every day. Check a date below and we'll reply on WhatsApp.", CTA_WA, pos="50% 55%") + f'''
<section class="sec plan" id="book"><div class="wrap plan-in">
  <div class="plan-tx reveal"><p class="eyebrow">Check a date</p><h2>Tell us what <em>you're planning</em></h2>
  <ul class="ticks"><li>We confirm your date is free</li><li>We tell you what's included and the cost</li><li>You get everything on WhatsApp</li></ul>
  <div class="plan-card"><img src="assets/img/logo.svg" alt="" width="150" height="121"><p>{WA_SVG}<a href="https://wa.me/{WA}" target="_blank" rel="noopener">{PHONE}</a></p><p>Rutara, Nakuru · open every day</p></div></div>
  <form class="form reveal" id="plan-form" novalidate>
    <fieldset><legend>What are you planning?</legend><div class="pick" id="ev-pick">{"".join(f'<label><input type="checkbox" name="ev" value="{e(x)}"><span>{e(x)}</span></label>' for x in PLANS)}</div></fieldset>
    <div class="row"><label>Date<input type="date" name="date" id="f-date"></label><label>Guests (approx.)<input type="number" name="guests" min="1" max="1000" placeholder="e.g. 40"></label></div>
    <div class="row"><label>Time<input type="text" name="time" placeholder="e.g. 10am to 5pm"></label><label>Your name<input type="text" name="name" autocomplete="name" required></label></div>
    <label>Anything else?<input type="text" name="notes" placeholder="Tents, catering, sound, questions"></label>
    <p class="err" id="f-err" hidden>Please add your name and what you're planning.</p>
    <button class="btn btn-primary btn-wide" type="submit">{WA_SVG}Send to Wamuthere on WhatsApp</button>
  </form>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  <header class="sec-hd reveal"><p class="eyebrow">Find us</p><h2>Rutara, <em>Nakuru</em></h2></header>
  <iframe class="map reveal" src="https://maps.google.com/maps?q=-0.2381811,36.170649&z=15&output=embed" loading="lazy" title="Map to Wamuthere Gardens" referrerpolicy="no-referrer-when-downgrade"></iframe>
  <div class="info"><div class="reveal"><h3>Getting here</h3><p>In Rutara on the Nakuru side. <a href="{MAPS}" target="_blank" rel="noopener">Open directions</a>.</p></div>
  <div class="reveal"><h3>Hours</h3><p>Open every day. Message us before you come so we can welcome you.</p></div>
  <div class="reveal"><h3>Talk to us</h3><p><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a> or <a href="tel:+{WA}">call {PHONE}</a>.</p></div></div>
</div></section>'''
page("visit.html", "Visit & Book · Wamuthere Gardens Nakuru", "Check a date at Wamuthere Gardens in Rutara, Nakuru, and find directions.", vi, "g6")
print("built 4 pages")
