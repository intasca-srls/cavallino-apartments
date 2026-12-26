/* Valori da confermare. Un campo vuoto = la sezione che lo usa resta nascosta.
   Non scrivere qui valori inventati: vedi DA-CONFERMARE.md */
window.CONFIG = {
  // Titolare / gestore (per privacy e cookie)
  OWNER_NAME: "",        // es. ragione sociale o nome e cognome
  OWNER_ADDRESS: "",     // sede legale
  OWNER_VAT: "",         // P.IVA / C.F.
  PRIVACY_EMAIL: "",     // email per richieste GDPR (se vuota si usa EMAIL)

  // Codici identificativi (CIN) di ciascun alloggio
  CIN_BILOCALE: "",
  CIN_TRILOCALE: "",

  // Contatti
  PHONE: "",             // es. "+39 081 0000000"
  EMAIL: "",
  WHATSAPP: "",          // solo cifre con prefisso, es. "390810000000"

  // Prezzi "a partire da", euro a notte (numero). Vuoto = non mostrato
  PRICES: { bilocale: "", trilocale: "" },

  // Orari fissi: vuoti per scelta (26/12), si concordano in base alla disponibilita' (vedi FLEX_CHECKIN)
  CHECKIN: "",           // es. "dalle 15:00 alle 20:00"
  CHECKOUT: "",          // es. "entro le 10:30"

  // Ospiti massimi per alloggio (numero)
  MAX_GUESTS: { bilocale: 4, trilocale: 6 },

  // Frasi opzionali: se valorizzate (testo libero, oppure {it:"...", en:"..."} per le due lingue) compaiono; vuote = nascoste
  // Tempi indicativi dalla via (calcolati su routing OSM; il civico non e' mappato). In auto: traffico permettendo.
  HOSPITAL_DISTANCES: [
    { name: "Cardarelli",               walk: { it: "circa 10 min", en: "about 10 min" },  car: { it: "circa 5 min",  en: "about 5 min" } },
    { name: "Policlinico Federico II",  walk: { it: "circa 10 min", en: "about 10 min" },  car: { it: "circa 5 min",  en: "about 5 min" } },
    { name: "Pascale",                  walk: { it: "circa 10 min", en: "about 10 min" },  car: { it: "circa 5 min",  en: "about 5 min" } },
    { name: "Monaldi",                  walk: { it: "circa 30 min", en: "about 30 min" }, car: "5–10 min" },
    { name: "CTO",                      walk: { it: "circa 30 min", en: "about 30 min" }, car: "5–10 min" }
  ],
  // Frasi confermate dal titolare (testo o {it,en}); vuote = non mostrate
  FLEX_CHECKIN: { it: "Gli orari di arrivo e partenza si concordano in base alla disponibilità. Si può arrivare anche in tarda serata.", en: "Check-in and check-out times are agreed with you, depending on availability. Late evening arrivals are possible too." },
  LONG_STAY_DISCOUNT: { it: "Tariffe ridotte per soggiorni di più settimane.", en: "Reduced rates for stays of several weeks." },
  RECEIPT_FOR_REIMBURSEMENT: "",   // tolto su richiesta del titolare (24/12)
  // Chi ospita e regole della casa: {it:"...", en:"..."}, una regola per riga (\n)
  HOST_NAME: "",
  HOST_TEXT: "",
  HOUSE_RULES: "",
  MONTHLY_STAYS: { it: "Soggiorni di settimane e di mesi.", en: "Stays of weeks and months." },

  // Backend prenotazioni (InTasca 360). Vuoto = modulo di richiesta via email/WhatsApp
  API_BASE: ""           // es. "https://api.example.com/v1/cavallino"
};
