/* Valori da confermare. Un campo vuoto = la sezione che lo usa resta nascosta.
   Non scrivere qui valori inventati: vedi DA-CONFERMARE.md */
window.CONFIG = {
  // Titolare / gestore (per privacy e cookie)
  OWNER_NAME: "",        // es. ragione sociale o nome e cognome
  OWNER_ADDRESS: "",     // sede legale
  OWNER_VAT: "",         // P.IVA / C.F.
  PRIVACY_EMAIL: "",     // email per richieste GDPR (se vuota si usa EMAIL)

  // Codici identificativi (CIN) di ciascun alloggio
  CIN_BLU: "",
  CIN_VERDE: "",

  // Contatti
  PHONE: "",             // es. "+39 081 0000000"
  EMAIL: "",
  WHATSAPP: "",          // solo cifre con prefisso, es. "390810000000"

  // Prezzi "a partire da", euro a notte (numero). Vuoto = non mostrato
  PRICES: { blu: "", verde: "" },

  // Orari
  CHECKIN: "",           // es. "dalle 15:00 alle 20:00"
  CHECKOUT: "",          // es. "entro le 10:30"

  // Ospiti massimi per alloggio (numero)
  MAX_GUESTS: { blu: "", verde: "" },

  // Backend prenotazioni (InTasca 360). Vuoto = modulo di richiesta via email/WhatsApp
  API_BASE: ""           // es. "https://api.example.com/v1/cavallino"
};
