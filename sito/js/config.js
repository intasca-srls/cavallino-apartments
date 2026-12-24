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

  // Orari
  CHECKIN: "",           // es. "dalle 15:00 alle 20:00"
  CHECKOUT: "",          // es. "entro le 10:30"

  // Ospiti massimi per alloggio (numero)
  MAX_GUESTS: { bilocale: "", trilocale: "" },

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
  FLEX_CHECKIN: { it: "Check-in flessibile, anche a tarda ora dopo un turno.", en: "Flexible check-in, even late after a shift." },
  LONG_STAY_DISCOUNT: { it: "Tariffe ridotte per soggiorni di più settimane.", en: "Reduced rates for stays of several weeks." },
  RECEIPT_FOR_REIMBURSEMENT: { it: "Documentazione del soggiorno intestata, per chi chiede il rimborso all'ospedale o all'azienda.", en: "Stay documentation issued in your name, for those claiming reimbursement from the hospital or employer." },
  MONTHLY_STAYS: { it: "Soggiorni di settimane e di mesi.", en: "Stays of weeks and months." },

  // Backend prenotazioni (InTasca 360). Vuoto = modulo di richiesta via email/WhatsApp
  API_BASE: ""           // es. "https://api.example.com/v1/cavallino"
};
