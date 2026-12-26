# Genera le pagine statiche di sito/ (IT in radice, EN in sito/en/).
# Uso: python -E -P genera.py [SITE_URL]     Variabile d'ambiente PREVIEW=0 per la messa in produzione.
import json, os, sys, html
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "sito")
# --- Impostazioni di pubblicazione -------------------------------------------------------
# PREVIEW=True: noindex su ogni pagina, robots.txt chiuso, niente sitemap. Per la produzione: PREVIEW=0 e SITE_URL definitivo.
PREVIEW = os.environ.get("PREVIEW", "1") != "0"
SITE_URL = (sys.argv[1] if len(sys.argv) > 1 else "https://intasca-srls.github.io/cavallino-apartments").rstrip("/")
# -------------------------------------------------------------------------------------------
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
 "van":'<path d="M3 17V8a2 2 0 0 1 2-2h10l5 5v6h-2M3 17h2M9 17h6M15 6v5h5"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
 "metro":'<circle cx="12" cy="12" r="9"/><path d="M7.5 16V8l4.5 5 4.5-5v8"/>',
 "bus":'<rect x="4" y="3" width="16" height="15" rx="2.5"/><path d="M4 10h16M7 18v3M17 18v3M8 6h8"/><circle cx="8" cy="14" r=".8"/><circle cx="16" cy="14" r=".8"/>',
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
 "bed":'<path d="M3 6v13M3 16h18v3M21 16v-3a3 3 0 00-3-3h-7v6"/><circle cx="7" cy="12" r="1.8"/>',
 "clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "calendar":'<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
 "doc":'<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h6"/>',
 "cross":'<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M12 7v10M7 12h10"/>',
 "walk":'<circle cx="13" cy="4.5" r="1.8"/><path d="M12 8l-2.5 4 3 2.5-1.5 6M12 8l3 3 3 .5M9.5 12L7 14"/>',
 "car":'<path d="M4 16v-4l2-5h12l2 5v4zM4 16v2M20 16v2M4 12h16"/><circle cx="8" cy="14.5" r=".6"/><circle cx="16" cy="14.5" r=".6"/>',
 "check":'<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "arrow":'<path d="M5 12h14M13 6l6 6-6 6"/>',
 "menu":'<path d="M4 7h16M4 12h16M4 17h16"/>',
 "close":'<path d="M6 6l12 12M18 6L6 18"/>',
 "grid":'<rect x="3.5" y="3.5" width="7" height="7" rx="1"/><rect x="13.5" y="3.5" width="7" height="7" rx="1"/><rect x="3.5" y="13.5" width="7" height="7" rx="1"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>',
 "chev-l":'<path d="M15 5l-7 7 7 7"/>',
 "chev-r":'<path d="M9 5l7 7-7 7"/>',
}
def sprite():
    s = "".join('<symbol id="i-%s" viewBox="0 0 24 24">%s</symbol>' % (k, v) for k, v in ICONS.items())
    return '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">%s</svg>' % s
def ico(k, cls=""): return '<svg class="ico%s" aria-hidden="true" focusable="false"><use href="#i-%s"/></svg>' % ((" " + cls) if cls else "", k)

def P(): return "" if lang == "it" else "../"

# Testi alternativi specifici per foto (IT, EN), scritti guardando le miniature.
ALTS = {
 "blu/hero": ("Zona giorno del Bilocale: tavolo rotondo con sedie nere, vaso di rose blu, murale con statua e cucina a vista", "Living area of the One-Bedroom: round table with black chairs, a vase of blue roses, a statue mural and the open kitchen"),
 "blu/soggiorno-1": ("Tavolo rotondo bianco con sedie nere e vaso di rose blu davanti al murale con statua", "Round white table with black chairs and a vase of blue roses in front of the statue mural"),
 "blu/soggiorno-2": ("Zona pranzo e cucina a vista, con il murale di statua sulla parete", "Dining area and open kitchen with the statue mural on the wall"),
 "blu/soggiorno-3": ("TV a parete su listelli di legno e divano color petrolio", "Wall-mounted TV on wooden slats with the teal sofa"),
 "blu/soggiorno-4": ("Divano color petrolio e portafinestra del soggiorno", "Teal sofa and the living room French window"),
 "blu/cucina-1": ("Cucina beige con piano a induzione e una pianta", "Beige kitchen units with an induction hob and a plant"),
 "blu/cucina-2": ("Cucina beige con piano a induzione, da un altro angolo", "Beige kitchen with induction hob, from another angle"),
 "blu/cucina-3": ("Bollitore, macchina per il caffè a capsule e barattoli di caffè e zucchero", "Kettle, capsule coffee machine and jars of coffee and sugar"),
 "blu/camera-1": ("Letto matrimoniale con cuscini blu e senape", "Double bed with blue and mustard cushions"),
 "blu/camera-2": ("Camera matrimoniale con cuscini blu e senape", "Double bedroom with blue and mustard cushions"),
 "blu/camera-3": ("Camera con TV a parete, specchio rotondo, scrivania, portabagagli e pouf senape", "Bedroom with wall-mounted TV, round mirror, desk, luggage rack and mustard pouf"),
 "blu/camera-4": ("Camera con armadio, TV, aria condizionata e porta aperta", "Bedroom with wardrobe, TV, air conditioner and an open door"),
 "blu/camera-5": ("Scrivania con portabagagli e pouf senape", "Desk with luggage rack and mustard pouf"),
 "blu/bagno-1": ("Lavabo con specchio rotondo e parete effetto marmo blu", "Washbasin with round mirror and blue marble-effect wall"),
 "blu/bagno-2": ("Doccia a pioggia con piastrelle effetto marmo blu", "Rain shower with blue marble-effect tiles"),
 "blu/bagno-3": ("Termoarredo, WC e bidet", "Towel radiator, toilet and bidet"),
 "blu/bagno-4": ("Box doccia in vetro", "Glass shower enclosure"),
 "blu/balcone-1": ("Balcone con tavolino da bistrot e una pianta", "Balcony with a bistro table and a plant"),
 "blu/balcone-2": ("Tavolino da bistrot con pianta sul balcone", "Bistro table with a plant on the balcony"),
 "blu/dettaglio-1": ("Consolle in legno con vassoio e diffusore", "Wooden console with a tray and a diffuser"),
 "blu/dettaglio-2": ("Tavolo rotondo con fiori davanti al murale con statua", "Round table with flowers in front of the statue mural"),
 "blu/dettaglio-3": ("Forno a microonde", "Microwave oven"),
 "verde/hero": ("Murale con statua classica e archi; a sinistra l'angolo del letto", "Mural with a classical statue and arches; the bed corner on the left"),
 "verde/hero-crop": ("Murale con statua classica e archi nel Trilocale", "Mural with a classical statue and arches in the Large Apartment"),
 "verde/soggiorno-1": ("Cucina scura con separé in listelli di legno", "Dark kitchen with a wood-slat divider"),
 "verde/soggiorno-2": ("Cucina scura con doppio lavello", "Dark kitchen with a double sink"),
 "verde/soggiorno-3": ("Cucina con forno a microonde e piano di lavoro", "Kitchen with microwave and worktop"),
 "verde/soggiorno-4": ("Parete verde con TV e consolle", "Green feature wall with TV and console"),
 "verde/soggiorno-5": ("Parete verde e separé in listelli di legno", "Green wall and wood-slat divider"),
 "verde/divano-letto-1": ("Divano letto aperto nella zona giorno", "Sofa bed opened out in the living area"),
 "verde/seconda-stanza-1": ("Divano beige con cuscini nella seconda stanza", "Beige sofa with cushions in the second room"),
 "verde/seconda-stanza-2": ("Seconda stanza con finestra e divano", "Second room with a window and a sofa"),
 "verde/seconda-stanza-3": ("Divano letto aperto nella seconda stanza", "Sofa bed opened out in the second room"),
 "verde/camera-1": ("Letto matrimoniale con panca imbottita grigia e poltrona intrecciata color oliva", "Double bed with a grey upholstered bench and an olive woven armchair"),
 "verde/camera-2": ("Letto matrimoniale con cuscini senape", "Double bed with mustard cushions"),
 "verde/camera-3": ("Letto, cassettiera e armadio", "Bed, chest of drawers and wardrobe"),
 "verde/camera-4": ("Camera con TV a parete, specchio rotondo, scrivania e sedia intrecciata con portabagagli", "Bedroom with wall-mounted TV, round mirror, desk and woven chair with a luggage rack"),
 "verde/bagno-1": ("Lavabo su mensola in legno con specchio rotondo", "Washbasin on a wooden shelf with round mirror"),
 "verde/bagno-2": ("Termoarredo, lavabo e bidet", "Towel radiator, basin and bidet"),
 "verde/bagno-3": ("Termoarredo e doccia in vetro", "Towel radiator and glass shower"),
 "verde/lavanderia-1": ("Lavatrice e asciugatrice in colonna, nel corridoio", "Washer and dryer stacked in the corridor"),
 "verde/dettaglio-1": ("Vaso giallo con magnolie su una parete verde", "Yellow vase with magnolias on a green wall"),
 "verde/dettaglio-2": ("Macchina per il caffè a capsule", "Capsule coffee machine"),
}
def alt(key): return T(*ALTS[key])

def img(key, alt_, sizes="(min-width:760px) 33vw, 50vw", eager=False, extra=""):
    m = META[key]["sizes"]; w, h = m["800"]
    a, b = key.split("/")
    base = "%simg/%s/%s" % (P(), a, b)
    big = m["1800"][0]
    ld = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return ('<img src="%s-800.webp" srcset="%s-800.webp 800w, %s-%d.webp %dw" sizes="%s" width="%d" height="%d" alt="%s" %s%s>'
            % (base, base, base, big, big, sizes, w, h, esc(alt_), ld, (" " + extra) if extra else ""))
def href1800(key):
    a, b = key.split("/"); return "%simg/%s/%s-%d.webp" % (P(), a, b, META[key]["sizes"]["1800"][0])
def preload(key, sizes="100vw"):
    a, b = key.split("/"); m = META[key]["sizes"]; base = "%simg/%s/%s" % (P(), a, b)
    return ('<link rel="preload" as="image" href="%s-800.webp" imagesrcset="%s-800.webp 800w, %s-%d.webp %dw" imagesizes="%s" fetchpriority="high">'
            % (base, base, base, m["1800"][0], m["1800"][0], sizes))

APT = {
 "blu": {
  "slug": "bilocale", "nome": ("Il Bilocale", "The One-Bedroom"), "cin": "CIN_BILOCALE",
  "hero": "blu/hero", "card": "blu/hero", "og": "img/og-bilocale.jpg",
  "mosaic": ["blu/soggiorno-3", "blu/camera-1", "blu/cucina-1", "blu/bagno-2", "blu/balcone-1"],
  "tagline": ("Blu, beige e un tocco di senape. Un appartamento luminoso, con statue classiche alle pareti e due balconi: uno grande in soggiorno, uno piccolo in camera.",
              "Blue, beige and a touch of mustard. A bright apartment with classical statues on the walls and two balconies: a large one off the living room, a small one off the bedroom."),
  "intro": ("Un appartamento moderno e curato nei dettagli, dove il design contemporaneo incontra l'arte classica napoletana.</p><p class=\"prose\">Appena entri trovi un ampio ambiente open space, luminoso e accogliente: da un lato un comodo divano color petrolio con TV a parete, perfetto per rilassarsi, dall'altro la zona pranzo con tavolo rotondo bianco e quattro sedie nere di design, con al centro un vaso di rose blu che dà un tocco di colore.</p><p class=\"prose\">La cucina è a vista, moderna e completamente attrezzata, con mobili chiari e piano in legno.</p><p class=\"prose\">Quello che rende speciale l'appartamento sono le pareti: grandi murales con immagini di statue classiche in bianco e nero, che creano un'atmosfera elegante e unica, quasi da galleria d'arte.",
            "A modern apartment with carefully chosen details, where contemporary design meets classical Neapolitan art.</p><p class=\"prose\">As you walk in you find a large, bright and welcoming open space: on one side a comfortable teal sofa with a wall-mounted TV, perfect for relaxing; on the other the dining area, with a round white table, four black designer chairs and a vase of blue roses in the centre for a touch of colour.</p><p class=\"prose\">The kitchen is open-plan, modern and fully equipped, with light units and a wooden worktop.</p><p class=\"prose\">What makes the apartment special is its walls: large murals of classical statues in black and white, creating an elegant, one-of-a-kind atmosphere, almost like an art gallery."),
  "work": ("Camera matrimoniale con scrivania, Wi-Fi, una cucina dove prepararti i pasti, lavatrice e asciugatrice: tutto quello che serve per qualche notte o per qualche settimana.",
           "A double bedroom with a desk, Wi-Fi, a kitchen to prepare your own meals, and a washer and dryer: everything you need for a few nights or a few weeks."),
  "facts": [("bed","Camera matrimoniale","Double bedroom"),("hob","Cucina a vista","Open kitchen"),("shower","Bagno con doccia","Bathroom with shower"),
            ("ac","Aria condizionata","Air conditioning"),("balcony","Due balconi","Two balconies"),("wifi","Wi-Fi","Wi-Fi"),("washer","Lavatrice e asciugatrice","Washer and dryer")],
  "rooms": [
   ("soggiorno", ("Zona giorno","Living area"), ("Ambiente aperto con divano color petrolio, TV a parete e un tavolo rotondo con quattro sedie. Le pareti portano grandi immagini di statue classiche.","An open space with a teal sofa, wall-mounted TV and a round table with four chairs. The walls feature large images of classical statues."), 4),
   ("cucina", ("Cucina","Kitchen"), ("Cucina a vista con forno, piano a induzione, microonde, bollitore e macchina per il caffè a capsule.","Open kitchen with oven, induction hob, microwave, kettle and capsule coffee machine."), 3),
   ("camera", ("Camera da letto","Bedroom"), ("Camera matrimoniale con armadio, scrivania, portabagagli, TV e aria condizionata.","Double bedroom with wardrobe, desk, luggage rack, TV and air conditioning."), 5),
   ("bagno", ("Bagno","Bathroom"), ("Doccia a pioggia, bidet, termoarredo e prodotti di cortesia.","Rain shower, bidet, towel radiator and courtesy toiletries."), 4),
   ("balcone", ("Due balconi","Two balconies"), ("Un balcone grande in soggiorno e uno piccolo in camera da letto, con un tavolino da bistrot per stare all'aperto.","A large balcony off the living room and a small one off the bedroom, with a bistro table for sitting outside."), 2),
   ("dettaglio", ("Dettagli","Details"), ("Particolari dell'arredo.","Furnishing details."), 3),
  ],
  "amen": [
   ("sleep", "bed","Camera matrimoniale","Double bedroom"), ("sleep","wardrobe","Armadio","Wardrobe"), ("sleep","luggage","Portabagagli","Luggage rack"),
   ("kitchen","hob","Piano a induzione","Induction hob"), ("kitchen","oven","Forno","Oven"), ("kitchen","micro","Forno a microonde","Microwave"),
   ("kitchen","kettle","Bollitore","Kettle"), ("kitchen","coffee","Macchina caffè a capsule","Capsule coffee machine"),
   ("bath","shower","Doccia a pioggia","Rain shower"), ("bath","drop","Bidet","Bidet"), ("bath","towel","Termoarredo","Towel radiator"), ("bath","bottle","Prodotti di cortesia","Courtesy toiletries"),
   ("comfort","ac","Aria condizionata in camera","Air conditioning in the bedroom"), ("comfort","tv","TV in soggiorno e in camera","TV in living room and bedroom"),
   ("comfort","sofa","Divano","Sofa"), ("comfort","balcony","Due balconi, con tavolino da bistrot","Two balconies, with a bistro table"), ("comfort","washer","Lavatrice e asciugatrice","Washing machine and dryer"),
   ("work","desk","Scrivania","Desk"), ("work","wifi","Wi-Fi","Wi-Fi")],
 },
 "verde": {
  "slug": "trilocale", "nome": ("Il Trilocale","The Large Apartment"), "cin": "CIN_TRILOCALE",
  "hero": "verde/hero-crop", "card": "verde/soggiorno-1", "og": "img/og-trilocale.jpg",
  "mosaic": ["verde/soggiorno-1", "verde/soggiorno-4", "verde/camera-1", "verde/seconda-stanza-2", "verde/bagno-3"],
  "tagline": ("Verde salvia, grigio e legno. Più spazio, due divani letto e un grande murale con archi e statua classica.",
              "Sage green, grey and wood. More space, two sofa beds and a large mural with arches and a classical statue."),
  "intro": ("Open space con cucina moderna e divano letto, una seconda stanza indipendente con un altro divano letto e una camera matrimoniale. Verde salvia, grigio e legno, con un grande murale di statua classica e archi.",
            "An open-plan living area with a modern kitchen and sofa bed, a separate second room with another sofa bed, and a double bedroom. Sage green, grey and wood, with a large mural of a classical statue and arches."),
  "work": ("Camera matrimoniale con scrivania, due divani letto, una cucina dove prepararsi i pasti, lavatrice e asciugatrice: spazio per una famiglia o un piccolo gruppo, anche per soggiorni lunghi.",
           "A double bedroom with a desk, two sofa beds, a kitchen to prepare your own meals, and a washer and dryer: room for a family or a small group, even for long stays."),
  "facts": [("bed","Camera matrimoniale","Double bedroom"),("sofa","Due divani letto","Two sofa beds"),("hob","Cucina open space","Open-plan kitchen"),
            ("shower","Bagno con doccia","Bathroom with shower"),("washer","Lavatrice e asciugatrice","Washer and dryer"),("ac","Aria condizionata","Air conditioning"),("wifi","Wi-Fi","Wi-Fi")],
  "rooms": [
   ("soggiorno", ("Zona giorno e cucina","Living area and kitchen"), ("Open space con cucina moderna scura (forno, piano a induzione, doppio lavello, microonde, macchina caffè a capsule), separé in listelli di legno e parete verde con TV.","Open plan with a modern dark kitchen (oven, induction hob, double sink, microwave, capsule coffee machine), a wooden slat divider and a green feature wall with TV."), 5),
   ("divano-letto", ("Divano letto","Sofa bed"), ("Il divano della zona giorno si apre in un letto matrimoniale.","The sofa in the living area opens into a double bed."), 1),
   ("seconda-stanza", ("Seconda stanza","Second room"), ("Una stanza separata con un altro divano letto matrimoniale.","A separate room with another double sofa bed."), 3),
   ("camera", ("Camera da letto","Bedroom"), ("Camera matrimoniale con panca imbottita, scrivania, TV, aria condizionata, armadio e cassettiera.","Double bedroom with upholstered bench, desk, TV, air conditioning, wardrobe and chest of drawers."), 4),
   ("bagno", ("Bagno","Bathroom"), ("Doccia walk-in, bidet e termoarredo.","Walk-in shower, bidet and towel radiator."), 3),
   ("lavanderia", ("Lavanderia","Laundry"), ("Lavatrice e asciugatrice.","Washing machine and dryer."), 1),
   ("dettaglio", ("Dettagli","Details"), ("Particolari dell'arredo.","Furnishing details."), 2),
  ],
  "amen": [
   ("sleep","bed","Camera matrimoniale","Double bedroom"), ("sleep","sofa","Due divani letto matrimoniali","Two double sofa beds"), ("sleep","wardrobe","Armadio e cassettiera","Wardrobe and chest of drawers"),
   ("kitchen","hob","Piano a induzione","Induction hob"), ("kitchen","oven","Forno","Oven"), ("kitchen","micro","Forno a microonde","Microwave"),
   ("kitchen","sink","Doppio lavello","Double sink"), ("kitchen","coffee","Macchina caffè a capsule","Capsule coffee machine"),
   ("bath","shower","Doccia walk-in","Walk-in shower"), ("bath","drop","Bidet","Bidet"), ("bath","towel","Termoarredo","Towel radiator"),
   ("comfort","ac","Aria condizionata in camera","Air conditioning in the bedroom"), ("comfort","tv","TV in soggiorno e in camera","TV in living room and bedroom"),
   ("comfort","washer","Lavatrice e asciugatrice","Washing machine and dryer"),
   ("work","desk","Scrivania","Desk"), ("work","wifi","Wi-Fi","Wi-Fi")],
 },
}
GROUPS = [("sleep", "Dormire", "Sleeping"), ("kitchen", "Cucina", "Kitchen"), ("bath", "Bagno", "Bathroom"), ("comfort", "Comfort", "Comfort"), ("work", "Lavoro", "Work")]
def aname(a): return T(*APT[a]["nome"])
def other_lang_href(name): return ("en/" + name) if lang == "it" else ("../" + name)

def head(name, title, desc, ogimg, jsonld=None, hero=None, nolang=False):
    url_it = "%s/%s" % (SITE_URL, name); url_en = "%s/en/%s" % (SITE_URL, name)
    me = url_it if lang == "it" else url_en
    ld = ('<script type="application/ld+json">%s</script>' % json.dumps(jsonld, ensure_ascii=False)) if jsonld else ""
    robots = '<meta name="robots" content="noindex, nofollow">\n' if (PREVIEW or nolang) else ""
    alt_links = "" if nolang else ('<link rel="canonical" href="%s">\n<link rel="alternate" hreflang="it" href="%s">\n<link rel="alternate" hreflang="en" href="%s">\n<link rel="alternate" hreflang="x-default" href="%s">\n' % (me, url_it, url_en, url_it))
    base = '<base href="%s/">\n' % SITE_URL if nolang else ""
    og_url = "" if nolang else '<meta property="og:url" content="%s">\n' % me
    return '''<!DOCTYPE html>
<html lang="%(lang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
%(base)s<title>%(title)s</title>
<meta name="description" content="%(desc)s">
%(robots)s<meta name="theme-color" content="#1d4a73">
%(alts)s<meta property="og:type" content="website">
<meta property="og:site_name" content="%(name)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
%(ogurl)s<meta property="og:image" content="%(og)s">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="%(loc)s">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="%(p)sfavicon.svg" type="image/svg+xml">
<link rel="icon" href="%(p)sfavicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="%(p)sapple-touch-icon.png">
<link rel="manifest" href="%(p)ssite.webmanifest">
%(pre)s
<link rel="stylesheet" href="%(p)scss/style.css"><noscript><style>.booking{display:none}</style></noscript>
%(ld)s
</head>
<body>
<a class="skip" href="#main">%(skip)s</a>
''' % dict(lang=lang, title=esc(title), desc=esc(desc), base=base, robots=robots, alts=alt_links, ogurl=og_url, name=NAME,
           og="%s/%s" % (SITE_URL, ogimg), loc="it_IT" if lang == "it" else "en_GB", p=P(), ld=ld,
           pre=preload(hero) if hero else "", skip=T("Vai al contenuto", "Skip to content"))

def header(name, nolang=False):
    ix = "index.html"
    items = [(APT["blu"]["slug"] + ".html", aname("blu"), "bilocale.html"), (APT["verde"]["slug"] + ".html", aname("verde"), "trilocale.html"),
             (ix + "#dintorni", T("Come muoversi", "Getting around"), ""), (ix + "#zona", T("Zona", "Location"), ""), (ix + "#faq", "FAQ", "")]
    lis = "".join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if cur == name else "", t) for h, t, cur in items)
    book = "#prenota" if name in ("index.html", "bilocale.html", "trilocale.html") else ix + "#prenota"
    ol = "en" if lang == "it" else "it"
    sw = "" if nolang else '<li><a class="lang" href="%s" hreflang="%s" lang="%s" aria-label="%s">%s</a></li>' % (
        other_lang_href(name), ol, ol, "EN, English" if ol == "en" else "IT, Italiano", ol.upper())
    return ('<header class="top"><div class="wrap nav">\n<a class="brand" href="%s"><img src="%sfavicon.svg" width="34" height="34" alt=""><span>Cavallino <small>Apartments · Napoli</small></span></a>\n'
            '<button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" aria-label="%s">%s%s</button>\n'
            '<ul id="menu">%s<li><a class="btn sm" href="%s" data-needs-booking>%s</a></li>%s</ul>\n</div></header>\n') % (
        ix, P(), T("Menu", "Menu"), ico("menu", "i-open"), ico("close", "i-close"), lis, book, T("Prenota", "Book"), sw)

def footer():
    return '''<footer><div class="wrap">
<div class="f-top"><a class="f-brand" href="index.html"><img src="%(p)sfavicon.svg" width="44" height="44" alt=""><span><strong>%(name)s</strong><small>%(tag)s</small></span></a>
<a class="btn" href="index.html#prenota">%(bk)s</a></div>
<div class="cols">
<div><h2>%(where)s</h2><address>%(addr)s<br>80131 %(city)s</address><p>Arenella (Rione Alto) · Vomero</p><p><a href="https://www.google.com/maps/search/?api=1&amp;query=Via+Bernardo+Cavallino+115%%2FD%%2C+80131+Napoli" rel="noopener" target="_blank">%(gm)s</a></p></div>
<div><h2>%(apts)s</h2><p><a href="bilocale.html">%(blu)s</a><br><a href="trilocale.html">%(verde)s</a><br><a href="index.html#prenota">%(bk)s</a></p></div>
<div><h2>%(info2)s</h2><p><a href="index.html#dintorni">%(move)s</a><br><a href="index.html#zona">%(zona)s</a><br><a href="index.html#faq">%(faq)s</a></p></div>
<div data-if="PHONE|EMAIL|WHATSAPP" hidden><h2>%(contact)s</h2>
<p data-if="PHONE" hidden><a data-cfg="PHONE" data-href="tel:{v}" href="#" hidden></a></p>
<p data-if="EMAIL" hidden><a data-cfg="EMAIL" data-href="mailto:{v}" href="#" hidden></a></p>
<p data-if="WHATSAPP" hidden><a data-cfg="WHATSAPP" data-nottext data-href="https://wa.me/{v}" href="#" rel="noopener" target="_blank" hidden>WhatsApp</a></p></div>
<div data-if="CIN_BILOCALE|CIN_TRILOCALE" hidden><h2>%(codes)s</h2>
<p data-cfg="CIN_BILOCALE" data-tpl="%(blu)s · CIN {v}" hidden></p>
<p data-cfg="CIN_TRILOCALE" data-tpl="%(verde)s · CIN {v}" hidden></p></div>
</div>
<div class="f-bottom"><p>© 2026 %(name)s</p><p><a href="privacy.html">Privacy</a><a href="cookie.html">Cookie</a><a href="%(olh)s" hreflang="%(ol)s" lang="%(ol)s">%(oln)s</a></p></div>
</div></footer>
''' % dict(name=NAME, addr=ADDR, city=CITY, apts=T("Appartamenti", "Apartments"), contact=T("Contatti", "Contact"), codes=T("Codici identificativi", "Registration codes"),
           blu=aname("blu"), verde=aname("verde"), p=P(), tag=T("Due appartamenti al Vomero, Napoli", "Two apartments on the Vomero hill, Naples"),
           bk=T("Prenota", "Book"), where=T("Dove siamo", "Where we are"), gm=T("Apri in Google Maps", "Open in Google Maps"),
           info2=T("Informazioni utili", "Useful info"), move=T("Come muoversi", "Getting around"), zona=T("La zona", "The area"), faq=T("Domande frequenti", "FAQ"),
           olh=("en/index.html" if lang == "it" else "../index.html"), ol=("en" if lang == "it" else "it"), oln=("English" if lang == "it" else "Italiano"))

def booking(apt=None):
    opts = "".join('<option value="%s"%s>%s</option>' % (PUB[a], " selected" if a == apt else "", aname(a)) for a in APT)
    return '''<section class="booking" id="prenota"><div class="wrap">
<h2 class="sr">%(choose)s</h2>
<div class="bbox"><form novalidate>
<div class="bbar">
<div class="bf"><label for="b-alloggio">%(apt)s</label><select id="b-alloggio" name="alloggio">%(opts)s</select></div>
<div class="bf bf-date"><span class="lbl" id="b-date-l">%(dates)s</span><button type="button" id="b-date" aria-haspopup="dialog" aria-expanded="false" aria-labelledby="b-date-l b-date-v"><span id="b-date-v">%(add)s</span></button>
<input type="hidden" id="b-dal" name="dal"><input type="hidden" id="b-al" name="al"></div>
<div class="bf bf-guests"><label for="b-ospiti">%(guests)s</label><div class="step"><button type="button" data-step="-1" aria-label="%(less)s">&minus;</button><input type="number" id="b-ospiti" name="ospiti" min="1" value="2" inputmode="numeric" required><button type="button" data-step="1" aria-label="%(more)s">+</button></div></div>
<button class="btn bgo" type="button" data-act="go" hidden>%(book)s</button>
</div>
<dialog class="cal" id="b-cal" aria-labelledby="b-cal-h"></dialog>
<p class="bmsg" role="status" aria-live="polite" hidden></p>
<div class="bmore" hidden>
<div class="bgrid">
<div><label for="b-nome">%(name)s</label><input id="b-nome" name="nome" autocomplete="name"></div>
<div><label for="b-email">Email</label><input type="email" id="b-email" name="email" autocomplete="email" spellcheck="false"></div>
<div><label for="b-tel">%(phone)s</label><input type="tel" id="b-tel" name="telefono" autocomplete="tel"></div>
<div class="msgdata full"><label for="b-msg">%(msg)s</label><textarea id="b-msg" name="messaggio"></textarea></div>
</div>
<div class="bact">
<button class="btn" type="button" data-act="pay" hidden>%(pay)s</button>
<button class="btn dark" type="button" data-act="mail" hidden>%(mail)s</button>
<button class="btn sage" type="button" data-act="wa" hidden>%(wa)s</button>
</div>
<p class="note">%(note)s <a href="privacy.html">%(pn)s</a>.</p>
</div>
</form></div></div></section>
''' % dict(book=T("Prenota", "Book"), dates=T("Arrivo – Partenza", "Check-in – Check-out"), add=T("Scegli le date", "Choose dates"), less=T("Un ospite in meno", "One guest fewer"), more=T("Un ospite in più", "One more guest"), choose=T("Scegli le date", "Choose your dates"), apt=T("Appartamento", "Apartment"), opts=opts,
           guests=T("Ospiti", "Guests"),
           name=T("Nome e cognome", "Full name"), phone=T("Telefono", "Phone"), msg=T("Messaggio (facoltativo)", "Message (optional)"),
           pay=T("Prenota e paga", "Book and pay"),
           mail=T("Invia richiesta via email", "Send request by email"), wa=T("Scrivi su WhatsApp", "Message on WhatsApp"),
           note=T("I dati inseriti servono solo a rispondere alla tua richiesta. Vedi la", "The details you enter are used only to answer your request. See the"),
           pn=T("informativa privacy", "privacy notice"))

def page(name, title, desc, ogimg, body, jsonld=None, hero=None, nolang=False, outname=None):
    h = head(name, title, desc, ogimg, jsonld, hero, nolang) + sprite() + header(name, nolang) + '<main id="main">\n' + body + '</main>\n' + footer()
    h += '<script src="%sjs/config.js"></script>\n<script src="%sjs/site.js"></script>\n<script src="%sjs/calendario.js"></script>\n<script src="%sjs/prenota.js"></script>\n</body>\n</html>\n' % (P(), P(), P(), P())
    out = os.path.join(SITE, outname or name) if lang == "it" else os.path.join(SITE, "en", name)
    open(out, "w", encoding="utf-8", newline="\n").write(h)

def lodging(name_, desc, image, path):
    return {"@context": "https://schema.org", "@type": "LodgingBusiness", "name": name_, "description": desc,
            "url": "%s/%s" % (SITE_URL, path), "image": "%s/%s" % (SITE_URL, image),
            "address": {"@type": "PostalAddress", "streetAddress": ADDR, "addressLocality": CITY,
                        "postalCode": "80131", "addressRegion": "NA", "addressCountry": "IT"}}

OSM = ('<iframe class="map" title="%s" loading="lazy" referrerpolicy="no-referrer" '
       'src="https://www.openstreetmap.org/export/embed.html?bbox=14.2235%%2C40.8560%%2C14.2330%%2C40.8645&amp;layer=mapnik"></iframe>')

def hosp_box():
    return '<div data-hosp hidden><div class="hosp-table"></div><p class="note">%s</p></div>' % T(
        "Tempi indicativi, calcolati dalla via; in auto traffico permettendo.", "Approximate times, calculated from the street; by car, traffic permitting.")
# Tempi calcolati il 24/12/2026 su OpenStreetMap (routing a piedi e in auto) da inizio, metà e fine della via:
# il civico 115 non è mappato. Metro: Rione Alto 8-18', Montedonzelli 12-19', Colli Aminei 12-23'.
# Fermate bus in Via B. Cavallino 1-7'; linee ANM 139 e 150 da OSM. Auto senza traffico: Vanvitelli 5-6',
# Plebiscito 10-11', Centrale 11-12', Beverello 12-13', Capodichino 15'.
def rows(items):
    return "".join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (T(*a), T(*b)) for a, b in items)
# <details>: aperti di base; sul telefono site.js lascia aperto solo il primo
def move_card(icon, title, items, note=""):
    return ('<details class="move-card" open><summary><h3>%s%s</h3></summary><div class="mv"><table class="move"><tbody>%s</tbody></table>%s</div></details>'
            % (ico(icon), T(*title), rows(items), ('<p class="note">%s</p>' % T(*note)) if note else ""))
def move_grid():
    m = move_card("metro", ("Metropolitana Linea 1", "Metro Line 1"), [
        (("Rione Alto", "Rione Alto"), ("10–15 min a piedi", "10–15 min walk")),
        (("Montedonzelli", "Montedonzelli"), ("circa 15 min a piedi", "about 15 min walk")),
        (("Colli Aminei", "Colli Aminei"), ("15–20 min a piedi", "15–20 min walk"))],
        ("Diretta per Vanvitelli, Museo, Toledo, Municipio (porto) e Garibaldi (stazione centrale).",
         "Direct to Vanvitelli, Museo, Toledo, Municipio (port) and Garibaldi (central station)."))
    b = move_card("bus", ("Autobus", "Buses"), [
        (("Fermate in Via B. Cavallino", "Stops on Via B. Cavallino"), ("1–5 min a piedi", "1–5 min walk")),
        (("Linea 139", "Line 139"), ("verso Piazza Dante", "to Piazza Dante")),
        (("Linea 150", "Line 150"), ("verso Piazza Garibaldi (stazione)", "to Piazza Garibaldi (station)"))],
        ("Linee ANM: orari e percorsi possono cambiare, verificali prima di partire.",
         "ANM lines: timetables and routes may change, check them before you travel."))
    c = move_card("car", ("In auto o in taxi", "By car or taxi"), [
        (("Piazza Vanvitelli (Vomero)", "Piazza Vanvitelli (Vomero)"), ("circa 5 min", "about 5 min")),
        (("Piazza del Plebiscito", "Piazza del Plebiscito"), ("circa 10 min", "about 10 min")),
        (("Stazione Napoli Centrale", "Napoli Centrale station"), ("circa 12 min", "about 12 min")),
        (("Porto, Molo Beverello", "Port, Molo Beverello"), ("circa 13 min", "about 13 min")),
        (("Aeroporto di Capodichino", "Capodichino airport"), ("circa 15 min", "about 15 min"))],
        ("Tempi senza traffico: nelle ore di punta servono di più.", "Times without traffic: allow longer at rush hour."))
    h = ('<details class="move-card" open><summary><h3>%s%s</h3></summary><div class="mv">%s</div></details>' % (ico("cross"), T("Ospedali in zona", "Hospitals nearby"), hosp_box()))
    s = ('<div class="shuttle">%s<div><h3>%s</h3><p>%s</p></div></div>'
         % (ico("van"), T("Navetta su richiesta", "Shuttle on request"),
            T("Ti veniamo a prendere e ti riaccompagniamo: aeroporto di Capodichino, stazione centrale o porto. È un servizio a pagamento: chiedici il prezzo quando prenoti.",
              "We can pick you up and take you back: Capodichino airport, the central station or the port. It is a paid service: ask us for the price when you book.")))
    return '%s<div class="move-grid">%s%s%s%s</div>' % (s, m, b, c, h)

def near_list():
    li = [("metro", ("Metro Linea 1 Rione Alto: 10–15 min a piedi", "Metro Line 1 Rione Alto: 10–15 min walk")),
          ("bus", ("Autobus 139 e 150 in Via B. Cavallino", "Buses 139 and 150 on Via B. Cavallino")),
          ("car", ("Stazione centrale circa 12 min, aeroporto circa 15 min in auto", "Central station about 12 min, airport about 15 min by car")),
          ("van", ("Navetta a pagamento su richiesta: aeroporto, stazione e porto", "Paid shuttle on request: airport, station and port"))]
    return ('<ul class="near">%s</ul><p class="more"><a href="index.html#dintorni">%s</a></p>'
            % ("".join('<li>%s<span>%s</span></li>' % (ico(i), T(*t)) for i, t in li), T("Tutti i tempi per muoversi", "All travel times")))

def perks_list():
    return ('<ul class="checks">'
            '<li data-cfg="FLEX_CHECKIN" hidden></li><li data-cfg="LONG_STAY_DISCOUNT" hidden></li><li data-cfg="RECEIPT_FOR_REIMBURSEMENT" hidden></li></ul>')

def faq():
    q = [
     (T("Come prenoto?", "How do I book?"),
      T("Scegli appartamento, date e numero di ospiti nel modulo di prenotazione. Se la prenotazione online non è ancora attiva, ci mandi una richiesta e ti rispondiamo noi.",
        "Choose the apartment, dates and number of guests in the booking form. If online booking is not active yet, send us a request and we will reply."), ""),
     (T("Che differenza c'è tra i due appartamenti?", "What is the difference between the two apartments?"),
      T("Il Bilocale ha una zona giorno con cucina, una camera matrimoniale e due balconi. Il Trilocale ha un open space con cucina e divano letto, una seconda stanza con un altro divano letto, una camera matrimoniale e la lavanderia.",
        "The One-Bedroom has a living area with kitchen, a double bedroom and two balconies. The Large Apartment has an open-plan kitchen and living area with a sofa bed, a second room with another sofa bed, a double bedroom and a laundry."), ""),
     (T("La cucina è attrezzata?", "Is the kitchen equipped?"),
      T("Sì, in entrambi gli appartamenti ci sono forno, piano a induzione, microonde e macchina per il caffè a capsule.",
        "Yes, both apartments have an oven, induction hob, microwave and capsule coffee machine."), ""),
     (T("C'è la lavatrice?", "Is there a washing machine?"),
      T("Sì, entrambi gli appartamenti hanno lavatrice e asciugatrice.", "Yes, both apartments have a washing machine and a dryer."), ""),
     (T("Quanti ospiti può ospitare ogni appartamento?", "How many guests does each apartment sleep?"),
      '<span data-cfg="MAX_GUESTS.bilocale" data-tpl="%s" hidden></span> <span data-cfg="MAX_GUESTS.trilocale" data-tpl="%s" hidden></span>'
      % (T("Il Bilocale: fino a {v} ospiti.", "The One-Bedroom: up to {v} guests."),
         T("Il Trilocale: fino a {v} ospiti.", "The Large Apartment: up to {v} guests.")), "MAX_GUESTS.bilocale|MAX_GUESTS.trilocale"),
     (T("Quali sono gli orari di arrivo e partenza?", "What are the check-in and check-out times?"),
      '<span data-cfg="CHECKIN" data-tpl="Check-in {v}." hidden></span> <span data-cfg="CHECKOUT" data-tpl="Check-out {v}." hidden></span>', "CHECKIN|CHECKOUT"),
     (T("Dove si trovano gli appartamenti?", "Where are the apartments?"),
      T("In %s, a Napoli, all'Arenella (Rione Alto), sulla collina del Vomero." % ADDR, "At %s, Naples, in Arenella (Rione Alto), on the Vomero hill." % ADDR), ""),
     (T("Come si arriva in centro?", "How do I get to the city centre?"),
      T("Con la metropolitana Linea 1 dalla stazione Rione Alto, a 10–15 minuti a piedi: è diretta per Vanvitelli, Museo, Toledo, Municipio (porto) e Garibaldi (stazione centrale). In Via B. Cavallino fermano anche gli autobus ANM 139 e 150. Tutti i tempi sono nella sezione <a href=\"index.html#dintorni\">Come muoversi</a>.",
        "Take Metro Line 1 from Rione Alto station, a 10–15 minute walk: it runs directly to Vanvitelli, Museo, Toledo, Municipio (port) and Garibaldi (central station). ANM buses 139 and 150 also stop on Via B. Cavallino. All times are in the <a href=\"index.html#dintorni\">Getting around</a> section."), ""),
     (T("Quanto dista l'aeroporto? E la stazione?", "How far is the airport? And the station?"),
      T("In auto o in taxi, senza traffico, l'aeroporto di Capodichino è a circa 15 minuti e la stazione Napoli Centrale a circa 12. In metropolitana la stazione centrale si raggiunge con la Linea 1 fino a Garibaldi.",
        "By car or taxi, without traffic, Capodichino airport is about 15 minutes away and Napoli Centrale station about 12. By metro, take Line 1 to Garibaldi for the central station."), ""),
     (T("C'è una navetta?", "Is there a shuttle?"),
      T("Sì, su richiesta: ti veniamo a prendere e ti riaccompagniamo all'aeroporto, alla stazione centrale o al porto. È a pagamento: il prezzo te lo diamo quando prenoti.",
        "Yes, on request: we can pick you up and take you back to the airport, the central station or the port. It is a paid service: we will give you the price when you book."), ""),
     (T("Si può lavorare da remoto?", "Can I work remotely?"),
      T("Sì: ogni appartamento ha il Wi-Fi e una camera con scrivania.",
        "Yes: each apartment has Wi-Fi and a bedroom with a desk."), ""),
     (T("Quali ospedali ci sono in zona?", "Which hospitals are in the area?"),
      T("Nella zona si trovano %s. I tempi indicativi sono nella sezione <a href=\"index.html#dintorni\">Come muoversi</a>." % HOSP,
        "The area includes %s. Approximate times are in the <a href=\"index.html#dintorni\">Getting around</a> section." % HOSP_EN), ""),
     (T("Posso prenotare per più settimane?", "Can I book for several weeks?"),
      T("Gli appartamenti sono pensati per soggiorni brevi e medi.", "The apartments are meant for short and medium stays.")
      + ' <span data-if="EMAIL|WHATSAPP|PHONE|API_BASE" hidden>' + T("Scrivici le date che ti servono e ti rispondiamo.", "Tell us the dates you need and we will reply.") + '</span>'
      + ' <span data-cfg="MONTHLY_STAYS" hidden></span> <span data-cfg="LONG_STAY_DISCOUNT" hidden></span>', ""),
    ]
    out = ""
    for qq, aa, cond in q:
        d = (' data-if="%s" hidden' % cond) if cond else ""
        out += '<details%s><summary>%s</summary><div class="ans"><p>%s</p></div></details>\n' % (d, qq, aa)
    return out

def chips(a):
    return "".join('<li>%s<span>%s</span></li>' % (ico(i), T(x, y)) for i, x, y in APT[a]["facts"])

def build_index():
    cards = ""
    for a, d in APT.items():
        cls = "dark" if a == "blu" else "sage"
        cards += '''<article class="card %s">
<a class="card-img" href="%s.html" tabindex="-1" aria-hidden="true">%s</a>
<div class="body"><h3><a class="stretch" href="%s.html">%s</a></h3><p class="meta">%s</p>
<ul class="chips">%s</ul>
<p class="meta" data-cfg="MAX_GUESTS.%s" data-tpl="%s" hidden></p>
<p class="meta" data-cfg="PRICES.%s" data-tpl="%s" hidden></p>
<span class="btn %s" aria-hidden="true">%s %s</span></div></article>
''' % (a, d["slug"], img(d["card"], alt(d["card"]), "(min-width:760px) 50vw, 100vw"), d["slug"], aname(a), T(*d["tagline"]), chips(a),
       PUB[a], T("Fino a {v} ospiti", "Up to {v} guests"), PUB[a], T("Da {v} € a notte", "From €{v} per night"),
       cls, T("Vedi l'appartamento", "See the apartment"), ico("arrow", "inl"))
    body = '''<section class="hero hero-home">
<div class="hero-img">%(hero)s</div>
<div class="wrap"><span class="eyebrow on-dark">%(eb)s</span>
<h1>%(h1)s</h1>
<p class="lead">%(lead)s</p>
<p class="cta"><a class="btn" href="#prenota">%(bk)s</a><a class="btn ghost" href="#appartamenti">%(disc)s</a></p></div></section>
%(booking)s
<section id="appartamenti"><div class="wrap"><span class="eyebrow">%(apts)s</span>
<h2>%(bv)s</h2>
<div class="cards">%(cards)s</div></div></section>
<section id="dintorni" class="band"><div class="wrap"><span class="eyebrow on-dark">%(he)s</span>
<h2>%(hh)s</h2><p class="prose">%(hp)s</p>
%(move)s
<div class="perks perks-row">
<div class="perk" data-if="LONG_STAY_DISCOUNT" hidden>%(pi1)s<div><h3>%(pt1)s</h3><p><span data-cfg="MONTHLY_STAYS" hidden></span> <span data-cfg="LONG_STAY_DISCOUNT" hidden></span></p></div></div>
<div class="perk" data-if="FLEX_CHECKIN" hidden>%(pi2)s<div><h3>%(pt2)s</h3><p data-cfg="FLEX_CHECKIN" hidden></p></div></div>
<div class="perk" data-if="RECEIPT_FOR_REIMBURSEMENT" hidden>%(pi3)s<div><h3>%(pt3)s</h3><p data-cfg="RECEIPT_FOR_REIMBURSEMENT" hidden></p></div></div>
</div></div></section>
<section class="who"><div class="wrap"><span class="eyebrow">%(why)s</span>
<h2>%(why2)s</h2>
<div class="grid3">
<div class="who-card">%(hi1)s<h3>%(ht1)s</h3><p>%(hq1)s</p></div>
<div class="who-card">%(hi2)s<h3>%(ht2)s</h3><p>%(hq2)s</p></div>
<div class="who-card">%(hi3)s<h3>%(ht3)s</h3><p>%(hq3)s</p></div>
</div></div></section>
<section id="zona" class="zone"><div class="wrap loc"><div><span class="eyebrow">%(where)s</span>
<h2>%(vom)s</h2>
<p>%(loc)s</p>
<address>%(addr)s<br>80131 %(city)s</address>
<p><a class="link" href="https://www.google.com/maps/search/?api=1&amp;query=Via+Bernardo+Cavallino+115%%2FD%%2C+80131+Napoli" rel="noopener" target="_blank">%(osm)s</a></p></div>
%(map)s</div></section>
<section id="faq"><div class="wrap narrow"><span class="eyebrow">FAQ</span><h2>%(faqh)s</h2>
%(faq)s</div></section>
''' % dict(
        hero=img("verde/hero-crop", alt("verde/hero-crop"), "100vw", eager=True, extra='class="pos-home"'),
        eb=T("Arenella · Napoli", "Arenella · Naples"),
        h1=T("La tua casa a Napoli, sulla collina del Vomero", "Your home in Naples, on the Vomero hill"),
        lead=T("Due appartamenti curati all'Arenella, con cucina attrezzata, lavatrice e asciugatrice e aria condizionata. Per una vacanza, per lavoro o per un soggiorno di settimane.",
               "Two well-kept apartments in Arenella, with a fitted kitchen, washer and dryer and air conditioning. For a holiday, for work or for a stay of several weeks."),
        disc=T("Scopri gli appartamenti", "Discover the apartments"), hosp=T("Vicino agli ospedali", "Near the hospitals"),
        apts=T("Gli appartamenti", "The apartments"), bv=T("Bilocale o Trilocale?", "One-Bedroom or Large Apartment?"), cards=cards,
        move=move_grid(),
        he=T("Come muoversi", "Getting around"), hh=T("Metro, autobus e centro città", "Metro, buses and the city centre"),
        hp=T("L'autobus ferma in Via B. Cavallino, la metropolitana Linea 1 è a pochi minuti a piedi e porta dritta in centro, al porto e alla stazione centrale.",
             "The bus stops on Via B. Cavallino, and metro Line 1 is a few minutes' walk away, running straight to the centre, the port and the central station."),
        pi1=ico("calendar"), pt1=T("Soggiorni lunghi", "Long stays"),
        pi2=ico("clock"), pt2=T("Arrivo flessibile", "Flexible arrival"),
        pi3=ico("doc"), pt3=T("Per il rimborso", "For reimbursement"),
        why=T("Perché sceglierci", "Why stay with us"), why2=T("Una casa, non una camera d'albergo", "A home, not a hotel room"),
        hi1=ico("sun"), ht1=T("In vacanza", "On holiday"),
        hq1=T("Una base tranquilla sul Vomero, lontana dal caos ma collegata al centro: la sera torni in una casa vera, con cucina e un divano tutto tuo.",
              "A quiet base on the Vomero, away from the bustle but connected to the centre: in the evening you come back to a real home, with a kitchen and a sofa of your own."),
        hi2=ico("desk"), ht2=T("Per lavoro", "For work"),
        hq2=T("Trasferte, corsi, incarichi di qualche settimana: una camera con scrivania, la cucina per i pasti, lavatrice e asciugatrice. Tariffe ridotte per i soggiorni lunghi.",
              "Business trips, courses, assignments of a few weeks: a bedroom with a desk, a kitchen for your meals, a washer and dryer. Reduced rates for long stays."),
        hi3=ico("home"), ht3=T("In famiglia o in gruppo", "With family or friends"),
        hq3=T("Il Trilocale ha una camera matrimoniale e due divani letto: spazio per stare insieme, cucinare e organizzarsi senza rinunce.",
              "The Large Apartment has a double bedroom and two sofa beds: room to be together, cook and settle in comfortably."),
        where=T("Dove siamo", "Where we are"), vom=T("Arenella e Vomero", "Arenella and Vomero"),
        loc=T("Siamo all'Arenella (Rione Alto), sulla collina del Vomero: un quartiere residenziale e tranquillo, con supermercati e farmacia a pochi minuti a piedi, l'autobus sotto casa e la metropolitana Linea 1 per arrivare in centro.",
              "We are in Arenella (Rione Alto), on the Vomero hill: a quiet residential neighbourhood with supermarkets and a pharmacy a few minutes' walk away, the bus right outside and metro Line 1 to reach the city centre."),
        osm=T("Apri in Google Maps", "Open in Google Maps"),
        addr=ADDR, city=CITY, map=OSM % T("Mappa: Via Bernardo Cavallino, Napoli", "Map: Via Bernardo Cavallino, Naples"),
        booking=booking(), bk=T("Scegli le date", "Choose your dates"), faqh=T("Domande frequenti", "Frequently asked questions"), faq=faq())
    d = T("Due appartamenti con cucina all'Arenella, sulla collina del Vomero a Napoli: per vacanze, lavoro e soggiorni lunghi. Metro e autobus vicini. Via Bernardo Cavallino 115/D.",
          "Two apartments with a kitchen in Arenella, on the Vomero hill in Naples: for holidays, work and long stays. Metro and buses nearby. Via Bernardo Cavallino 115/D.")
    page("index.html", T("Cavallino Apartments · Appartamenti al Vomero, Napoli", "Cavallino Apartments · Apartments in Vomero, Naples"),
         d, "img/og-home.jpg", body, lodging(NAME, d, "img/og-home.jpg", "index.html" if lang == "it" else "en/index.html"), hero="verde/hero-crop")

def build_apt(a):
    d = APT[a]; nm = aname(a)
    rooms = ""; total = sum(r[3] for r in d["rooms"])
    for key, title, text, n in d["rooms"]:
        figs = ""
        for i in range(1, n + 1):
            k = "%s/%s-%d" % (a, key, i)
            if i <= 3:
                badge = '<span class="badge" aria-hidden="true">+%d</span>' % (n - 3) if (i == 3 and n > 3) else ""
                figs += '<a href="%s" data-lightbox>%s%s</a>\n' % (href1800(k), img(k, alt(k), "(min-width:760px) 25vw, 33vw"), badge)
            else:
                figs += '<a class="more" href="%s" data-lightbox>%s</a>\n' % (href1800(k), img(k, alt(k), "50vw"))
        rooms += '<div class="room" id="%s"><div class="room-head"><h3>%s</h3><p>%s</p></div><div class="thumbs t%d">%s</div></div>\n' % (key, T(*title), T(*text), min(n, 3), figs)
    amen = ""
    for g, gi, ge in GROUPS:
        li = "".join("<li>%s<span>%s</span></li>" % (ico(i), T(x, y)) for gg, i, x, y in d["amen"] if gg == g)
        if li: amen += '<div class="amen-g"><h3>%s</h3><ul>%s</ul></div>' % (T(gi, ge), li)
    mos = ""
    for i, k in enumerate(d["mosaic"]):
        mos += '<a href="%s" data-lbopen class="m%d">%s</a>' % (href1800(k), i, img(k, alt(k), "(min-width:900px) 50vw, 100vw" if i == 0 else "(min-width:900px) 25vw, 50vw",
                                                                                  eager=False))
    other = "verde" if a == "blu" else "blu"
    body = '''<section class="hero hero-apt %(a)s">
<div class="hero-img">%(hero)s</div>
<div class="wrap"><span class="eyebrow on-dark">%(brand)s · %(city)s</span><h1>%(nm)s</h1><p class="lead">%(tag)s</p>
<p class="cta"><a class="btn" href="#galleria">%(photos)s</a><a class="btn ghost" href="#prenota">%(book)s</a></p></div></section>
<div class="facts"><div class="wrap"><ul class="chips big">%(chips)s</ul></div></div>
%(booking)s
<section class="gallery-top" id="galleria"><div class="wrap"><div class="mosaic">%(mos)s
<button class="show-all" type="button" data-lbopen="">%(grid)s%(showall)s (%(total)d)</button></div></div></section>
<section class="apt-body"><div class="wrap apt-layout"><div class="apt-main">
<span class="eyebrow">%(theapt)s</span>
<h2>%(how)s</h2><p class="prose">%(intro)s</p>
<div class="work-box"><h3>%(wk)s</h3><p>%(work)s</p>%(hbox)s%(perks)s</div>
<h2 class="sub">%(rbr)s</h2>
%(rooms)s
<h2 class="sub">%(find)s</h2>
<div class="amen">%(amen)s</div>
</div>
<aside class="book-aside" data-needs-booking><h3>%(nm)s</h3>
<p class="price" data-cfg="PRICES.%(pa)s" data-tpl="%(pr)s" hidden></p>
<p class="meta" data-cfg="MAX_GUESTS.%(pa)s" data-tpl="%(mg)s" hidden></p>
<p class="meta" data-cfg="%(cin)s" data-tpl="CIN {v}" hidden></p>
<p class="meta" data-cfg="CHECKIN" data-tpl="Check-in {v}" hidden></p>
<p class="meta" data-cfg="CHECKOUT" data-tpl="Check-out {v}" hidden></p>
<a class="btn block" href="#prenota">%(book)s</a></aside></div></section>
<section class="other"><div class="wrap"><h2>%(oth)s</h2>
<p><a class="btn %(ocls)s" href="%(oslug)s.html">%(oname)s</a></p></div></section>
<div class="cta-bar" data-needs-booking><div><strong>%(nm)s</strong><span data-cfg="PRICES.%(pa)s" data-tpl="%(pr)s" hidden></span></div><a class="btn" href="#prenota">%(book)s</a></div>
''' % dict(a=a, pa=PUB[a], hero=img(d["hero"], alt(d["hero"]), "100vw", eager=True, extra='class="pos-%s"' % a), brand=NAME, city=T("Napoli", "Naples"), nm=nm, tag=T(*d["tagline"]),
           book=T("Prenota", "Book"), photos=T("Guarda le foto", "See the photos"), theapt=T("L'appartamento", "The apartment"),
           chips=chips(a), mos=mos, grid=ico("grid"), showall=T("Mostra tutte le foto", "Show all photos"), total=total,
           how=T("Come è fatto", "What it is like"), intro=T(*d["intro"]), mg=T("Fino a {v} ospiti", "Up to {v} guests"),
           pr=T("Da {v} € a notte", "From €{v} per night"), cin=d["cin"], rbr=T("Stanza per stanza", "Room by room"),
           wk=T("Comodità", "Comforts"), work=T(*d["work"]), hbox=near_list(), perks=perks_list(),
           rooms=rooms, find=T("Cosa trovi", "What you will find"), amen=amen, booking=booking(a),
           oth=T("Vuoi vedere anche l'altro?", "Want to see the other one?"), ocls="sage" if other == "verde" else "dark",
           oslug=APT[other]["slug"], oname=aname(other))
    desc = T("%s all'Arenella, sulla collina del Vomero a Napoli: " % nm, "%s in Arenella, on the Vomero hill in Naples: " % nm) + T(*d["tagline"])
    path = (d["slug"] + ".html") if lang == "it" else "en/%s.html" % d["slug"]
    page(d["slug"] + ".html", "%s · %s · %s" % (nm, NAME, T("Arenella, Napoli", "Arenella, Naples")), desc, d["og"], body,
         lodging("%s – %s" % (NAME, nm), desc, d["og"], path), hero=d["hero"])

def build_404():
    global lang
    lang = "it"
    body = '''<section class="notfound"><div class="wrap narrow"><span class="eyebrow">404</span>
<h1>Pagina non trovata</h1><p class="lead-d">La pagina che cerchi non esiste o è stata spostata. / The page you are looking for does not exist or has moved.</p>
<p><a class="btn" href="index.html">Torna alla home</a> <a class="btn dark" href="en/index.html">Back to home (English)</a></p></div></section>
'''
    page("404.html", "Pagina non trovata · Cavallino Apartments", "Pagina non trovata.", "img/og-home.jpg", body, nolang=True)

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
    page("privacy.html", "Privacy · Cavallino Apartments", T("Informativa privacy di Cavallino Apartments.", "Privacy notice of Cavallino Apartments."), "img/og-home.jpg", body)
def build_cookie():
    body = '<div class="wrap legal">' + T(COOK_IT, COOK_EN) + '</div>'
    page("cookie.html", "Cookie · Cavallino Apartments", T("Informativa sui cookie di Cavallino Apartments.", "Cookie notice of Cavallino Apartments."), "img/og-home.jpg", body)

os.makedirs(os.path.join(SITE, "en"), exist_ok=True)
for lang in ("it", "en"):
    build_index(); build_apt("blu"); build_apt("verde"); build_privacy(); build_cookie()
build_404()

names = ["index.html", "bilocale.html", "trilocale.html", "privacy.html", "cookie.html"]
sm = os.path.join(SITE, "sitemap.xml")
if PREVIEW:
    # anteprima: niente sitemap, robots chiuso
    if os.path.exists(sm): os.remove(sm)
    open(os.path.join(SITE, "robots.txt"), "w", newline="\n").write("User-agent: *\nDisallow: /")
else:
    urls = ""
    for n in names:
        for pre in ("", "en/"):
            urls += ('<url><loc>%s/%s%s</loc><xhtml:link rel="alternate" hreflang="it" href="%s/%s"/><xhtml:link rel="alternate" hreflang="en" href="%s/en/%s"/></url>\n'
                     % (SITE_URL, pre, n, SITE_URL, n, SITE_URL, n))
    open(sm, "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n')
    open(os.path.join(SITE, "robots.txt"), "w", newline="\n").write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE_URL)
json.dump({"name": NAME, "short_name": "Cavallino", "start_url": "./", "scope": "./", "display": "standalone",
           "background_color": "#f6efe3", "theme_color": "#1d4a73", "lang": "it",
           "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"}]},
          open(os.path.join(SITE, "site.webmanifest"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
open(os.path.join(SITE, ".nojekyll"), "w").write("")
print("ok", SITE_URL, "PREVIEW" if PREVIEW else "PRODUZIONE")
