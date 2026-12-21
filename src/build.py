"""Generates The Monzi Collection static site into the repo root. Run: python3 src/build.py"""
import hashlib, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent

def ver(p):
    return hashlib.md5((ROOT / p).read_bytes()).hexdigest()[:8]

NAV = [("index.html", "Home"), ("about.html", "About"), ("monzi-hills.html", "Monzi Hills"),
       ("monzi-botanica.html", "Monzi Botanica"), ("monzi-living.html", "Monzi Living"), ("contact.html", "Contact")]

def head(title, desc, page, accent="var(--olive)", hdr_always=False):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == page else ""}>{t}</a>' for h, t in NAV)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="claude:search" content="The Monzi Collection website: a luxury lifestyle brand site for Monzi Hills hilltop estate, Monzi Botanica natural skin and hair care, and Monzi Living furniture. Visitors explore chalets, weddings, the Cave Rock lounge, products and furniture, and send enquiries to WhatsApp. Olive, cream and timber tones with elegant serif type."><meta name="description" content="{desc}"><meta name="theme-color" content="#262A18">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="assets/img/estate-pool-dusk.webp">
<link rel="icon" href="assets/logo/collection-mark.svg" type="image/svg+xml"><link rel="preload" href="assets/fonts/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css?v={ver('assets/css/site.css')}"><style>:root{{--accent:{accent}}}</style></head>
<body><div class="curtain" aria-hidden="true"><img src="assets/logo/collection-mark-light.svg" alt=""></div><a href="#main" class="sr-skip" style="position:absolute;left:-999px">Skip to content</a>
<header class="hdr{' always' if hdr_always else ''}"><div class="wrap">
<a class="brand" href="index.html" aria-label="The Monzi Collection home"><img class="mk lt" src="assets/logo/collection-mark-light.svg" alt=""><img class="mk dk" src="assets/logo/collection-mark.svg" alt=""><span class="wm"><small>THE</small><b>MONZI</b><small>COLLECTION</small></span></a>
<nav class="nav" aria-label="Main">{nav}<a class="btn solid" href="contact.html">Enquire</a></nav>
<button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span></button></div></header><main id="main">"""

FOOT = r"""</main><footer class="ftr"><div class="wrap"><div class="top">
<div><a class="brand" href="index.html" aria-label="The Monzi Collection home"><img class="mk" src="assets/logo/collection-mark-light.svg" alt=""><span class="wm"><small>THE</small><b>MONZI</b><small>COLLECTION</small></span></a><p class="promise">Stay. Glow. Live.</p><p style="opacity:.7;margin-top:14px;max-width:34ch;font-size:14px">One dream. Three brands. One lifestyle.</p><p class="wa-line"><a href="https://wa.me/263782862447" target="_blank" rel="noopener">WhatsApp +263 78 286 2447</a></p></div>
<div><h4>The Collection</h4><ul><li><a href="about.html">About the Collection</a></li><li><a href="monzi-hills.html">Monzi Hills</a></li><li><a href="monzi-botanica.html">Monzi Botanica</a></li><li><a href="monzi-living.html">Monzi Living</a></li></ul></div>
<div><h4>Visit</h4><ul><li><a href="monzi-hills.html#plan">Plan your stay</a></li><li><a href="monzi-hills.html#weddings">Weddings</a></li><li><a href="monzi-hills.html#cave">Cave Rock Bar &amp; Lounge</a></li><li><a href="contact.html">Contact us</a></li></ul></div>
<div><h4>Join the Monzi community</h4><form class="nl" novalidate><label class="sr" for="nl-e" style="position:absolute;left:-999px">Email</label><input id="nl-e" type="email" placeholder="Your email address" autocomplete="email"><button>Join</button></form><p style="font-size:12px;opacity:.6;margin-top:10px">Opens WhatsApp to add you to the list.</p></div>
</div><div class="bot"><span>© <span data-year></span> The Monzi Collection. All rights reserved.</span>
<a class="credit" href="https://www.jaegermedia.co.zw/" target="_blank" rel="noopener">Designed &amp; Developed by Jaeger Media &amp; Technologies (Pvt) Ltd ↗</a></div></div></footer>
<div class="lb" role="dialog" aria-modal="true" aria-label="Image viewer"><img alt="" src="data:image/gif;base64,R0lGODlhAQABAAAAACw="><button class="x" aria-label="Close">×</button><button class="pv" aria-label="Previous">‹</button><button class="nx" aria-label="Next">›</button></div>
<script src="assets/js/lenis.min.js"></script><script src="assets/js/data.js?v=%(d)s"></script><script src="assets/js/site.js?v=%(s)s"></script><script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script></body></html>"""

def foot():
    return FOOT % {"d": ver("assets/js/data.js"), "s": ver("assets/js/site.js"), }

def img(src, alt, cls="", lazy=True, full=None):
    return f'<img src="assets/img/{src}.webp" alt="{alt}"{" loading=lazy" if lazy else ""}{f" class={cls}" if cls else ""}{f" data-full=assets/img/{full}.webp" if full else ""}>'

def collage(ids, alt):
    return '<div class="collage">' + ''.join(f'<img loading="lazy" src="assets/img/li-{i}.webp" alt="{alt if n==0 else ""}">' for n,i in enumerate(ids)) + '</div>'

def stepper(name, label, val, mn, mx):
    return f'''<div class="fld"><span class="lbl">{label}</span><div class="stepper" data-min="{mn}" data-max="{mx}"><button type="button" data-d="-1" aria-label="Fewer {label.lower()}">−</button><output aria-live="polite">{val}</output><input type="hidden" name="{name}" value="{val}" data-label="{label}"><button type="button" data-d="1" aria-label="More {label.lower()}">+</button></div></div>'''

# ---------------- HOME ----------------
home = head("The Monzi Collection | Stay. Glow. Live.", "The Monzi Collection brings together Monzi Hills hospitality, Monzi Botanica natural beauty and Monzi Living home décor. Three brands. One lifestyle.", "index.html") + f"""
<section class="hero"><div class="bg">{img('estate-aerial-chalets','Monzi Hills chalets, pool and lodge glowing at dusk', lazy=False)}</div>
<div class="wrap"><p class="eyebrow fade-in" style="color:#E8D3A8">The Monzi Collection · Three Brands. One Lifestyle.</p>
<h1><span class="w"><span>Stay.</span></span> <span class="w"><span>Glow.</span></span> <span class="w"><span><em>Live.</em></span></span></h1>
<div class="hero-row fade-in"><p>A vision brought to life through hospitality, beauty and the art of living.</p>
<div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn light" href="#brands">Discover our brands <span class="ar">→</span></a><a class="btn solid" href="monzi-hills.html#plan" style="--accent:#B08A4A">Plan a stay</a></div></div></div><span class="scroll-cue" aria-hidden="true"></span></section>

<section class="sec"><div class="wrap intro"><div class="rv"><p class="eyebrow">Welcome to the Collection</p><h2 style="margin-top:18px">Life, experienced <em>beautifully.</em></h2></div>
<div class="rv d1"><p class="lead">The Monzi Collection is a lifestyle brand built around the belief that life should be experienced beautifully, thoughtfully and meaningfully.</p>
<p>Born from a vision to create exceptional experiences and beautiful everyday living, the collection brings together three distinctive brands, each with its own identity, purpose and expression, united by one philosophy: to inspire a life well lived.</p>
<p>From memorable stays and meaningful experiences to natural beauty rituals and thoughtfully curated living spaces, The Monzi Collection brings together the things that make life special.</p></div></div></section>

<section class="expr" data-stage="0" aria-label="Three expressions, one vision"><div class="stick">
<div><p class="eyebrow">Three Expressions. One Vision.</p><div class="words" aria-hidden="true" style="margin-top:22px"><span class="on">Stay.</span><span>Glow.</span><span>Live.</span></div></div>
<div class="panels">
<a class="panel on" href="monzi-hills.html"><span class="m-word">Stay.</span><figure>{img('estate-aerial-day','Monzi Hills estate with chalets, pool and terraces')}</figure><div class="cap"><div><p class="eyebrow">Hospitality</p><h3 style="margin:6px 0">Monzi Hills</h3><p>An intimate hilltop estate for memorable escapes, beautiful celebrations, weddings and restorative retreats.</p></div><img src="assets/logo/hills-mark-light.png" alt=""></div></a>
<a class="panel" href="monzi-botanica.html"><span class="m-word">Glow.</span><figure class="stage">{img('bt-root-revival','Monzi Botanica Root Revival Shampoo in an olive bottle with gold pump')}</figure><div class="cap"><div><p class="eyebrow">Beauty &amp; Wellness</p><h3 style="margin:6px 0">Monzi Botanica</h3><p>Thoughtfully developed skin and hair care, rooted in botanical inspiration.</p></div><img src="assets/logo/botanica-mark-light.png" alt=""></div></a>
<a class="panel" href="monzi-living.html"><span class="m-word">Live.</span><figure>{collage(['hill-sofa','valley-chair','estate-bed','panorama-table'],'Monzi Living sofa, accent chair, estate bed and coffee table')}</figure><div class="cap"><div><p class="eyebrow">Home &amp; Décor</p><h3 style="margin:6px 0">Monzi Living</h3><p>Curated furniture, décor and home collections that bring warmth, character and timeless style home.</p></div><img src="assets/logo/living-mark-light.png" alt=""></div></a>
</div><div class="prog" aria-hidden="true"><i><b></b></i><i><b></b></i><i><b></b></i></div></div></section>

<section class="sec" id="brands"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Our Brands</p><h2 style="margin-top:14px">Choose your <em>expression.</em></h2></div><p class="lead rv d1" style="max-width:40ch">Each brand serves a different purpose, built on the same foundation: vision, creativity, quality and a passion for meaningful experiences.</p></div>
<div class="doors rv d1">
<a class="door" href="monzi-hills.html">{img('estate-pool-dusk','Infinity pool and deck at Monzi Hills','ph')}<div class="in"><img class="mk" src="assets/logo/hills-mark-light.png" alt=""><h3>Monzi Hills</h3><p>Stay Beautifully. Luxury chalets, weddings and retreats.</p><span class="go">Discover Monzi Hills →</span></div></a>
<a class="door prodshot" href="monzi-botanica.html">{img('bt-root-revival','Monzi Botanica Root Revival Shampoo','ph')}<div class="in"><img class="mk" src="assets/logo/botanica-mark-light.png" alt=""><h3>Monzi Botanica</h3><p>Glow Naturally. Natural skin and hair care.</p><span class="go">Explore the Collection →</span></div></a>
<a class="door" href="monzi-living.html"><div class="ph">{collage(['ember-chair','valley-chair','cave-side-table','estate-bed'],'Monzi Living lounge chair, accent chair, side table and bed')}</div><div class="in"><img class="mk" src="assets/logo/living-mark-light.png" alt=""><h3>Monzi Living</h3><p>Live Beautifully. Furniture, décor and home collections.</p><span class="go">Explore Monzi Living →</span></div></a>
</div></div></section>

<section class="sec dark"><div class="wrap"><div class="split"><div class="rv"><p class="eyebrow">The Monzi Philosophy</p><h2 style="margin-top:16px">More than a collection. <em>A way of life.</em></h2></div>
<p class="lead rv d1">Whether you are escaping to the hills, embracing a natural beauty ritual or creating a home that reflects your personality, there is a place for you within The Monzi Collection.</p></div>
<div class="pillars rv d2"><div><b>Vision</b><p>Every brand begins with a clear idea of a life well lived.</p></div><div><b>Creativity</b><p>Spaces, rituals and pieces designed with imagination.</p></div><div><b>Quality</b><p>Thoughtful materials, natural ingredients and lasting craft.</p></div><div><b>Passion</b><p>For creating meaningful experiences you carry with you.</p></div></div></div></section>

<section class="sec" style="padding-bottom:110px"><div class="wrap rail-head"><div class="rv"><p class="eyebrow">Featured Experiences</p><h2 style="margin-top:14px">Moments at <em>Monzi Hills.</em></h2></div><div class="rail-ctl" data-rail="r1"><button data-dir="prev" aria-label="Previous">←</button><button data-dir="next" aria-label="Next">→</button></div></div>
<div class="rail" id="r1">
<a class="card" href="monzi-hills.html#weddings"><figure>{img('wedding-aisle','Wedding aisle beside the pool at sunset')}</figure><h3>Weddings</h3><p>Say I do where love meets breathtaking views.</p></a>
<a class="card" href="monzi-hills.html#cave"><figure>{img('cave-lounge','Monzi Cave Rock Bar and Lounge lit by lanterns')}</figure><h3>Cave Rock Bar &amp; Lounge</h3><p>Firelight, stone, music and great company.</p></a>
<a class="card" href="monzi-hills.html#stay"><figure>{img('chalet','A-frame Monzi Lodge chalet at golden hour')}</figure><h3>Luxury Chalets</h3><p>Seven private chalets, each with a story of its own.</p></a>
<a class="card" href="monzi-hills.html#plan"><figure>{img('sunset-deck','Private deck overlooking the valley at sunset')}</figure><h3>Sunset Decks</h3><p>Scenic views from private decks.</p></a>
<a class="card" href="monzi-hills.html#plan"><figure>{img('garden-dining-circle','Circular garden dining deck lit at dusk')}</figure><h3>Signature Dining</h3><p>Locally inspired cuisine with panoramic views.</p></a>
</div></section>

<section class="sec" style="background:var(--cream)"><div class="wrap quote rv"><img class="mk" src="assets/logo/collection-mark.svg" alt="The Monzi Collection"><blockquote>One dream. Three brands. One lifestyle.</blockquote><p class="eyebrow">Welcome to The Monzi Collection</p><div style="margin-top:34px"><a class="btn solid" href="about.html">Our story <span class="ar">→</span></a></div></div></section>
""" + foot()

# ---------------- HILLS ----------------
plan_form = """<form class="glass" data-wa="Hello Monzi Hills, I'd like to plan a visit." novalidate>
<span class="lbl">What are you planning?</span><div class="chips" data-label="Occasion" data-chips-required>
""" + "".join(f'<label><input type="checkbox" name="occ" value="{o}"><span>{o}</span></label>' for o in ["Chalet stay", "Wedding", "Corporate retreat", "Wellness retreat", "Spa day", "Cave Rock evening", "Signature dining", "Private celebration"]) + """</div><p class="err" style="font-size:12px;color:#F2C48D;margin:-12px 0 12px"></p>
<div class="f-row"><div class="fld"><label for="p-in">Arrival</label><input id="p-in" type="date" data-label="Arrival"></div><div class="fld"><label for="p-out">Departure</label><input id="p-out" type="date" data-label="Departure"></div></div>
<div class="f-row">""" + stepper("guests", "Guests", 2, 1, 300) + stepper("chalets", "Chalets", 1, 0, 7) + """</div>
<div class="fld"><label for="p-name">Your name</label><input id="p-name" required data-label="Name" autocomplete="name" placeholder="Full name" data-msg="Please add your name."><span class="err"></span></div>
<div class="fld"><label for="p-note">Anything we should know?</label><textarea id="p-note" data-label="Notes" placeholder="Celebration details, dietary needs, timings..."></textarea></div>
<button class="btn solid" style="--accent:#B08A4A;width:100%;justify-content:center">Continue on WhatsApp <span class="ar">→</span></button>
<p class="handoff">This opens WhatsApp with your plan filled in. The Monzi team confirms availability and rates.</p></form>"""

hills = head("Monzi Hills | Hilltop Estate, Luxury Chalets, Weddings & Retreats", "Monzi Hills is an intimate hilltop estate with 7 luxury chalets, weddings, retreats, spa, signature dining and the Monzi Cave Rock Bar & Lounge.", "monzi-hills.html") + f"""
<section class="hero center"><div class="bg">{img('estate-pool-dusk','Monzi Hills infinity pool and terraces at dusk', lazy=False)}</div>
<div class="wrap" style="text-align:center"><img src="assets/logo/hills-light.png" alt="Monzi Hills, Hilltop Estate. With Love From Our Hills To Your Heart. Luxury Chalets, Weddings, Retreats." class="fade-in" style="width:min(520px,86vw);margin:0 auto 26px;filter:drop-shadow(0 6px 30px rgba(0,0,0,.35))">
<div class="fade-in" style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap"><a class="btn solid" href="#plan" style="--accent:#B08A4A">Plan your stay <span class="ar">→</span></a><a class="btn light" href="#menu">The Experience Menu</a></div></div><span class="scroll-cue" aria-hidden="true"></span></section>

<section class="sec" id="stay"><div class="wrap"><div class="intro"><div class="rv"><p class="eyebrow">Stay Beautifully.</p><h2 style="margin-top:16px">With love, from our hills <em>to your heart.</em></h2></div>
<div class="rv d1"><p class="lead">Monzi Hills is an intimate hilltop estate created for memorable escapes, beautiful celebrations, weddings and restorative retreats. A place where nature, comfort and meaningful experiences come together.</p>
<p>Seven private luxury chalets with en-suite bedrooms, private decks and scenic views. Monzi Botanica rituals in the spa and chalets. Evenings by firelight in the Cave Rock Bar &amp; Lounge.</p></div></div>
<div class="strip rv d2" style="margin-top:64px"><div><b>7</b><span>Private luxury chalets</span></div><div><b>6</b><span>Signature experiences</span></div><div><b>3</b><span>Brands, one lifestyle</span></div></div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><div class="split"><figure class="mask">{img('chalet','The Monzi Lodge chalet with A-frame thatched roof and private deck')}</figure>
<div class="copy rv"><p class="eyebrow">Our Luxury Chalets</p><h2 style="margin-top:14px">Each with a story <em>of its own.</em></h2><p class="lead">Thatched A-frame chalets set along lantern-lit paths, opening onto decks that face the valley.</p>
<ul style="list-style:none;margin-top:22px;border-top:1px solid var(--line)">{''.join(f'<li style="padding:12px 0;border-bottom:1px solid var(--line)">{t}</li>' for t in ['En-suite bedrooms','Scenic views and private decks','Gourmet in-room meals','Monzi Botanica amenities'])}</ul><a class="btn solid" href="#plan">Enquire about a stay <span class="ar">→</span></a></div></div></div></section>

<section class="sec dark" id="menu"><div class="wrap"><div class="rail-head" style="margin:0"><div class="rv"><p class="eyebrow">The Monzi Hills Experience Menu</p><h2 style="margin-top:14px">Extraordinary moments. <em>Timeless memories.</em></h2></div><p class="lead rv d1" style="max-width:38ch">A collection of signature experiences designed to relax, reconnect and inspire.</p></div>
<div class="xp"><div class="xp-tabs" role="tablist" aria-label="Experiences"></div><div class="xp-view" id="xp-view" role="tabpanel" aria-live="polite"></div></div></div></section>

<section class="sec" id="weddings"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Weddings &amp; Celebrations</p><h2 style="margin-top:14px">Say I do <em>above the valley.</em></h2></div><a class="btn solid rv d1" href="#plan">Plan your wedding <span class="ar">→</span></a></div>
<div class="mosaic" data-gallery>
<figure class="m-a mask">{img('wedding-floral','Floral wedding arch and reception by the Monzi Hills pool')}</figure>
<figure class="m-b mask">{img('wedding-aisle','White wedding aisle beside the infinity pool at sunset')}</figure>
<figure class="m-c mask">{img('wedding-pool','Reception terrace with the Monzi monogram dance floor')}</figure>
<figure class="m-d mask">{img('garden-path','Garden path leading to the dining circle')}</figure>
<figure class="m-e mask">{img('estate-aerial-chalets','The estate lit for an evening celebration')}</figure></div>
<p class="lead rv" style="margin-top:34px">Ceremony and reception settings, customised wedding packages, bridal preparation suites and exclusive use of the estate.</p></div></section>

<section class="sec dark" id="cave" style="background:#1B1710"><div class="wrap"><div class="split rev"><figure class="mask">{img('cave-bar','Inside the Monzi Cave Rock Bar with stone walls and lanterns')}</figure>
<div class="copy rv"><p class="eyebrow">Monzi Cave Rock Bar &amp; Lounge</p><h2 style="margin-top:14px">Firelight, stone, music <em>and great company.</em></h2>
<p class="lead">Carved into the granite of the hill, the lounge is where evenings at Monzi Hills begin and end.</p>
<div class="pillars" style="grid-template-columns:1fr 1fr;margin-top:30px"><div><b>Cocktails</b><p>Signature cocktails and fine wines.</p></div><div><b>Live music</b><p>Acoustic sessions and themed nights.</p></div><div><b>Sunset hours</b><p>Golden light over the boulders.</p></div><div><b>Private</b><p>Celebrations for your own guests.</p></div></div>
<a class="btn light" href="#plan" style="margin-top:34px">Book a Cave Rock evening <span class="ar">→</span></a></div></div>
<div class="mosaic" data-gallery style="margin-top:60px"><figure class="m-c mask">{img('cave-entrance','Stone steps leading to the Cave Rock lounge entrance')}</figure><figure class="m-d mask">{img('cave-lounge','Leather lounge seating inside the cave bar')}</figure><figure class="m-e mask">{img('x-cave','Candle-lit bar inside the cave')}</figure></div></div></section>

<section class="sec" style="background:var(--olive);color:var(--ivory)"><div class="wrap"><p class="eyebrow rv">More than a destination. It's an experience.</p>
<div class="five rv d1"><div><b>Scenic Views</b><p>Breathtaking landscapes at every turn.</p></div><div><b>Intimate Spaces</b><p>For meaningful moments.</p></div><div><b>Luxury &amp; Comfort</b><p>Thoughtful details, exceptional service.</p></div><div><b>Nature &amp; Tranquility</b><p>Reconnect with what matters.</p></div><div><b>Signature Experiences</b><p>Created for a lifetime of memories.</p></div></div></div></section>

<section class="sec"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Gallery</p><h2 style="margin-top:14px">The estate.</h2></div><p class="lead rv d1" style="max-width:34ch">Select any image to view it larger.</p></div>
<div class="mosaic" data-gallery>
<figure class="m-a mask">{img('estate-aerial-day','Aerial view of Monzi Hills chalets and main lodge by day')}</figure><figure class="m-b mask">{img('sunset-deck','Sunset deck with lanterns and armchairs')}</figure>
<figure class="m-c mask">{img('garden-dining-circle','Circular dining deck in the gardens')}</figure><figure class="m-d mask">{img('cave-entrance','Stone steps to the Cave Rock lounge')}</figure><figure class="m-e mask">{img('chalet','A Monzi Hills chalet at golden hour')}</figure></div></div></section>

<section class="sec plan" id="plan"><div class="bg">{img('estate-aerial-day','Monzi Hills estate')}</div><div class="wrap plan-grid">
<div class="rv"><p class="eyebrow" style="color:#E8D3A8">Enquiries &amp; Reservations</p><h2 style="margin-top:14px">Plan your time <em>at Monzi Hills.</em></h2><p class="lead" style="color:rgba(251,248,242,.8);margin-top:18px">Choose what you'd like, add your dates and guests, and we'll prepare your enquiry for the Monzi team.</p></div>
<div class="rv d1">{plan_form}</div></div></section>
""" + foot()

# ---------------- BOTANICA ----------------
bot = head("Monzi Botanica | Natural Skin & Hair Care", "Monzi Botanica celebrates the beauty of nature through thoughtfully developed skin and hair care. Pure Care. Naturally.", "monzi-botanica.html", accent="#33402A", hdr_always=True) + f"""
<section class="phero" style="background:var(--botanica)"><div class="copy"><img class="lg fade-in" src="assets/logo/botanica-mark-light.png" alt="Monzi Botanica" style="width:120px"><p class="eyebrow">Beauty &amp; Wellness</p><h1 style="margin-top:12px">Glow <em>Naturally.</em></h1>
<p>Our beauty and wellness brand celebrates the beauty of nature through thoughtfully developed skin and hair care products.</p><div style="margin-top:30px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn light" href="#range">Explore the Collection <span class="ar">→</span></a></div></div>
<figure class="stage">{img('bt-root-revival','Monzi Botanica Root Revival Shampoo, olive bottle with gold pump', lazy=False)}</figure></section>

<section class="sec"><div class="wrap intro"><div class="rv"><p class="eyebrow">Our Botanical Philosophy</p><h2 style="margin-top:16px">Pure Care. <em>Naturally.</em></h2></div>
<div class="rv d1"><p class="lead">Rooted in botanical inspiration, Monzi Botanica encourages natural care, self-care and everyday wellness.</p><p>Nature's finest botanicals for healthier, stronger, more beautiful hair and skin. The same rituals guests enjoy in the spa and chalets at Monzi Hills.</p>
<div class="badges" style="color:var(--botanica)"><span>Plant-powered</span><span>Cruelty free</span><span>Paraben free</span><span>Sulfate free</span></div></div></div></section>

<section class="sec" id="range" style="background:var(--cream);padding-top:100px"><div class="wrap"><div class="rail-head" style="margin:0"><div class="rv"><p class="eyebrow">The Collection</p><h2 style="margin-top:14px">Botanical luxury for hair, <em>skin and home.</em></h2></div>
<button class="btn rv d1" type="button" data-open="assets/img/botanica-range.webp" data-alt="Monzi Botanica full product range sheet">View the full range sheet</button></div>
<div class="filters" role="group" aria-label="Filter products"><button aria-pressed="true" data-f="all">All</button><button aria-pressed="false" data-f="hair">Haircare</button><button aria-pressed="false" data-f="skin">Skincare</button><button aria-pressed="false" data-f="body">Body &amp; Wellness</button></div>
<div class="prods"></div></div></section>

<section class="sec"><div class="wrap split"><figure class="mask">{img('chalet','A Monzi Hills chalet where Botanica rituals are part of every stay')}</figure>
<div class="copy rv"><p class="eyebrow">At Monzi Hills</p><h2 style="margin-top:14px">Use Monzi Botanica in the <em>spa and chalets.</em></h2><p class="lead">Every stay at Monzi Hills includes the Botanica ritual, so you can take the glow home with you.</p><a class="btn solid" href="monzi-hills.html">Discover Monzi Hills <span class="ar">→</span></a></div></div></section>

<section class="sec faq" style="padding-top:0"><div class="wrap" style="max-width:900px"><p class="eyebrow rv">Questions</p><h2 class="rv" style="margin:14px 0 30px">Good to know.</h2>
<details><summary>How do I order Monzi Botanica?</summary><p>Select Enquire on any product and your request opens on WhatsApp. The team will confirm sizes, prices and delivery.</p></details>
<details><summary>What makes the range natural?</summary><p>Each product is built around botanical ingredients such as baobab, marula, rosemary, aloe vera and shea butter. The range is plant-powered, cruelty free, paraben free and sulfate free.</p></details>
<details><summary>Where can I experience the products?</summary><p>Monzi Botanica is used in the spa and chalets at Monzi Hills.</p></details>
<details><summary>Can I buy online?</summary><p>Online ordering is being prepared. For now, the Monzi team handles every order personally on WhatsApp.</p></details></div></section>
""" + foot()

# ---------------- LIVING ----------------
living = head("Monzi Living | Furniture, Décor & Home Collections", "Monzi Living brings curated furniture, décor and home collections inspired by Monzi Hills. Timeless pieces for a home that feels like nature.", "monzi-living.html", accent="#4A3426", hdr_always=True) + f"""
<section class="phero" style="background:var(--living)"><div class="copy"><img class="lg fade-in" src="assets/logo/living-light.png" alt="Monzi Living. Furniture, Décor, Home Collections."><p class="eyebrow">Home &amp; Décor</p><h1 style="margin-top:12px">Live <em>Beautifully.</em></h1>
<p>Timeless pieces for a home that feels like nature. Furniture, décor and home collections inspired by the Monzi Hills experience.</p><div style="margin-top:30px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn light" href="#catalogue">Explore Monzi Living <span class="ar">→</span></a><a class="btn light" href="#custom">Custom furniture</a></div></div>
<figure>{collage(['hill-sofa','estate-bed','harvest-table','ember-cabinet'],'Monzi Living Signature Hill Sofa, Estate Bed, Harvest Table and Ember Bar Cabinet')}</figure></section>

<section class="sec"><div class="wrap intro"><div class="rv"><p class="eyebrow">About Monzi Living</p><h2 style="margin-top:16px">Take the Monzi Hills feeling <em>home.</em></h2></div>
<div class="rv d1"><p class="lead">Our home and décor brand is inspired by the art of creating beautiful, welcoming spaces.</p><p>Through thoughtfully curated furniture, décor and home collections, Monzi Living brings warmth, character and timeless style into everyday living.</p>
<div class="badges" style="color:var(--living)"><span>Natural materials</span><span>Timeless designs</span><span>Beautiful spaces</span><span>A home you'll love</span></div></div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><div class="rail-head" style="margin:0"><div class="rv"><p class="eyebrow">Product Catalogue</p><h2 style="margin-top:14px">The collections.</h2></div><button class="btn rv d1" type="button" data-open="assets/img/living-catalogue.webp" data-alt="Monzi Living catalogue sheet">View the catalogue sheet</button></div>
<div id="catalogue"></div>
<div class="coll rv"><div class="coll-h"><h3>The Monzi Living Décor Collection</h3><i>The finishing touches.</i></div><div class="decor">{''.join(f'<span>{d}</span>' for d in ['Botanical Vases','Artisan Mirrors','Luxury Throws','Candle Collection','Fragrance Diffusers','Woven Baskets','Statement Wall Art','Heritage Rugs'])}</div></div></div></section>

<section class="sec" id="custom" style="background:var(--cream)"><div class="wrap split"><div class="copy rv"><p class="eyebrow">Custom Furniture</p><h2 style="margin-top:14px">Made for <em>your space.</em></h2><p class="lead">Tell us about the room, the piece and the feeling you want. We'll prepare your request for the Monzi Living team.</p></div>
<form class="light-form rv d1" data-wa="Hello Monzi Living, I'd like a custom furniture enquiry." novalidate>
<span class="lbl">Which room?</span><div class="chips" data-label="Room">{''.join(f'<label><input type="checkbox" value="{r}"><span>{r}</span></label>' for r in ['Living room','Bedroom','Dining','Home bar','Office','Lodge or hospitality'])}</div>
<div class="fld"><label for="c-piece">The piece you have in mind</label><input id="c-piece" required data-label="Piece" placeholder="e.g. a 10-seater harvest table" data-msg="Tell us which piece you need."><span class="err"></span></div>
<div class="f-row"><div class="fld"><label for="c-size">Approximate size</label><input id="c-size" data-label="Size" placeholder="W x D x H"></div><div class="fld"><label for="c-name">Your name</label><input id="c-name" required data-label="Name" autocomplete="name" data-msg="Please add your name."><span class="err"></span></div></div>
<div class="fld"><label for="c-note">Finishes, fabrics, timing</label><textarea id="c-note" data-label="Notes"></textarea></div>
<button class="btn solid">Continue on WhatsApp <span class="ar">→</span></button><p class="handoff" style="color:var(--muted)">Opens WhatsApp with your request filled in.</p></form></div></section>
""" + foot()

# ---------------- ABOUT ----------------
about = head("About The Monzi Collection | Three Expressions. One Distinctive Lifestyle.", "The Monzi Collection is a curated lifestyle collection bringing together hospitality, beauty and wellness, and contemporary home living.", "about.html", hdr_always=True) + f"""
<section class="sec" style="padding-top:170px"><div class="wrap"><p class="eyebrow rv">About Us</p><h1 class="rv d1" style="font-size:clamp(52px,8vw,128px);margin-top:18px;max-width:12ch">Three expressions. <em>One distinctive lifestyle.</em></h1></div></section>
<section style="padding:0 var(--pad)"><figure class="mask" style="max-width:var(--max);margin:0 auto;aspect-ratio:21/9;border-radius:6px;overflow:hidden">{img('garden-path','Lantern-lit garden path at Monzi Hills')}</figure></section>
<section class="sec"><div class="wrap intro"><div class="rv"><p class="eyebrow">Our Story</p><h2 style="margin-top:16px">Born from <em>a vision.</em></h2></div>
<div class="rv d1"><p class="lead">The Monzi Collection is a curated lifestyle collection bringing together hospitality, beauty and wellness, and contemporary home living.</p>
<p>Rooted in a passion for thoughtful experiences, natural beauty and inspired living, our collection brings together three distinctive brands: Monzi Hills, Monzi Botanica and Monzi Living.</p>
<p>Each brand has its own identity, purpose and expression, yet they share one philosophy: to create meaningful experiences, celebrate individuality and bring beauty into everyday life.</p></div></div></section>
<section class="sec dark"><div class="wrap"><p class="eyebrow rv">Our Promise</p><h2 class="rv d1" style="margin-top:14px;font-size:clamp(60px,10vw,160px)"><em>Stay. Glow. Live.</em></h2>
<div class="pillars three rv d2"><div><b>Monzi Hills</b><p>A hilltop estate. 7 luxury chalets. Weddings, retreats, and moments that stay with you.</p><a class="go" href="monzi-hills.html" style="display:inline-block;margin-top:14px;font:600 11px var(--sans);letter-spacing:.2em;text-transform:uppercase;border-bottom:1px solid">Discover →</a></div>
<div><b>Monzi Botanica</b><p>Natural skin and hair care, crafted to nourish.</p><a href="monzi-botanica.html" style="display:inline-block;margin-top:14px;font:600 11px var(--sans);letter-spacing:.2em;text-transform:uppercase;border-bottom:1px solid">Explore →</a></div>
<div><b>Monzi Living</b><p>Furniture, décor and home collections inspired by the Monzi Hills experience.</p><a href="monzi-living.html" style="display:inline-block;margin-top:14px;font:600 11px var(--sans);letter-spacing:.2em;text-transform:uppercase;border-bottom:1px solid">Explore →</a></div></div></div></section>
<section class="sec"><div class="wrap split"><figure class="mask">{img('c-bedroom','A Monzi Hills chalet bedroom opening onto the hills')}</figure><div class="copy rv"><p class="eyebrow">One Lifestyle</p><h2 style="margin-top:14px">Visit Monzi Hills. <em>Take the feeling home.</em></h2>
<p class="lead">Visit Monzi Hills. Use Monzi Botanica in the spa and chalets. Take the Monzi Living feeling home.</p><a class="btn solid" href="contact.html">Get in touch <span class="ar">→</span></a></div></div></section>
""" + foot()

# ---------------- CONTACT ----------------
contact = head("Contact The Monzi Collection", "Enquire about Monzi Hills stays, weddings and retreats, Monzi Botanica products or Monzi Living furniture.", "contact.html", hdr_always=True) + f"""
<section class="sec" style="padding-top:170px"><div class="wrap split" style="align-items:start">
<div class="rv"><p class="eyebrow">Contact Us</p><h1 style="font-size:clamp(52px,7vw,110px);margin-top:16px">Let's create <em>something beautiful.</em></h1>
<p class="lead" style="margin-top:22px">Tell us which Monzi brand you're enquiring about and we'll prepare your message for the team on WhatsApp.</p><p class="lead" style="margin-top:14px">Or message us directly: <a href="https://wa.me/263782862447" target="_blank" rel="noopener" style="text-decoration:underline">+263 78 286 2447</a></p>
<figure class="mask" style="margin-top:40px;border-radius:6px;overflow:hidden;aspect-ratio:4/3">{img('sunset-deck','A private Monzi Hills deck at sunset')}</figure></div>
<form class="light-form rv d1" data-wa="Hello Monzi Collection," novalidate style="background:var(--cream);padding:clamp(22px,3vw,40px);border-radius:14px">
<span class="lbl">Which brand?</span><div class="chips" data-label="Brand" data-chips-required>{''.join(f'<label><input type="checkbox" value="{b}"><span>{b}</span></label>' for b in ['Monzi Hills','Monzi Botanica','Monzi Living','The Collection'])}</div><p class="err" style="font-size:12px;color:#A3452B;margin:-12px 0 12px"></p>
<div class="fld"><label for="k-name">Your name</label><input id="k-name" required data-label="Name" autocomplete="name" data-msg="Please add your name."><span class="err"></span></div>
<div class="f-row"><div class="fld"><label for="k-mail">Email</label><input id="k-mail" type="email" data-label="Email" autocomplete="email"></div><div class="fld"><label for="k-tel">Phone</label><input id="k-tel" type="tel" data-label="Phone" autocomplete="tel"></div></div>
<div class="fld"><label for="k-msg">Your message</label><textarea id="k-msg" required data-label="Message" data-msg="Please add a short message."></textarea><span class="err"></span></div>
<button class="btn solid" style="width:100%;justify-content:center">Continue on WhatsApp <span class="ar">→</span></button><p class="handoff" style="color:var(--muted)">This opens WhatsApp with your message filled in. Press send there to reach us.</p></form></div></section>
""" + foot()

pages = {"index.html": home, "monzi-hills.html": hills, "monzi-botanica.html": bot, "monzi-living.html": living, "about.html": about, "contact.html": contact}
for name, html in pages.items():
    assert "\u2014" not in html, f"em dash in {name}"
    (ROOT / name).write_text(html, encoding="utf-8")
print("built", list(pages))
