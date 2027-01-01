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
<div><a class="brand" href="index.html" aria-label="The Monzi Collection home"><img class="mk" src="assets/logo/collection-mark-light.svg" alt=""><span class="wm"><small>THE</small><b>MONZI</b><small>COLLECTION</small></span></a><p class="promise">Stay. Glow. Live.</p><p style="opacity:.7;margin-top:14px;max-width:34ch;font-size:14px">One dream. Three brands. One lifestyle.</p><p class="wa-line"><a href="https://wa.me/263720030199" target="_blank" rel="noopener">WhatsApp +263 72 003 0199</a><br><a href="mailto:experiences@monzihills.com">experiences@monzihills.com</a><br><span style="opacity:.75">Goromonzi–Ruwa area, 40 min from Harare CBD</span></p></div>
<div><h4>The Collection</h4><ul><li><a href="about.html">About the Collection</a></li><li><a href="monzi-hills.html">Monzi Hills</a></li><li><a href="monzi-botanica.html">Monzi Botanica</a></li><li><a href="monzi-living.html">Monzi Living</a></li></ul></div>
<div><h4>Monzi Hills</h4><ul><li><a href="weddings.html">Weddings &amp; Proposals</a></li><li><a href="picnics.html">Picnic Collection</a></li><li><a href="camping.html">Bush Camping</a></li><li><a href="day-retreats.html">Day Retreats</a></li><li><a href="contact.html">Bookings &amp; contact</a></li></ul></div>
<div><h4>Join the Monzi community</h4><form class="nl" novalidate><label class="sr" for="nl-e" style="position:absolute;left:-999px">Email</label><input id="nl-e" type="email" placeholder="Your email address" autocomplete="email"><button>Join</button></form><p style="font-size:12px;opacity:.6;margin-top:10px">Opens WhatsApp to add you to the list.</p></div>
</div><div class="bot"><span>© <span data-year></span> The Monzi Collection. All rights reserved.</span>
<a class="credit" href="https://www.jaegermedia.co.zw/" target="_blank" rel="noopener">Designed &amp; Developed by Jaeger Media &amp; Technologies (Pvt) Ltd ↗</a></div></div></footer>
<dialog id="book" aria-labelledby="book-t"><div class="dh"><div><h3 id="book-t">Book your Monzi experience</h3><p>Tell us what you're planning and our team will get back to you.</p></div><button type="button" data-close aria-label="Close">×</button></div>
<form class="light-form" data-wa="Hello Monzi Hills, I'd like to book an experience." novalidate>
<div class="f-row"><div class="fld"><label for="b-exp">Experience</label><select id="b-exp" data-label="Experience"></select></div><div class="fld"><label for="b-pkg">Package</label><select id="b-pkg" data-label="Package"></select></div></div>
<div class="f-row"><div class="fld"><label for="b-date">Preferred date</label><input id="b-date" type="date" required data-label="Preferred date" data-msg="Choose a preferred date."><span class="err"></span></div><div class="fld"><label for="b-guests">Number of guests</label><input id="b-guests" type="number" min="1" max="300" value="2" required data-label="Guests" data-msg="How many guests?"><span class="err"></span></div></div>
<div class="f-row"><div class="fld"><label for="b-name">Your name</label><input id="b-name" required autocomplete="name" data-label="Name" data-msg="Please add your name."><span class="err"></span></div><div class="fld"><label for="b-tel">WhatsApp number</label><input id="b-tel" type="tel" autocomplete="tel" data-label="WhatsApp number" placeholder="+263"></div></div>
<div class="fld"><label for="b-note">Special requests</label><textarea id="b-note" data-label="Special requests" placeholder="Occasion, dietary needs, add-ons..."></textarea></div>
<button class="btn solid" style="width:100%%;justify-content:center">Send enquiry on WhatsApp <span class="ar">→</span></button><p class="handoff" style="color:var(--muted)"></p>
<p style="font-size:12px;color:var(--muted);margin-top:8px">Advance reservation only. A deposit secures your booking. Or email experiences@monzihills.com</p></form></dialog>
<a class="wa-fab" href="https://wa.me/263720030199?text=Hello%%20Monzi%%20Hills%%2C%%20I%%27d%%20like%%20to%%20make%%20a%%20booking." target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3Z"/></svg>Book on WhatsApp</a>
<div class="lb" role="dialog" aria-modal="true" aria-label="Image viewer"><img alt="" src="data:image/gif;base64,R0lGODlhAQABAAAAACw="><button class="x" aria-label="Close">×</button><button class="pv" aria-label="Previous">‹</button><button class="nx" aria-label="Next">›</button></div>
<script src="assets/js/lenis.min.js"></script><script src="assets/js/data.js?v=%(d)s"></script><script src="assets/js/site.js?v=%(s)s"></script><script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script></body></html>"""

def foot():
    return FOOT % {"d": ver("assets/js/data.js"), "s": ver("assets/js/site.js"), }

FALLBACK = {"pc-hero": "sunset-deck", "pc-sunset": "sunset-deck", "pc-proposal": "wedding-floral"}
def img(src, alt, cls="", lazy=True, full=None):
    if not (ROOT / f"assets/img/{src}.webp").exists(): src = FALLBACK.get(src, src)
    return f'<img src="assets/img/{src}.webp" alt="{alt}"{" loading=lazy" if lazy else ""}{f" class={cls}" if cls else ""}{f" data-full=assets/img/{full}.webp" if full else ""}>'

def collage(ids, alt):
    return '<div class="collage">' + ''.join(f'<img loading="lazy" src="assets/img/li-{i}.webp" alt="{alt if n==0 else ""}">' for n,i in enumerate(ids)) + '</div>'

def stepper(name, label, val, mn, mx):
    return f'''<div class="fld"><span class="lbl">{label}</span><div class="stepper" data-min="{mn}" data-max="{mx}"><button type="button" data-d="-1" aria-label="Fewer {label.lower()}">−</button><output aria-live="polite">{val}</output><input type="hidden" name="{name}" value="{val}" data-label="{label}"><button type="button" data-d="1" aria-label="More {label.lower()}">+</button></div></div>'''

# ---------------- HOME ----------------
home = head("The Monzi Collection | Stay. Glow. Live.", "The Monzi Collection brings together Monzi Hills hospitality, Monzi Botanica natural beauty and Monzi Living home décor. Three brands. One lifestyle.", "index.html") + f"""
<section class="hero"><div class="bg">{img('home-sunset','Golden sunset through savanna trees in the Zimbabwean countryside', lazy=False)}</div>
<div class="wrap"><p class="eyebrow fade-in" style="color:#E8D3A8">The Monzi Collection · Three Brands. One Lifestyle.</p>
<h1><span class="w"><span>Stay.</span></span> <span class="w"><span>Glow.</span></span> <span class="w"><span><em>Live.</em></span></span></h1>
<div class="hero-row fade-in"><p>A vision brought to life through hospitality, beauty and the art of living.</p>
<div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn light" href="#brands">Discover our brands <span class="ar">→</span></a><button type="button" class="btn solid" data-book="" style="--accent:#B08A4A">Book an experience</button></div></div></div><span class="scroll-cue" aria-hidden="true"></span></section>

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
<a class="card" href="weddings.html"><figure>{img('wedding-aisle','Wedding aisle beside the pool at sunset')}</figure><h3>Weddings &amp; Proposals</h3><p>Intimate weddings from US$700. Proposals from US$300.</p></a>
<a class="card" href="picnics.html"><figure>{img('pc-hero','A styled Monzi Hills picnic in the hills')}</figure><h3>The Picnic Collection</h3><p>Styled picnics from US$75.</p></a>
<a class="card" href="camping.html"><figure>{img('sunset-deck','Sunset over the hills')}</figure><h3>Bush Camping</h3><p>Sleep under the stars from US$160.</p></a>
<a class="card" href="day-retreats.html"><figure>{img('garden-path','Lantern-lit garden path')}</figure><h3>Day Retreats</h3><p>Slow down and reconnect from US$120.</p></a>
<a class="card" href="picnics.html"><figure>{img('pc-sunset','The Sunset Experience picnic at golden hour')}</figure><h3>The Sunset Experience</h3><p>Golden hour, styled for you.</p></a>
</div></section>

<section class="sec" style="background:var(--cream)"><div class="wrap quote rv"><img class="mk" src="assets/logo/collection-mark.svg" alt="The Monzi Collection"><blockquote>One dream. Three brands. One lifestyle.</blockquote><p class="eyebrow">Welcome to The Monzi Collection</p><div style="margin-top:34px"><a class="btn solid" href="about.html">Our story <span class="ar">→</span></a></div></div></section>
""" + foot()

# ---------------- HILLS (outdoor experiences hub) ----------------
HILLS_SUB = [("monzi-hills.html", "Overview"), ("weddings.html", "Weddings & Proposals"), ("picnics.html", "Picnics"), ("camping.html", "Bush Camping"), ("day-retreats.html", "Day Retreats"), ("corporate.html", "Corporate"), ("monzi-hills.html#gallery", "Gallery"), ("contact.html", "Bookings")]
def subnav(cur):
    return '<nav class="subnav" aria-label="Monzi Hills"><div class="wrap">' + ''.join(f'<a href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in HILLS_SUB) + '</div></nav>'

BOOKING_INFO = ["All experiences are by advance reservation.", "Bookings are subject to availability.", "A deposit is required to secure a booking.", "Final payment deadlines are shared on confirmation.", "Special dietary requirements must be shared in advance.", "Customised experiences are available on request.", "Exact arrival instructions are shared after confirmation.", "Private bookings only."]
def booking_info(title="Good to know before you book"):
    return f'''<section class="sec dark"><div class="wrap"><div class="split" style="align-items:start"><div class="rv"><p class="eyebrow">Booking information</p><h2 style="margin-top:14px">{title}</h2></div>
<div class="rv d1"><ul class="info-list">{''.join(f'<li>{x}</li>' for x in BOOKING_INFO)}</ul><button type="button" class="btn light" data-book="" style="margin-top:34px">Enquire &amp; Reserve <span class="ar">→</span></button></div></div></div></section>'''

def exp_hero(img_name, alt, eyebrow, title, lead, key):
    return f'''<section class="hero"><div class="bg">{img(img_name, alt, lazy=False)}</div>
<div class="wrap"><p class="eyebrow fade-in" style="color:#E8D3A8">{eyebrow}</p><h1 class="split-words" style="font-size:clamp(54px,9vw,140px)">{title}</h1>
<div class="hero-row fade-in"><p>{lead}</p><div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn light" href="#packages">View packages <span class="ar">→</span></a><button type="button" class="btn solid" data-book="{key}" style="--accent:#B08A4A">Enquire &amp; Reserve</button></div></div></div><span class="scroll-cue" aria-hidden="true"></span></section>'''

hills = head("Monzi Hills | Weddings, Picnics, Bush Camping & Day Retreats near Harare", "Monzi Hills is a hilltop destination in the Goromonzi–Ruwa area, about 40 minutes from Harare CBD, for intimate weddings, proposals, curated picnics, bush camping and day retreats.", "monzi-hills.html") + f"""
<section class="hero center"><div class="bg">{img('hills-kopjes','Granite kopjes and msasa woodland in the hills of Zimbabwe', lazy=False)}</div>
<div class="wrap" style="text-align:center"><img src="assets/logo/hills-light.png" alt="Monzi Hills, Hilltop Estate. With Love From Our Hills To Your Heart." class="fade-in" style="width:min(500px,84vw);margin:0 auto 22px;filter:drop-shadow(0 6px 30px rgba(0,0,0,.35))">
<p class="fade-in" style="max-width:52ch;margin:0 auto 26px;color:rgba(251,248,242,.88)">A beautiful hilltop destination for intimate weddings, romantic proposals, curated picnics, bush camping and private retreats.</p>
<div class="fade-in" style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap"><a class="btn light" href="#experiences">Explore our experiences <span class="ar">→</span></a><button type="button" class="btn solid" data-book="" style="--accent:#B08A4A">Make a booking</button></div></div><span class="scroll-cue" aria-hidden="true"></span></section>
{subnav('monzi-hills.html')}
<section class="sec"><div class="wrap intro"><div class="rv"><p class="eyebrow">More than a destination</p><h2 style="margin-top:16px">A little nature. A little luxury. <em>A lot of peace.</em></h2></div>
<div class="rv d1"><p class="lead">Escape the ordinary and reconnect with nature at Monzi Hills, set in the rolling hills of the Goromonzi–Ruwa area, about 40 minutes from Harare CBD.</p>
<p>Whether you're planning a romantic picnic, an intimate wedding, a night under the stars or a relaxing day away, we curate memorable outdoor experiences surrounded by nature. Every booking is private and prepared especially for you.</p>
<div class="strip" style="margin-top:34px"><div><b>40 min</b><span>From Harare CBD</span></div><div><b>6</b><span>Ways to experience the hills</span></div><div><b>100%</b><span>Private bookings</span></div></div></div></div></section>

<section class="sec" id="experiences" style="padding-top:0"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Choose your experience</p><h2 style="margin-top:14px">Explore the hills. <em>Create lasting memories.</em></h2></div></div>
<div class="exp-grid five">
<a class="exp rv" href="weddings.html">{img('wedding-aisle','Wedding aisle by the pool at sunset')}<div class="in"><h3>Weddings &amp; Proposals</h3><p>Intimate weddings and unforgettable proposals.</p><span class="from">From US$300</span></div></a>
<a class="exp rv d1" href="picnics.html">{img('pc-hero','A styled Monzi Hills picnic in the hills')}<div class="in"><h3>Picnic Experiences</h3><p>Curated outdoor dining, celebrations and private picnics.</p><span class="from">From US$75</span></div></a>
<a class="exp rv d2" href="camping.html">{img('sunset-deck','Sunset over the hills from a private deck')}<div class="in"><h3>Bush Camping</h3><p>Sleep under the stars. Wake up to the hills.</p><span class="from">From US$160</span></div></a>
<a class="exp rv d3" href="day-retreats.html">{img('garden-path','Lantern-lit garden path at Monzi Hills')}<div class="in"><h3>Day Retreats</h3><p>Slow down, breathe deeply and reconnect.</p><span class="from">From US$120</span></div></a>
<a class="exp rv d4" href="corporate.html">{img('garden-dining-circle','Garden dining circle set for a corporate gathering')}<div class="in"><h3>Corporate Retreats</h3><p>Meet, connect and celebrate in the hills.</p><span class="from">Tailored quotes</span></div></a>
</div></div></section>

<section class="sec" style="background:var(--olive);color:var(--ivory)"><div class="wrap"><p class="eyebrow rv" style="color:#E8D3A8">Made for your moments</p><h2 class="rv d1" style="margin-top:14px;max-width:18ch">Birthdays. Anniversaries. Bridal celebrations. Proposals. <em>Romantic escapes.</em></h2><p class="lead rv d2" style="color:rgba(251,248,242,.8);margin-top:22px">Whatever the occasion, let us create the setting.</p></div></section>

<section class="sec land" style="background:var(--cream)"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">The land</p><h2 style="margin-top:14px">Real hills. <em>Real views.</em></h2></div><p class="lead rv d1" style="max-width:38ch">Granite kopjes, msasa woodland and wide valley views. This is the land where every Monzi Hills experience is set.</p></div>
<div class="land-row" data-gallery><figure class="mask rv">{img('land-1','Granite rock above the msasa woodland at Monzi Hills')}</figure><figure class="mask rv d1">{img('land-2','Looking out across the valley from the hilltop')}</figure><figure class="mask rv d2">{img('land-3','Evening clouds over the Monzi Hills woodland')}</figure><figure class="mask rv">{img('land-4','Granite boulders under the trees at Monzi Hills')}</figure><figure class="mask rv d1">{img('land-5','Sunset from the rocks at Monzi Hills')}</figure><figure class="mask rv d2">{img('land-6','The view from the kopje at Monzi Hills')}</figure></div></div></section>

<section class="sec" id="gallery"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Gallery</p><h2 style="margin-top:14px">The Monzi experience.</h2></div><p class="lead rv d1" style="max-width:34ch">Select any image to view it larger.</p></div>
<div class="gfilters" role="group" aria-label="Filter gallery"><button aria-pressed="true" data-g="all">All</button><button aria-pressed="false" data-g="weddings">Weddings</button><button aria-pressed="false" data-g="picnics">Picnics</button><button aria-pressed="false" data-g="estate">The estate</button></div>
<div class="gallery" data-gallery>%GALLERY%</div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Around the estate</p><h2 style="margin-top:14px">Stay, gather, <em>unwind.</em></h2></div><p class="lead rv d1" style="max-width:40ch">Spaces that make a day in the hills a stay. Ask us about availability when you book.</p></div>
<div class="soon"><div class="rv"><figure class="mask">{img('chalet','Concept of a Monzi Hills luxury chalet')}</figure><h4>On-site chalets</h4><p>Seven chalets for couples, wedding parties and guests, from US$80 per night.</p></div>
<div class="rv d1"><figure class="mask">{img('cave-bar','Concept of the Monzi Cave Rock Bar & Lounge')}</figure><h4>Cave Rock Bar &amp; Lounge</h4><p>Firelight, stone, music and great company.</p></div>
<div class="rv d2"><figure class="mask">{img('estate-aerial-day','Concept of the Monzi Hills estate from above')}</figure><h4>The hilltop estate</h4><p>A destination for celebrations, stays and retreats.</p></div></div></div></section>
""" + booking_info("Your escape awaits.") + foot()

weddings = head("Weddings & Proposals at Monzi Hills | Elopements, Intimate Weddings", "Celebrate love at Monzi Hills: elopement, intimate and signature wedding packages, and proposal experiences, about 40 minutes from Harare CBD.", "monzi-hills.html") + exp_hero('wedding-floral', 'Wedding reception styled by the Monzi Hills pool', 'Weddings &amp; Proposals', 'Celebrate love <em>at Monzi Hills.</em>', 'Beautiful celebrations, intimate weddings and unforgettable proposals, set against the rolling hills of Goromonzi.', 'weddings') + subnav('weddings.html') + f"""
<section class="sec"><div class="wrap intro"><div class="rv"><p class="eyebrow">Say I do above the valley</p><h2 style="margin-top:16px">Where love meets <em>breathtaking views.</em></h2></div><div class="rv d1"><p class="lead">From a private elopement for two to a styled celebration for sixty, every Monzi Hills wedding is coordinated by our team and shaped around you.</p></div></div></section>
<section class="sec" id="packages" style="padding-top:0"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Wedding packages</p><h2 style="margin-top:14px">Three ways to <em>celebrate.</em></h2></div></div><div class="pkgs" data-pkgs="weddings"></div></div><div class="wrap addon-wrap rv"><p class="eyebrow">Wedding add-ons</p><div class="addons" data-addons="weddings"></div></div></section>
<section class="sec" style="padding-top:0"><div class="mosaic wrap" data-gallery><figure class="m-a mask">{img('wedding-aisle','Wedding aisle beside the infinity pool')}</figure><figure class="m-b mask">{img('wedding-pool','Reception terrace with dance floor')}</figure><figure class="m-c mask">{img('pc-proposal','Monzi Hills proposal setup')}</figure><figure class="m-d mask">{img('garden-dining-circle','Garden dining circle at dusk')}</figure><figure class="m-e mask">{img('estate-aerial-chalets','The estate lit for an evening celebration')}</figure></div></section>
<section class="sec" id="proposals" style="background:var(--cream)"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Proposal experiences</p><h2 style="margin-top:14px">Some moments deserve <em>an extraordinary setting.</em></h2></div><p class="lead rv d1" style="max-width:38ch">Romantic décor, flowers, personal details and a breathtaking backdrop for your question. Tell us your plan and we'll handle the rest.</p></div><div class="pkgs" data-pkgs="proposals"></div></div><div class="wrap addon-wrap rv"><p class="eyebrow">Proposal add-ons</p><div class="addons" data-addons="proposals"></div></div></section>
""" + booking_info() + foot()

picnics = head("The Monzi Hills Picnic Collection | Luxury Picnics near Harare", "Luxury styled picnics at Monzi Hills, Goromonzi: Table for Two, Friends in the Hills, The Sunset Experience, The Bridal Edit, The Proposal Experience, The Girls' Day Out and The Birthday Edit.", "monzi-hills.html") + exp_hero('pc-hero', 'A styled Monzi Hills picnic set in the hills', 'The Monzi Hills Picnic Collection', 'Beautiful moments. <em>Thoughtfully curated.</em>', 'Escape the ordinary and discover the art of outdoor indulgence, just 40 minutes from Harare CBD.', 'picnics') + subnav('picnics.html') + f"""
<section class="sec"><div class="wrap intro"><div class="rv"><p class="eyebrow">Not just a picnic</p><h2 style="margin-top:16px">Come for the views. Stay for the moments. <em>Leave with memories.</em></h2></div>
<div class="rv d1"><p class="lead">Set against the rolling hills of Goromonzi, the Monzi Hills Picnic Collection brings together elegant styling, beautiful scenery, delicious food and unforgettable experiences.</p><p>Whether you're planning a romantic afternoon for two, celebrating a birthday, gathering your favourite people or creating a special moment with someone you love, we have a picnic experience designed around you.</p></div></div></section>
<section class="sec" id="packages" style="padding-top:0"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Our signature picnic experiences</p><h2 style="margin-top:14px">Discover your <em>picnic experience.</em></h2></div></div><div class="pkgs pics" data-pkgs="picnics" data-img="1"></div></div><div class="wrap addon-wrap rv"><p class="eyebrow">Picnic add-ons</p><div class="addons" data-addons="picnics"></div></div></section>
<section class="sec dark"><div class="wrap split" style="align-items:start"><div class="rv"><p class="eyebrow">More than a picnic</p><h2 style="margin-top:14px">It's an <em>experience.</em></h2><p class="lead" style="margin-top:18px">Depending on your package, your experience may include:</p></div>
<ul class="info-list rv d1">{''.join(f'<li>{x}</li>' for x in ['Beautifully styled picnic settings','Premium cushions, throws and comfortable seating','Elegant table décor and floral arrangements','Gourmet picnic baskets or shared dining','Welcome refreshments','Scenic photography spots','Personalised celebration details','Access to our hilltop surroundings'])}</ul></div>
<div class="wrap"><p class="rv" style="margin-top:34px;opacity:.75">Additional enhancements, such as cakes, florals and photography, can be arranged to make your experience even more memorable.</p></div></section>
<section class="sec"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Picnic gallery</p><h2 style="margin-top:14px">Styled in the hills.</h2></div></div><div class="gallery" data-gallery>%PICNIC_GALLERY%</div></div></section>
""" + booking_info("Your moment is waiting.") + foot()

camping = head("Bush Camping at Monzi Hills | Under the Stars near Harare", "Overnight bush camping at Monzi Hills: furnished tents, dinner and breakfast, camp lighting and stargazing, about 40 minutes from Harare CBD.", "monzi-hills.html") + exp_hero('camping-stars', 'The Milky Way over the bush at night', 'Monzi Bush Camping', 'Sleep under the stars. <em>Wake up to the hills.</em>', 'Comfortable tented escapes with outdoor dining, warm lighting and peaceful surroundings.', 'camping') + subnav('camping.html') + f"""
<section class="sec"><div class="wrap intro"><div class="rv"><p class="eyebrow">Under the stars</p><h2 style="margin-top:16px">The magic of outdoor living, <em>with comfort.</em></h2></div>
<div class="rv d1"><p class="lead">Experience the magic of outdoor living with the comfort of a beautifully prepared tented escape.</p><p>Camping is by private booking. Tent setup, bedding, dinner and breakfast are included according to your package. Check-in and check-out times are confirmed when you book.</p></div></div></section>
<section class="sec" id="packages" style="padding-top:0"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Camping packages</p><h2 style="margin-top:14px">Choose your <em>night in the hills.</em></h2></div></div><div class="pkgs four" data-pkgs="camping"></div></div></section>
""" + booking_info() + foot()

retreats = head("Day Retreats at Monzi Hills | Wellness & Nature Escapes near Harare", "Day retreats at Monzi Hills: nature walks, picnic lunches, relaxation sessions and private group escapes, about 40 minutes from Harare CBD.", "monzi-hills.html") + exp_hero('garden-path', 'Lantern-lit garden path through Monzi Hills', 'Monzi Day Retreats', 'Slow down. Reconnect. <em>Recharge.</em>', 'Nature, relaxation, good food and meaningful moments in a peaceful outdoor setting.', 'retreats') + subnav('day-retreats.html') + f"""
<section class="sec"><div class="wrap intro"><div class="rv"><p class="eyebrow">A day away</p><h2 style="margin-top:16px">Breathe deeply. <em>Reconnect.</em></h2></div>
<div class="rv d1"><p class="lead">Monzi Day Retreats are designed for people who need a little time away from busy schedules and everyday responsibilities.</p><p>Wellness sessions and guided activities are led by suitably qualified facilitators.</p></div></div></section>
<section class="sec" id="packages" style="padding-top:0"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Day retreat packages</p><h2 style="margin-top:14px">Find your <em>reset.</em></h2></div></div><div class="pkgs four" data-pkgs="retreats"></div></div></section>
""" + booking_info() + foot()


EV=[("Corporate gala dinners","Elegant dining, décor and entertainment"),("Product launches","Branded event spaces and hospitality"),("Networking events","Cocktails, canapés and conversation"),("Awards &amp; recognition","Staff appreciation and award ceremonies"),("End-of-year functions","Dining, entertainment and celebration"),("Business workshops","Private meeting and workshop setups"),("Company anniversaries","Curated corporate celebrations"),("Private corporate functions","Bespoke events for your organisation")]
UP=[("The Dining Experience","Gourmet buffet, plated meals, grazing tables and private chef dining."),("The Bar Experience","Mocktail station, juice bar, coffee station and beverage service."),("The Branding Experience","Company signage, branded welcome boards, banners and personalised gifts."),("The Entertainment Experience","Acoustic musicians, DJ, MC and interactive entertainment."),("The Relaxation Experience","Bean bags, outdoor lounges, picnic corners and scenic seating."),("The Memories Experience","Professional photography, video coverage and group portraits.")]
FMT=[("Half-day retreat","Meetings and refreshments"),("Full-day retreat","Meetings, lunch and activities"),("Full-day corporate event","Private venue and event coordination"),("Overnight retreat","Accommodation, dining and activities")]
corporate = head("Corporate Retreats & Events at Monzi Hills | Team Building near Harare", "Corporate retreats, team building, wellness days and company events at Monzi Hills, about 40 minutes from Harare CBD. Executive Escape, Team Reconnect, Monzi Reset, Monzi Social and overnight retreats.", "monzi-hills.html") + exp_hero('estate-aerial-day', 'The Monzi Hills estate from above', 'Corporate Retreats &amp; Events', 'Meet. Connect. <em>Reconnect.</em>', 'A different setting for a fresh perspective. Corporate retreats and exceptional events in the hills, about 40 minutes from Harare CBD.', 'corporate') + subnav('corporate.html') + f"""
<section class="sec"><div class="wrap intro"><div class="rv"><p class="eyebrow">A different setting</p><h2 style="margin-top:16px">More than a meeting. <em>An experience.</em></h2></div>
<div class="rv d1"><p class="lead">Step away from the everyday and discover a more inspiring way to meet, connect and celebrate.</p><p>Whether you're bringing your leadership team together for strategic planning, rewarding employees with a memorable day, hosting a corporate celebration or organising an intimate business gathering, Monzi Hills offers a refreshing alternative to conventional venues. Scenic outdoor dining, conversations beneath our signature tree and curated activities surrounded by nature.</p></div></div></section>
<section class="sec" id="packages" style="padding-top:0"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">The corporate collection</p><h2 style="margin-top:14px">Meet differently. <em>Leave inspired.</em></h2></div><p class="lead rv d1" style="max-width:38ch">Choose a ready-made experience or ask us to shape one around your team. Every package is quoted for your group size and needs.</p></div><div class="pkgs corp" data-pkgs="corporate"></div></div></section>
<section class="sec dark"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Corporate events</p><h2 style="margin-top:14px">Your event. <em>Our setting.</em></h2></div><p class="lead rv d1" style="max-width:38ch;color:rgba(251,248,242,.78)">Functions that are not retreats, hosted with the same care.</p></div>
<div class="ev-list rv">""" + "".join(f'<div><h4>{a}</h4><p>{b}</p></div>' for a,b in EV) + """</div></div></section>
<section class="sec"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">Tailor your experience</p><h2 style="margin-top:14px">Add what <em>your team</em> will love.</h2></div><p class="lead rv d1" style="max-width:36ch">Select upgrades to suit your budget. We include them in your proposal.</p></div>
<div class="upg rv">""" + "".join(f'<div><h4>{a}</h4><p>{b}</p></div>' for a,b in UP) + """</div>
<p class="eyebrow rv" style="margin-top:80px">Booking formats</p><div class="fmt rv">""" + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in FMT) + """</div></div></section>
<section class="sec" style="background:var(--cream)"><div class="wrap quote rv"><img class="mk" src="assets/logo/hills-mark.png" alt="Monzi Hills"><blockquote>Let's create your Monzi experience.</blockquote><p class="lead" style="max-width:52ch;margin:18px auto 0">Tell us about your organisation, preferred dates, number of guests and the experience you have in mind. We'll curate a proposal for your objectives and budget.</p><div style="margin-top:30px"><button type="button" class="btn solid" data-book="corporate">Request a proposal <span class="ar">→</span></button></div><p class="eyebrow" style="margin-top:26px">Private bookings · Bespoke packages · Day retreats · Overnight experiences</p></div></section>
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


<section class="sec" id="gifts"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">The Gift Set Collection</p><h2 style="margin-top:14px">Luxury botanical beauty <em>&amp; grooming gifts.</em></h2></div><p class="lead rv d1" style="max-width:36ch">Curated rituals in a signature Monzi Botanica box, ready to give or to keep.</p></div>
<div class="gifts" data-gifts></div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="rail-head"><div class="rv"><p class="eyebrow">In the spotlight</p><h2 style="margin-top:14px">From our <em>campaign.</em></h2></div><p class="lead rv d1" style="max-width:34ch">Select any image to view it larger.</p></div>
<div class="gallery posters" data-gallery><figure class="rv" data-g="bt"><img loading="lazy" src="assets/img/bt-poster-collection.webp" alt="Monzi Botanica collection campaign"></figure><figure class="rv" data-g="bt"><img loading="lazy" src="assets/img/bt-poster-root-revival.webp" alt="Root Revival Shampoo campaign"></figure><figure class="rv" data-g="bt"><img loading="lazy" src="assets/img/bt-poster-face-cream.webp" alt="Renewing Face Cream campaign"></figure><figure class="rv" data-g="bt"><img loading="lazy" src="assets/img/bt-poster-crown-elixir.webp" alt="Crown Elixir Hair Oil campaign"></figure><figure class="rv" data-g="bt"><img loading="lazy" src="assets/img/bt-poster-face-oil.webp" alt="Botanical Face Oil campaign"></figure><figure class="rv" data-g="bt"><img loading="lazy" src="assets/img/bt-poster-velvet-repair.webp" alt="Velvet Repair Hair Mask campaign"></figure><figure class="rv" data-g="bt"><img loading="lazy" src="assets/img/bt-poster-silk-veil.webp" alt="Silk Veil Conditioner campaign"></figure><figure class="rv" data-g="bt"><img loading="lazy" src="assets/img/bt-poster-range.webp" alt="The Monzi Botanica range"></figure></div></div></section>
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
<p class="lead" style="margin-top:22px">Tell us which Monzi brand you're enquiring about and we'll prepare your message for the team on WhatsApp. For Monzi Hills experiences, choose a package and we'll confirm availability.</p><div class="contact-cards"><div><b>WhatsApp bookings</b><a href="https://wa.me/263720030199" target="_blank" rel="noopener">+263 72 003 0199</a></div><div><b>Email</b><a href="mailto:experiences@monzihills.com">experiences@<wbr>monzihills.com</a></div><div><b>Find us</b><span>Goromonzi–Ruwa area, about 40 minutes from Harare CBD</span></div></div>
<figure class="mask" style="margin-top:40px;border-radius:6px;overflow:hidden;aspect-ratio:4/3">{img('sunset-deck','A private Monzi Hills deck at sunset')}</figure></div>
<form class="light-form rv d1" data-wa="Hello Monzi Collection," novalidate style="background:var(--cream);padding:clamp(22px,3vw,40px);border-radius:14px">
<span class="lbl">Which brand?</span><div class="chips" data-label="Brand" data-chips-required>{''.join(f'<label><input type="checkbox" value="{b}"><span>{b}</span></label>' for b in ['Monzi Hills','Monzi Botanica','Monzi Living','The Collection'])}</div><p class="err" style="font-size:12px;color:#A3452B;margin:-12px 0 12px"></p>
<div class="fld"><label for="k-name">Your name</label><input id="k-name" required data-label="Name" autocomplete="name" data-msg="Please add your name."><span class="err"></span></div>
<div class="f-row"><div class="fld"><label for="k-mail">Email</label><input id="k-mail" type="email" data-label="Email" autocomplete="email"></div><div class="fld"><label for="k-tel">Phone</label><input id="k-tel" type="tel" data-label="Phone" autocomplete="tel"></div></div>
<div class="fld"><label for="k-msg">Your message</label><textarea id="k-msg" required data-label="Message" data-msg="Please add a short message."></textarea><span class="err"></span></div>
<button class="btn solid" style="width:100%;justify-content:center">Continue on WhatsApp <span class="ar">→</span></button><p class="handoff" style="color:var(--muted)">This opens WhatsApp with your message filled in. Press send there to reach us.</p></form></div></section>
""" + foot()

import json as _json
_gpath = ROOT / "assets/img/gallery.json"
_gal = _json.loads(_gpath.read_text()) if _gpath.exists() else []
_base = [("estate-pool-dusk","The pool and terraces at dusk","estate"),("wedding-floral","Floral wedding arch by the pool","weddings"),("estate-aerial-day","Monzi Hills from above","estate"),("wedding-aisle","Wedding aisle at sunset","weddings"),("garden-dining-circle","Garden dining circle","estate"),("wedding-pool","Reception terrace","weddings"),("sunset-deck","Sunset deck","estate"),("garden-path","Garden path","estate")]
def _fig(f, alt, g): return f'<figure class="rv" data-g="{g}"><img loading="lazy" src="assets/img/{f}.webp" alt="{alt}"></figure>'
_pic = [(x["f"], x["alt"], "picnics") for x in _gal]
gallery_html = "".join(_fig(*x) for x in (_pic[:8] + _base))
picnic_gallery_html = "".join(_fig(*x) for x in _pic) or "".join(_fig(*x) for x in _base[:4])
hills = hills.replace("%GALLERY%", gallery_html)
picnics = picnics.replace("%PICNIC_GALLERY%", picnic_gallery_html)
pages = {"index.html": home, "monzi-hills.html": hills, "weddings.html": weddings, "picnics.html": picnics, "camping.html": camping, "day-retreats.html": retreats, "corporate.html": corporate, "monzi-botanica.html": bot, "monzi-living.html": living, "about.html": about, "contact.html": contact}
for name, html in pages.items():
    assert "\u2014" not in html, f"em dash in {name}"
    (ROOT / name).write_text(html, encoding="utf-8")
print("built", list(pages))
