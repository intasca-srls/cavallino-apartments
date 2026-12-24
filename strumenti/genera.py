# Genera le pagine statiche di sito/ (IT in radice, EN in sito/en/). Uso: python -E -P genera.py [SITE_URL]
import json, os, sys, html
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "sito")
SITE_URL = (sys.argv[1] if len(sys.argv) > 1 else "https://www.cavallinoapartments.it").rstrip("/")
META = json.load(open(os.path.join(ROOT, "strumenti", "img-meta.json")))
esc = html.escape
NAME = "Cavallino Apartments"
ADDR = "Via Bernardo Cavallino 115/D"
HOSP = "Cardarelli, Policlinico Federico II, Monaldi, CTO e Pascale"
HOSP_EN = "Cardarelli, Policlinico Federico II, Monaldi, CTO and Pascale"
CITY = "Napoli"
lang = "it"
PUB = {"blu": "bilocale", "verde": "trilocale"}
def T(it, en): return it if lang == "it" else en

ICONS = {
 "wifi":'<path d="M2 9a15 15 0 0120 0M5 12.5a10.5 10.5 0 0114 0M8.5 16a5.5 5.5 0 017 0"/><circle cx="12" cy="19.5" r=".8"/>',
 "ac":'<path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M9 3.5l3 2.5 3-2.5M9 20.5l3-2.5 3 2.5"/>',
 "tv":'<rect x="3" y="5" width="18" height="12" rx="2"/><path d="M8 21h8M12 17v4"/>',
 "hob":'<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="8.5" cy="9" r="2"/><circle cx="15.5" cy="9" r="2"/><circle cx="8.5" cy="15" r="2"/><circle cx="15.5" cy="15" r="2"/>',
 "oven":'<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 8h18"/><rect x="6.5" y="11" width="11" height="7" rx="1"/>',
 "micro":'<rect x="2.5" y="5" width="19" height="14" rx="2"/><rect x="5.5" y="8" width="9" height="8" rx="1"/><path d="M18 9v.01M18 12v.01M18 15v.01"/>',
 "kettle":'<path d="M6 21h10l1-11H5zM5 10c0-3 2-5 5.5-5S16 7 16 10M17 12h2.5a1.5 1.5 0 010 4H17"/>',
 "coffee":'<path d="M4 9h12v6a5 5 0 01-5 5H9a5 5 0 01-5-5zM16 10h2a2.5 2.5 0 010 5h-2M8 3v3M12 3v3"/>',
 "shower":'<path d="M6 21V6a3 3 0 013-3h1M8 8a5 4 0 0110 0zM10 12v1.5M13 12v1.5M16 12v1.5M11.5 16v1.5M14.5 16v1.5"/>',
 "drop":'<path d="M12 3s6 6.5 6 11a6 6 0 01-12 0c0-4.5 6-11 6-11z"/>',
 "towel":'<path d="M6 3v18M18 3v18M6 7h12M6 12h12M6 17h12"/>',
 "washer":'<rect x="4" y="2.5" width="16" height="19" rx="2"/><circle cx="12" cy="13.5" r="4.5"/><path d="M7.5 6h.01M10.5 6h3"/>',
 "desk":'<path d="M3 8h18M5 8v12M19 8v12M5 14h14"/>',
 "wardrobe":'<rect x="4" y="2.5" width="16" height="19" rx="1.5"/><path d="M12 2.5v19M9.5 12v2M14.5 12v2"/>',
 "luggage":'<rect x="6" y="7" width="12" height="13" rx="2"/><path d="M9 7V4h6v3M9.5 11v5M14.5 11v5"/>',
 "balcony":'<path d="M6 11V5h12v6M3 11h18M5 11v9M19 11v9M9 11v9M15 11v9M3 20h18"/>',
 "sofa":'<path d="M4 11V8a2 2 0 012-2h12a2 2 0 012 2v3M3 14a2 2 0 014 0v1h10v-1a2 2 0 014 0v4H3zM6 18v2M18 18v2"/>',
 "bottle":'<path d="M9 3h6v3H9zM8 6h8v15H8zM8 12h8"/>',
 "sink":'<path d="M3 11h18v3a5 5 0 01-5 5H8a5 5 0 01-5-5zM9 11V5a2 2 0 013-1M7 19l-1 2M17 19l1 2"/>',
 "pin":'<path d="M12 21s7-6 7-11a7 7 0 00-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "sun":'<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
 "home":'<path d="M3 11l9-8 9 8M5 10v10h14V10M10 20v-6h4v6"/>',
}
def sprite():
    s = "".join('<symbol id="i-%s" viewBox="0 0 24 24">%s</symbol>' % (k, v) for k, v in ICONS.items())
    return '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">%s</svg>' % s
def ico(k): return '<svg class="ico" aria-hidden="true" focusable="false"><use href="#i-%s"/></svg>' % k

def P(): return "" if lang == "it" else "../"
def img(key, alt, sizes="(min-width:760px) 33vw, 50vw", eager=False):
    m = META[key]["sizes"]; w, h = m["800"]
    a, b = key.split("/")
    base = "%simg/%s/%s" % (P(), a, b)
    big = m["1800"][0]
    ld = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return ('<img src="%s-800.webp" srcset="%s-800.webp 800w, %s-%d.webp %dw" sizes="%s" width="%d" height="%d" alt="%s" %s>'
            % (base, base, base, big, big, sizes, w, h, esc(alt), ld))
def href1800(key):
    a, b = key.split("/"); return "%simg/%s/%s-%d.webp" % (P(), a, b, META[key]["sizes"]["1800"][0])

APT = {
 "blu": {
  "slug": "bilocale", "nome": ("Il Bilocale", "The One-Bedroom"), "cin": "CIN_BILOCALE",
  "hero": "blu/hero", "card": "blu/hero",
  "tagline": ("Blu, beige e un tocco di senape. Un appartamento luminoso, con statue classiche alle pareti e un piccolo balcone.",
              "Blue, beige and a touch of mustard. A bright apartment with classical statues on the walls and a small balcony."),
  "intro": ("Una zona giorno aperta con cucina a vista, una camera matrimoniale e un piccolo balcone con tavolino. I toni sono quelli del mare e della sabbia, con dettagli senape e grandi immagini di statue classiche sulle pareti.",
            "An open living area with kitchen, a double bedroom and a small balcony with a bistro table. The tones are sea and sand, with mustard details and large images of classical statues on the walls."),
  "tags": [("Zona giorno con cucina","Living area with kitchen"),("Camera matrimoniale","Double bedroom"),("Balcone","Balcony")],
  "rooms": [
   ("soggiorno", ("Zona giorno","Living area"), ("Ambiente aperto con divano color petrolio, TV a parete e un tavolo rotondo con quattro sedie. Le pareti portano grandi immagini di statue classiche.","An open space with a teal sofa, wall-mounted TV and a round table with four chairs. The walls feature large images of classical statues."), 4),
   ("cucina", ("Cucina","Kitchen"), ("Cucina a vista con forno, piano a induzione, microonde, bollitore e macchina per il caffè a capsule.","Open kitchen with oven, induction hob, microwave, kettle and capsule coffee machine."), 3),
   ("camera", ("Camera da letto","Bedroom"), ("Camera matrimoniale con armadio, scrivania, portabagagli, TV e aria condizionata.","Double bedroom with wardrobe, desk, luggage rack, TV and air conditioning."), 5),
   ("bagno", ("Bagno","Bathroom"), ("Doccia a pioggia, bidet, termoarredo e prodotti di cortesia.","Rain shower, bidet, towel radiator and courtesy toiletries."), 4),
   ("balcone", ("Balcone","Balcony"), ("Dalla portafinestra del soggiorno si esce su un piccolo balcone con tavolino da bistrot.","A French window from the living room opens onto a small balcony with a bistro table."), 2),
   ("dettaglio", ("Dettagli","Details"), ("Colori, materiali e decori scelti con cura.","Colours, materials and decor chosen with care."), 3),
  ],
  "amen": [("wifi","Wi-Fi","Wi-Fi"),("ac","Aria condizionata in camera","Air conditioning in the bedroom"),
    ("tv","TV in soggiorno e in camera","TV in living room and bedroom"),("hob","Piano a induzione","Induction hob"),
    ("oven","Forno","Oven"),("micro","Forno a microonde","Microwave"),("kettle","Bollitore","Kettle"),
    ("coffee","Macchina caffè a capsule","Capsule coffee machine"),("shower","Doccia a pioggia","Rain shower"),
    ("drop","Bidet","Bidet"),("towel","Termoarredo","Towel radiator"),("bottle","Prodotti di cortesia","Courtesy toiletries"),
    ("wardrobe","Armadio","Wardrobe"),("desk","Scrivania","Desk"),("luggage","Portabagagli","Luggage rack"),
    ("balcony","Balcone con tavolino","Balcony with bistro table")],
 },
 "verde": {
  "slug": "trilocale", "nome": ("Il Trilocale","The Large Apartment"), "cin": "CIN_TRILOCALE",
  "hero": "verde/hero", "card": "verde/soggiorno-1",
  "tagline": ("Verde salvia, grigio e legno. Più spazio, due divani letto e un grande murale con archi e statua classica.",
              "Sage green, grey and wood. More space, two sofa beds and a large mural with arches and a classical statue."),
  "intro": ("Open space con cucina moderna e divano letto, una seconda stanza indipendente con un altro divano letto e una camera matrimoniale. Verde salvia, grigio e legno, con un grande murale di statua classica e archi.",
            "An open-plan living area with a modern kitchen and sofa bed, a separate second room with another sofa bed, and a double bedroom. Sage green, grey and wood, with a large mural of a classical statue and arches."),
  "tags": [("Open space con cucina","Open-plan kitchen"),("Due divani letto","Two sofa beds"),("Lavatrice e asciugatrice","Washer and dryer")],
  "rooms": [
   ("soggiorno", ("Zona giorno e cucina","Living area and kitchen"), ("Open space con cucina moderna scura (forno, piano a induzione, doppio lavello, microonde, macchina caffè a capsule), separé in listelli di legno e parete verde con TV.","Open plan with a modern dark kitchen (oven, induction hob, double sink, microwave, capsule coffee machine), a wooden slat divider and a green feature wall with TV."), 5),
   ("divano-letto", ("Divano letto","Sofa bed"), ("Il divano della zona giorno si apre in un letto matrimoniale.","The sofa in the living area opens into a double bed."), 1),
   ("seconda-stanza", ("Seconda stanza","Second room"), ("Una stanza separata con un altro divano letto matrimoniale.","A separate room with another double sofa bed."), 3),
   ("camera", ("Camera da letto","Bedroom"), ("Camera matrimoniale con panca imbottita, scrivania, TV, aria condizionata, armadio e cassettiera.","Double bedroom with upholstered bench, desk, TV, air conditioning, wardrobe and chest of drawers."), 4),
   ("bagno", ("Bagno","Bathroom"), ("Doccia walk-in e bidet.","Walk-in shower and bidet."), 3),
   ("lavanderia", ("Lavanderia","Laundry"), ("Lavatrice e asciugatrice.","Washing machine and dryer."), 1),
   ("dettaglio", ("Dettagli","Details"), ("Colori, materiali e decori scelti con cura.","Colours, materials and decor chosen with care."), 2),
  ],
  "amen": [("ac","Aria condizionata in camera","Air conditioning in the bedroom"),
    ("tv","TV in soggiorno e in camera","TV in living room and bedroom"),("hob","Piano a induzione","Induction hob"),
    ("oven","Forno","Oven"),("micro","Forno a microonde","Microwave"),("sink","Doppio lavello","Double sink"),
    ("coffee","Macchina caffè a capsule","Capsule coffee machine"),("sofa","Due divani letto matrimoniali","Two double sofa beds"),
    ("shower","Doccia walk-in","Walk-in shower"),("drop","Bidet","Bidet"),("washer","Lavatrice e asciugatrice","Washing machine and dryer"),
    ("wardrobe","Armadio e cassettiera","Wardrobe and chest of drawers"),("desk","Scrivania","Desk")],
 },
}
def aname(a): return T(*APT[a]["nome"])
def other_lang_href(name): return ("en/" + name) if lang == "it" else ("../" + name)

def head(name, title, desc, ogimg, jsonld=None):
    url_it = "%s/%s" % (SITE_URL, name); url_en = "%s/en/%s" % (SITE_URL, name)
    me = url_it if lang == "it" else url_en
    ld = ('<script type="application/ld+json">%s</script>' % json.dumps(jsonld, ensure_ascii=False)) if jsonld else ""
    return '''<!DOCTYPE html>
<html lang="%(lang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="theme-color" content="#1d4a73">
<link rel="canonical" href="%(me)s">
<link rel="alternate" hreflang="it" href="%(it)s">
<link rel="alternate" hreflang="en" href="%(en)s">
<link rel="alternate" hreflang="x-default" href="%(it)s">
<meta property="og:type" content="website">
<meta property="og:site_name" content="%(name)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(me)s">
<meta property="og:image" content="%(og)s">
<meta property="og:locale" content="%(loc)s">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="%(p)sfavicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="%(p)scss/style.css">
%(ld)s
</head>
<body>
<a class="skip" href="#main">%(skip)s</a>
''' % dict(lang=lang, title=esc(title), desc=esc(desc), me=me, it=url_it, en=url_en, name=NAME, og="%s/%s" % (SITE_URL, ogimg),
           loc="it_IT" if lang == "it" else "en_GB", p=P(), ld=ld, skip=T("Vai al contenuto", "Skip to content"))

def header(name):
    ix = "index.html"
    book = "#prenota" if name in ("index.html", "bilocale.html", "trilocale.html") else ix + "#prenota"
    items = [(ix + "#appartamenti", T("Appartamenti", "Apartments"), ""), (ix + "#zona", T("Zona", "Location"), ""),
             (ix + "#ospedali", T("Ospedali", "Hospitals"), ""), (ix + "#faq", "FAQ", ""), (book, T("Prenota", "Book"), " data-needs-booking")]
    lis = "".join('<li><a href="%s"%s>%s</a></li>' % (h, x, t) for h, t, x in items)
    ol = "en" if lang == "it" else "it"
    sw = '<a class="lang" href="%s" hreflang="%s" lang="%s">%s</a>' % (other_lang_href(name), ol, ol, ol.upper())
    return ('<header class="top"><div class="wrap nav">\n<a class="brand" href="%s" aria-label="%s">Cavallino<small>Apartments · Napoli</small></a>\n'
            '<button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">Menu</button>\n'
            '<ul id="menu">%s<li>%s</li></ul>\n</div></header>\n') % (ix, NAME, lis, sw)

def footer():
    return '''<footer><div class="wrap cols">
<div><h2>%(name)s</h2><address>%(addr)s<br>80131 %(city)s</address><p>Arenella (Rione Alto) · Vomero</p></div>
<div><h2>%(contact)s</h2>
<p data-if="PHONE" hidden><a data-cfg="PHONE" data-href="tel:{v}" href="#" hidden></a></p>
<p data-if="EMAIL" hidden><a data-cfg="EMAIL" data-href="mailto:{v}" href="#" hidden></a></p>
<p data-if="WHATSAPP" hidden><a data-cfg="WHATSAPP" data-nottext data-href="https://wa.me/{v}" href="#" rel="noopener" target="_blank" hidden>WhatsApp</a></p></div>
<div><h2>%(codes)s</h2>
<p data-cfg="CIN_BILOCALE" data-tpl="%(blu)s · CIN {v}" hidden></p>
<p data-cfg="CIN_TRILOCALE" data-tpl="%(verde)s · CIN {v}" hidden></p></div>
<div><h2>%(info)s</h2><p><a href="privacy.html">Privacy</a><br><a href="cookie.html">Cookie</a></p><p>© 2026 %(name)s</p></div>
</div></footer>
''' % dict(name=NAME, addr=ADDR, city=CITY, contact=T("Contatti", "Contact"), codes=T("Codici identificativi", "Registration codes"),
           blu=aname("blu"), verde=aname("verde"), info=T("Informazioni", "Information"))

def booking(apt=None):
    opts = "".join('<option value="%s"%s>%s</option>' % (PUB[a], " selected" if a == apt else "", aname(a)) for a in APT)
    return '''<section class="booking" id="prenota" hidden><div class="wrap">
<span class="eyebrow" style="color:#f1d796">%(book)s</span>
<h2>%(choose)s</h2>
<div class="bbox"><form novalidate>
<div class="bgrid">
<div class="full"><label for="b-alloggio">%(apt)s</label><select id="b-alloggio" name="alloggio">%(opts)s</select></div>
<div><label for="b-dal">%(cin)s</label><input type="date" id="b-dal" name="dal" required></div>
<div><label for="b-al">%(cout)s</label><input type="date" id="b-al" name="al" required></div>
<div class="full"><label for="b-ospiti">%(guests)s</label><input type="number" id="b-ospiti" name="ospiti" min="1" value="2" inputmode="numeric" required></div>
<div class="guestdata"><label for="b-nome">%(name)s</label><input id="b-nome" name="nome" autocomplete="name"></div>
<div class="guestdata"><label for="b-email">Email</label><input type="email" id="b-email" name="email" autocomplete="email"></div>
<div class="guestdata full"><label for="b-tel">%(phone)s</label><input type="tel" id="b-tel" name="telefono" autocomplete="tel"></div>
<div class="msgdata full"><label for="b-msg">%(msg)s</label><textarea id="b-msg" name="messaggio"></textarea></div>
</div>
<p class="bmsg" role="status" aria-live="polite" hidden></p>
<div class="bact">
<button class="btn" type="button" data-act="check">%(check)s</button>
<button class="btn" type="button" data-act="pay" hidden>%(pay)s</button>
<button class="btn dark" type="button" data-act="mail" hidden>%(mail)s</button>
<button class="btn sage" type="button" data-act="wa" hidden>%(wa)s</button>
</div>
<p class="note">%(note)s <a href="privacy.html">%(pn)s</a>.</p>
</form></div></div></section>
''' % dict(book=T("Prenota", "Book"), choose=T("Scegli le date", "Choose your dates"), apt=T("Appartamento", "Apartment"), opts=opts,
           cin=T("Arrivo", "Check-in"), cout=T("Partenza", "Check-out"), guests=T("Ospiti", "Guests"),
           name=T("Nome e cognome", "Full name"), phone=T("Telefono", "Phone"), msg=T("Messaggio (facoltativo)", "Message (optional)"),
           check=T("Verifica disponibilità", "Check availability"), pay=T("Prenota e paga", "Book and pay"),
           mail=T("Invia richiesta via email", "Send request by email"), wa=T("Scrivi su WhatsApp", "Message on WhatsApp"),
           note=T("I dati inseriti servono solo a rispondere alla tua richiesta. Vedi la", "The details you enter are used only to answer your request. See the"),
           pn=T("informativa privacy", "privacy notice"))

def page(name, title, desc, ogimg, body, jsonld=None):
    h = head(name, title, desc, ogimg, jsonld) + sprite() + header(name) + '<main id="main">\n' + body + '</main>\n' + footer()
    h += '<script src="%sjs/config.js"></script>\n<script src="%sjs/site.js"></script>\n<script src="%sjs/prenota.js"></script>\n</body>\n</html>\n' % (P(), P(), P())
    out = os.path.join(SITE, name) if lang == "it" else os.path.join(SITE, "en", name)
    open(out, "w", encoding="utf-8", newline="\n").write(h)

def lodging(name_, desc, image, path):
    return {"@context": "https://schema.org", "@type": "LodgingBusiness", "name": name_, "description": desc,
            "url": "%s/%s" % (SITE_URL, path), "image": "%s/%s" % (SITE_URL, image),
            "address": {"@type": "PostalAddress", "streetAddress": ADDR, "addressLocality": CITY,
                        "postalCode": "80131", "addressRegion": "NA", "addressCountry": "IT"}}

OSM = ('<iframe class="map" title="%s" loading="lazy" referrerpolicy="no-referrer" '
       'src="https://www.openstreetmap.org/export/embed.html?bbox=14.2235%%2C40.8560%%2C14.2330%%2C40.8645&amp;layer=mapnik"></iframe>')

HOSP_BOX_IT = '<div data-hosp hidden><div class="hosp-table"></div><p class="note">Tempi indicativi, calcolati dalla via; in auto traffico permettendo.</p></div>'
HOSP_BOX_EN = '<div data-hosp hidden><div class="hosp-table"></div><p class="note">Approximate times, calculated from the street; by car, traffic permitting.</p></div>'
def faq():
    HOSP_BOX = T(HOSP_BOX_IT, HOSP_BOX_EN)
    q = [
     (T("Come prenoto?", "How do I book?"),
      T("Scegli appartamento, date e numero di ospiti nel modulo di prenotazione. Se la prenotazione online non è ancora attiva, ci mandi una richiesta e ti rispondiamo noi.",
        "Choose the apartment, dates and number of guests in the booking form. If online booking is not active yet, send us a request and we will reply."), ""),
     (T("Che differenza c'è tra i due appartamenti?", "What is the difference between the two apartments?"),
      T("Il Bilocale ha una zona giorno con cucina, una camera matrimoniale e un balcone. Il Trilocale ha un open space con cucina e divano letto, una seconda stanza con un altro divano letto, una camera matrimoniale e la lavanderia.",
        "The One-Bedroom has a living area with kitchen, a double bedroom and a balcony. The Large Apartment has an open-plan kitchen and living area with a sofa bed, a second room with another sofa bed, a double bedroom and a laundry."), ""),
     (T("La cucina è attrezzata?", "Is the kitchen equipped?"),
      T("Sì, in entrambi gli appartamenti ci sono forno, piano a induzione, microonde e macchina per il caffè a capsule.",
        "Yes, both apartments have an oven, induction hob, microwave and capsule coffee machine."), ""),
     (T("C'è la lavatrice?", "Is there a washing machine?"),
      T("Il Trilocale ha lavatrice e asciugatrice.", "The Large Apartment has a washing machine and a dryer."), ""),
     (T("Quanti ospiti può ospitare ogni appartamento?", "How many guests does each apartment sleep?"),
      '<span data-cfg="MAX_GUESTS.bilocale" data-tpl="%s" hidden></span> <span data-cfg="MAX_GUESTS.trilocale" data-tpl="%s" hidden></span>'
      % (T("Il Bilocale: fino a {v} ospiti.", "The One-Bedroom: up to {v} guests."),
         T("Il Trilocale: fino a {v} ospiti.", "The Large Apartment: up to {v} guests.")), "MAX_GUESTS.bilocale|MAX_GUESTS.trilocale"),
     (T("Quali sono gli orari di arrivo e partenza?", "What are the check-in and check-out times?"),
      '<span data-cfg="CHECKIN" data-tpl="Check-in {v}." hidden></span> <span data-cfg="CHECKOUT" data-tpl="Check-out {v}." hidden></span>', "CHECKIN|CHECKOUT"),
     (T("Dove si trovano gli appartamenti?", "Where are the apartments?"),
      T("In %s, a Napoli, all'Arenella (Rione Alto), sulla collina del Vomero." % ADDR, "At %s, Naples, in Arenella (Rione Alto), on the Vomero hill." % ADDR), ""),
     (T("Sono adatti a chi lavora in ospedale?", "Are they suitable for people working at the hospital?"),
      T("Sì: ogni appartamento ha una camera da letto con scrivania, una cucina dove cucinare e il Wi-Fi nel Bilocale; il Trilocale ha anche lavatrice e asciugatrice.",
        "Yes: each apartment has a bedroom with a desk and a kitchen to cook in; the One-Bedroom has Wi-Fi, and the Large Apartment also has a washing machine and a dryer."), ""),
     (T("Quali ospedali ci sono in zona?", "Which hospitals are in the area?"),
      T("L'Arenella è un'area ospedaliera di Napoli: nella zona si trovano %s." % HOSP, "Arenella is a hospital district of Naples: the area includes %s." % HOSP_EN)
      + HOSP_BOX, ""),
     (T("Posso prenotare per più settimane?", "Can I book for several weeks?"),
      T("Gli appartamenti sono pensati per soggiorni brevi e medi.", "The apartments are meant for short and medium stays.")
      + ' <span data-if="EMAIL|WHATSAPP|PHONE|API_BASE" hidden>' + T("Scrivici le date che ti servono e ti rispondiamo.", "Tell us the dates you need and we will reply.") + '</span>'
      + ' <span data-cfg="MONTHLY_STAYS" hidden></span> <span data-cfg="LONG_STAY_DISCOUNT" hidden></span>', ""),
    ]
    out = ""
    for qq, aa, cond in q:
        d = (' data-if="%s" hidden' % cond) if cond else ""
        out += '<details%s><summary>%s</summary><p>%s</p></details>\n' % (d, qq, aa)
    return out

def build_index():
    cards = ""
    for a, d in APT.items():
        tags = "".join("<li>%s</li>" % T(*t) for t in d["tags"])
        alt = T("%s: interno", "%s: interior") % aname(a)
        cls = "dark" if a == "blu" else "sage"
        cards += '''<article class="card %s">
<a href="%s.html" tabindex="-1" aria-hidden="true">%s</a>
<div class="body"><h3>%s</h3><p class="meta">%s</p>
<ul class="tags">%s</ul>
<p class="meta" data-cfg="MAX_GUESTS.%s" data-tpl="%s" hidden></p>
<p class="meta" data-cfg="PRICES.%s" data-tpl="%s" hidden></p>
<a class="btn %s" href="%s.html">%s</a></div></article>
''' % (a, d["slug"], img(d["card"], alt, "(min-width:760px) 50vw, 100vw"), aname(a), T(*d["tagline"]), tags,
       PUB[a], T("Fino a {v} ospiti", "Up to {v} guests"), PUB[a], T("Da {v} € a notte", "From €{v} per night"),
       cls, d["slug"], T("Scopri l'appartamento", "See the apartment"))
    body = '''<section class="hero" style="padding:0">
<picture>%(hero)s</picture>
<div class="wrap"><span class="eyebrow" style="color:#f1d796">%(eb)s</span>
<h1>%(h1)s</h1>
<p>%(lead)s</p>
<p><a class="btn" href="#appartamenti">%(disc)s</a><a class="btn ghost" href="#prenota" data-needs-booking>%(book)s</a></p></div></section>
<section id="appartamenti"><div class="wrap"><span class="eyebrow">%(apts)s</span>
<h2>%(bv)s</h2>
<div class="cards">%(cards)s</div></div></section>
<section id="ospedali"><div class="wrap"><span class="eyebrow">%(he)s</span>
<h2>%(hh)s</h2><p style="max-width:62ch">%(hp)s</p>
<div class="grid3">
<div>%(hi1)s<h3>%(ht1)s</h3><p>%(hq1)s</p></div>
<div>%(hi2)s<h3>%(ht2)s</h3><p>%(hq2)s</p></div>
<div>%(hi3)s<h3>%(ht3)s</h3><p>%(hq3)s</p></div>
</div>
%(hosp)s
<p class="meta" data-cfg="FLEX_CHECKIN" hidden></p>
<p class="meta" data-cfg="LONG_STAY_DISCOUNT" hidden></p>
<p class="meta" data-cfg="RECEIPT_FOR_REIMBURSEMENT" hidden></p>
<p class="meta" data-cfg="MONTHLY_STAYS" hidden></p>
</div></section>
<section class="why"><div class="wrap"><span class="eyebrow">%(why)s</span>
<h2>%(why2)s</h2>
<div class="grid3">
<div>%(i1)s<h3>%(t1)s</h3><p>%(p1)s</p></div>
<div>%(i2)s<h3>%(t2)s</h3><p>%(p2)s</p></div>
<div>%(i3)s<h3>%(t3)s</h3><p>%(p3)s</p></div>
</div></div></section>
<section id="zona"><div class="wrap loc"><div><span class="eyebrow">%(where)s</span>
<h2>%(vom)s</h2>
<p>%(loc)s</p>
<address>%(addr)s<br>80131 %(city)s</address></div>
%(map)s</div></section>
%(booking)s
<section id="faq"><div class="wrap" style="max-width:820px"><span class="eyebrow">FAQ</span><h2>%(faqh)s</h2>
%(faq)s</div></section>
''' % dict(
        hero=img("verde/hero", T("Murale con statua classica e archi nel Trilocale", "Mural with a classical statue and arches in the Large Apartment"), "100vw", eager=True),
        eb=T("Arenella · Napoli", "Arenella · Naples"),
        h1=T("Vicino agli ospedali dell'Arenella, a Napoli", "Close to the hospitals of Arenella, Naples"),
        lead=T("Due appartamenti per soggiorni brevi e medi, per chi lavora in ospedale o ha un familiare ricoverato. Benvenuti anche i turisti.",
               "Two apartments for short and medium stays, for those who work at the hospital or have a relative in care. Tourists are welcome too."),
        disc=T("Scopri gli appartamenti", "Discover the apartments"), book=T("Prenota", "Book"),
        apts=T("Gli appartamenti", "The apartments"), bv=T("Bilocale o trilocale?", "Which one suits you?"), cards=cards,
        hosp=T(HOSP_BOX_IT, HOSP_BOX_EN),
        he=T("Vicino agli ospedali", "Near the hospitals"), hh=T("Per chi viene in ospedale", "If you are coming to the hospital"),
        hp=T("L'Arenella è un'area ospedaliera di Napoli: nella zona si trovano %s. Gli appartamenti sono pensati per chi ha bisogno di fermarsi qualche giorno o qualche settimana." % HOSP,
             "Arenella is a hospital district of Naples: the area includes %s. The apartments are meant for those who need to stay a few days or a few weeks." % HOSP_EN),
        hi1=ico("desk"), ht1=T("Medici e personale sanitario", "Doctors and healthcare staff"),
        hq1=T("Per turni, trasferte e rotazioni: una camera con scrivania, una cucina dove cucinare, Wi-Fi nel Bilocale, lavatrice e asciugatrice nel Trilocale.",
              "For shifts, assignments and rotations: a bedroom with a desk, a kitchen to cook in, Wi-Fi in the One-Bedroom, washing machine and dryer in the Large Apartment."),
        hi2=ico("home"), ht2=T("Familiari di pazienti", "Patients' families"),
        hq2=T("Una casa vera, al posto di una camera d'albergo, mentre un tuo caro è in ospedale: cucina e spazi per stare insieme. Il Bilocale ha una camera matrimoniale, il Trilocale in più due divani letto.",
              "A real home instead of a hotel room while a loved one is in hospital: a kitchen and room to be together. The One-Bedroom has a double bedroom; the Large Apartment adds two sofa beds."),
        hi3=ico("sun"), ht3=T("Turisti", "Tourists"),
        hq3=T("Se vieni a Napoli in vacanza, la collina è una base residenziale e ben collegata, con appartamenti curati e cucina attrezzata.",
              "If you are visiting Naples on holiday, the hill is a residential and well-connected base, with carefully styled apartments and a fitted kitchen."),
        why=T("Perché da noi", "Why stay with us"), why2=T("Pochi appartamenti, curati bene", "Few apartments, well looked after"),
        i1=ico("sun"), t1=T("Interni con carattere", "Interiors with character"),
        p1=T("Colori scelti con cura, legno e grandi immagini di statue classiche alle pareti: ogni appartamento ha il suo carattere.",
             "Carefully chosen colours, wood and large images of classical statues on the walls: each apartment has its own character."),
        i2=ico("home"), t2=T("Cucina attrezzata", "A proper kitchen"),
        p2=T("Forno, piano a induzione, microonde e macchina per il caffè a capsule in entrambi gli appartamenti.",
             "Oven, induction hob, microwave and capsule coffee machine in both apartments."),
        i3=ico("pin"), t3=T("Sulla collina", "On the hill"),
        p3=T("L'Arenella è un quartiere residenziale e ben collegato al resto della città.", "Arenella is a residential district, well connected to the rest of the city."),
        where=T("Dove siamo", "Where we are"), vom=T("Arenella e Vomero", "Arenella and Vomero"),
        loc=T("Siamo all'Arenella (Rione Alto), sulla collina del Vomero: una zona residenziale e ben collegata al resto della città, dove si trovano diversi ospedali (%s)." % HOSP,
              "We are in Arenella (Rione Alto), on the Vomero hill: a residential area, well connected to the rest of the city, home to several hospitals (%s)." % HOSP_EN),
        addr=ADDR, city=CITY, map=OSM % T("Mappa: Via Bernardo Cavallino, Napoli", "Map: Via Bernardo Cavallino, Naples"),
        booking=booking(), faqh=T("Domande frequenti", "Frequently asked questions"), faq=faq())
    d = T("Resta vicino agli ospedali dell'Arenella, a Napoli: due appartamenti per soggiorni brevi e medi, per personale sanitario, familiari di pazienti e turisti. Via Bernardo Cavallino 115/D.",
          "Stay close to the hospitals in the Arenella area of Naples: two apartments for short and medium stays, for healthcare staff, patients' families and tourists. Via Bernardo Cavallino 115/D.")
    page("index.html", T("Cavallino Apartments · Appartamenti vicino agli ospedali, Arenella, Napoli", "Cavallino Apartments · Apartments near the hospitals, Arenella, Naples"),
         d, "img/verde/hero-1800.webp", body, lodging(NAME, d, "img/verde/hero-1800.webp", "index.html" if lang == "it" else "en/index.html"))

def build_apt(a):
    d = APT[a]; nm = aname(a)
    rooms = ""
    for key, title, text, n in d["rooms"]:
        figs = ""
        for i in range(1, n + 1):
            k = "%s/%s-%d" % (a, key, i)
            alt = "%s – %s" % (T(*title), nm) + (" (%d/%d)" % (i, n) if n > 1 else "")
            figs += '<a href="%s" data-lightbox>%s</a>\n' % (href1800(k), img(k, alt))
        cls = "one" if n == 1 else ("two" if n in (2, 4) else "")
        rooms += '<div class="room" id="%s"><div class="room-head"><h3>%s</h3><p>%s</p></div><div class="gal %s">%s</div></div>\n' % (key, T(*title), T(*text), cls, figs)
    amen = "".join("<li>%s<span>%s</span></li>" % (ico(i), T(x, y)) for i, x, y in d["amen"])
    other = "verde" if a == "blu" else "blu"
    body = '''<section class="hero hero-apt %(a)s" style="padding:0">
<picture>%(hero)s</picture>
<div class="wrap"><span class="eyebrow" style="color:#f1d796">%(brand)s</span><h1>%(nm)s</h1><p>%(tag)s</p>
<p><a class="btn" href="#prenota" data-needs-booking>%(book)s</a><a class="btn ghost" href="#galleria">%(photos)s</a></p></div></section>
<section><div class="wrap" style="max-width:820px"><span class="eyebrow">%(theapt)s</span>
<h2>%(how)s</h2><p>%(intro)s</p>
<p class="meta" data-cfg="MAX_GUESTS.%(pa)s" data-tpl="%(mg)s" hidden></p>
<p class="meta" data-cfg="PRICES.%(pa)s" data-tpl="%(pr)s" hidden></p>
<p class="meta" data-cfg="%(cin)s" data-tpl="CIN {v}" hidden></p></div></section>
<section id="galleria" style="padding-top:0"><div class="wrap"><span class="eyebrow">%(gal)s</span><h2>%(rbr)s</h2>
%(rooms)s</div></section>
<section class="why"><div class="wrap"><span class="eyebrow">%(am)s</span><h2>%(find)s</h2>
<ul class="amen">%(amen)s</ul></div></section>
%(booking)s
<section><div class="wrap"><h2>%(oth)s</h2>
<p><a class="btn %(ocls)s" href="%(oslug)s.html">%(oname)s</a></p></div></section>
''' % dict(a=a, pa=PUB[a], hero=img(d["hero"], T("%s: interno", "%s: interior") % nm, "100vw", eager=True), brand=NAME, nm=nm, tag=T(*d["tagline"]),
           book=T("Prenota", "Book"), photos=T("Guarda le foto", "See the photos"), theapt=T("L'appartamento", "The apartment"),
           how=T("Come è fatto", "What it is like"), intro=T(*d["intro"]), mg=T("Fino a {v} ospiti.", "Up to {v} guests."),
           pr=T("Da {v} € a notte.", "From €{v} per night."), cin=d["cin"], gal=T("Galleria", "Gallery"), rbr=T("Stanza per stanza", "Room by room"),
           rooms=rooms, am=T("Dotazioni", "Amenities"), find=T("Cosa trovi", "What you will find"), amen=amen, booking=booking(a),
           oth=T("Vuoi vedere anche l'altro?", "Want to see the other one?"), ocls="sage" if other == "verde" else "dark",
           oslug=APT[other]["slug"], oname=aname(other))
    desc = T("%s all'Arenella, Napoli, vicino agli ospedali: " % nm, "%s in Arenella, Naples, close to the hospitals: " % nm) + T(*d["tagline"])
    path = (d["slug"] + ".html") if lang == "it" else "en/%s.html" % d["slug"]
    page(d["slug"] + ".html", "%s · %s · %s" % (nm, NAME, T("Arenella, Napoli", "Arenella, Naples")), desc, "img/%s/hero-1800.webp" % a, body,
         lodging("%s – %s" % (NAME, nm), desc, "img/%s/hero-1800.webp" % a, path))

def owner_block():
    return T('''<p data-if="OWNER_NAME" hidden>Titolare del trattamento: <strong data-cfg="OWNER_NAME" hidden></strong><span data-if="OWNER_ADDRESS" hidden>, <span data-cfg="OWNER_ADDRESS" hidden></span></span><span data-if="OWNER_VAT" hidden> · P.IVA/C.F. <span data-cfg="OWNER_VAT" hidden></span></span>.</p>
<p data-if="PRIVACY_EMAIL|EMAIL" hidden>Contatto per la privacy: <a data-cfg="PRIVACY_EMAIL|EMAIL" data-href="mailto:{v}" href="#" hidden></a>.</p>''',
'''<p data-if="OWNER_NAME" hidden>Data controller: <strong data-cfg="OWNER_NAME" hidden></strong><span data-if="OWNER_ADDRESS" hidden>, <span data-cfg="OWNER_ADDRESS" hidden></span></span><span data-if="OWNER_VAT" hidden> · VAT/Tax ID <span data-cfg="OWNER_VAT" hidden></span></span>.</p>
<p data-if="PRIVACY_EMAIL|EMAIL" hidden>Privacy contact: <a data-cfg="PRIVACY_EMAIL|EMAIL" data-href="mailto:{v}" href="#" hidden></a>.</p>''')

PRIV_IT = '''
<span class="eyebrow">Informativa</span><h1>Privacy</h1>
<p>Informativa sul trattamento dei dati personali ai sensi degli artt. 13 e 14 del Regolamento (UE) 2016/679 (GDPR) per gli utenti di questo sito.</p>
<h2>Titolare del trattamento</h2>
@OWNER@
<h2>Quali dati trattiamo e perché</h2>
<p><strong>Richieste di disponibilità e prenotazioni.</strong> Se ci scrivi tramite il modulo, trattiamo nome, email, telefono, date, numero di ospiti e il testo del messaggio per rispondere alla tua richiesta e, se confermi, gestire il soggiorno. Quando la prenotazione online non è attiva, il modulo si limita a preparare un messaggio di email o WhatsApp che invii tu dal tuo dispositivo: i dati non vengono salvati da questo sito.</p>
<p><strong>Prenotazione e pagamento online.</strong> Se la prenotazione online è attiva, i dati inseriti sono trasmessi al nostro sistema di gestione delle prenotazioni. Il pagamento avviene su una pagina del fornitore di pagamenti (Stripe), che tratta i dati della carta come titolare autonomo: noi non li vediamo né li conserviamo.</p>
<p><strong>Obblighi di legge.</strong> Per chi soggiorna, possiamo dover raccogliere e comunicare alle autorità i dati degli ospiti previsti per le strutture ricettive (ad esempio la comunicazione degli alloggiati alla Polizia di Stato) e conservare i documenti fiscali.</p>
<p><strong>Dati di navigazione.</strong> Il server che ospita il sito può registrare dati tecnici (come l'indirizzo IP) per sicurezza e funzionamento; non li usiamo per profilarti.</p>
<h2>Base giuridica</h2>
<p>Esecuzione di misure precontrattuali e del contratto di soggiorno (art. 6.1.b), adempimento di obblighi di legge (art. 6.1.c), legittimo interesse alla sicurezza del sito (art. 6.1.f).</p>
<h2>Conservazione</h2>
<p>Conserviamo i dati per il tempo necessario a gestire la richiesta o il soggiorno e, successivamente, per il tempo richiesto dagli obblighi di legge (in particolare fiscali). Le richieste senza seguito sono cancellate quando non servono più.</p>
<h2>A chi comunichiamo i dati</h2>
<p>Solo a fornitori che ci aiutano a erogare il servizio (hosting del sito, sistema di prenotazione, pagamenti, posta elettronica) e alle autorità quando la legge lo impone. Non vendiamo i dati e non facciamo pubblicità mirata.</p>
<h2>Mappa</h2>
<p>La pagina principale incorpora una mappa di OpenStreetMap. Caricandola, il fornitore della mappa può ricevere il tuo indirizzo IP e i dati tecnici del browser, secondo la <a href="https://wiki.osmfoundation.org/wiki/Privacy_Policy" rel="noopener">propria informativa</a>.</p>
<h2>I tuoi diritti</h2>
<p>Puoi chiedere accesso, rettifica, cancellazione, limitazione, portabilità e opporti al trattamento (artt. 15-22 GDPR) scrivendo al contatto indicato sopra. Hai inoltre il diritto di proporre reclamo al Garante per la protezione dei dati personali (<a href="https://www.garanteprivacy.it" rel="noopener">garanteprivacy.it</a>).</p>
<p><a href="cookie.html">Informativa sui cookie</a> · <a href="index.html">Torna alla home</a></p>
'''
PRIV_EN = '''
<span class="eyebrow">Notice</span><h1>Privacy</h1>
<p>Information on the processing of personal data under articles 13 and 14 of Regulation (EU) 2016/679 (GDPR) for users of this website. The Italian version is the reference text.</p>
<h2>Data controller</h2>
@OWNER@
<h2>What data we process and why</h2>
<p><strong>Availability requests and bookings.</strong> If you write to us through the form, we process your name, email, phone, dates, number of guests and message to reply to your request and, if you confirm, to manage your stay. When online booking is not active, the form only prepares an email or WhatsApp message that you send from your own device: this site does not store the data.</p>
<p><strong>Online booking and payment.</strong> When online booking is active, the details you enter are sent to our booking system. Payment takes place on a page of the payment provider (Stripe), which processes card data as an independent controller: we neither see nor keep it.</p>
<p><strong>Legal obligations.</strong> For guests, we may have to collect and report to the authorities the data required of accommodation providers (for example the guest registration with the State Police) and keep tax records.</p>
<p><strong>Browsing data.</strong> The server hosting the site may log technical data (such as the IP address) for security and operation; we do not use it to profile you.</p>
<h2>Legal basis</h2>
<p>Pre-contractual steps and performance of the stay contract (art. 6.1.b), legal obligations (art. 6.1.c), legitimate interest in site security (art. 6.1.f).</p>
<h2>Retention</h2>
<p>We keep data as long as needed to handle the request or the stay and then for the period required by law (notably tax rules). Requests with no follow-up are deleted when no longer needed.</p>
<h2>Who receives the data</h2>
<p>Only providers that help us deliver the service (site hosting, booking system, payments, email) and the authorities where the law requires it. We do not sell data and we do not run targeted advertising.</p>
<h2>Map</h2>
<p>The home page embeds an OpenStreetMap map. When it loads, the map provider may receive your IP address and browser technical data, under <a href="https://wiki.osmfoundation.org/wiki/Privacy_Policy" rel="noopener">its own privacy policy</a>.</p>
<h2>Your rights</h2>
<p>You may ask for access, rectification, erasure, restriction, portability and object to processing (articles 15-22 GDPR) by writing to the contact above. You may also lodge a complaint with the Italian Data Protection Authority (<a href="https://www.garanteprivacy.it" rel="noopener">garanteprivacy.it</a>).</p>
<p><a href="cookie.html">Cookie notice</a> · <a href="index.html">Back to home</a></p>
'''
COOK_IT = '''
<span class="eyebrow">Informativa</span><h1>Cookie</h1>
<p>Questo sito <strong>non utilizza cookie di profilazione né strumenti di analisi o tracciamento</strong>. Non è quindi necessario un banner per il consenso.</p>
<h2>Cookie tecnici</h2>
<p>Il sito non imposta cookie propri. Non usiamo font, script o pubblicità di terze parti.</p>
<h2>Mappa incorporata</h2>
<p>Nella home è incorporata una mappa di OpenStreetMap. Il fornitore della mappa riceve le richieste del tuo browser (incluso l'indirizzo IP) e gestisce eventuali dati tecnici secondo la <a href="https://wiki.osmfoundation.org/wiki/Privacy_Policy" rel="noopener">propria informativa</a>.</p>
<h2>Pagamenti</h2>
<p>Se la prenotazione online è attiva, il pagamento avviene su una pagina di Stripe, che può usare cookie propri necessari alla sicurezza del pagamento, secondo la propria informativa.</p>
<h2>Come gestire i cookie</h2>
<p>Puoi eliminare o bloccare i cookie dalle impostazioni del tuo browser.</p>
<p><a href="privacy.html">Informativa privacy</a> · <a href="index.html">Torna alla home</a></p>
'''
COOK_EN = '''
<span class="eyebrow">Notice</span><h1>Cookies</h1>
<p>This website <strong>does not use profiling cookies or analytics and tracking tools</strong>, so no consent banner is needed.</p>
<h2>Technical cookies</h2>
<p>The site does not set its own cookies. We do not use third-party fonts, scripts or advertising.</p>
<h2>Embedded map</h2>
<p>The home page embeds an OpenStreetMap map. The map provider receives your browser's requests (including the IP address) and handles any technical data under <a href="https://wiki.osmfoundation.org/wiki/Privacy_Policy" rel="noopener">its own privacy policy</a>.</p>
<h2>Payments</h2>
<p>When online booking is active, payment takes place on a Stripe page, which may use its own cookies needed for payment security, under its own policy.</p>
<h2>Managing cookies</h2>
<p>You can delete or block cookies in your browser settings.</p>
<p><a href="privacy.html">Privacy notice</a> · <a href="index.html">Back to home</a></p>
'''
def build_privacy():
    body = '<div class="wrap legal">' + T(PRIV_IT, PRIV_EN).replace("@OWNER@", owner_block()) + '</div>'
    page("privacy.html", "Privacy · Cavallino Apartments", T("Informativa privacy di Cavallino Apartments.", "Privacy notice of Cavallino Apartments."), "img/verde/hero-1800.webp", body)
def build_cookie():
    body = '<div class="wrap legal">' + T(COOK_IT, COOK_EN) + '</div>'
    page("cookie.html", "Cookie · Cavallino Apartments", T("Informativa sui cookie di Cavallino Apartments.", "Cookie notice of Cavallino Apartments."), "img/verde/hero-1800.webp", body)

os.makedirs(os.path.join(SITE, "en"), exist_ok=True)
for lang in ("it", "en"):
    build_index(); build_apt("blu"); build_apt("verde"); build_privacy(); build_cookie()

names = ["index.html", "bilocale.html", "trilocale.html", "privacy.html", "cookie.html"]
urls = ""
for n in names:
    for pre in ("", "en/"):
        urls += ('<url><loc>%s/%s%s</loc><xhtml:link rel="alternate" hreflang="it" href="%s/%s"/><xhtml:link rel="alternate" hreflang="en" href="%s/en/%s"/></url>\n'
                 % (SITE_URL, pre, n, SITE_URL, n, SITE_URL, n))
open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n')
open(os.path.join(SITE, "robots.txt"), "w").write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE_URL)
open(os.path.join(SITE, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1d4a73"/><text x="32" y="43" font-family="Georgia,serif" font-size="34" text-anchor="middle" fill="#f6efe3">C</text></svg>')
print("ok", SITE_URL)
