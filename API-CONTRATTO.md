# Contratto API prenotazioni (sito ↔ InTasca 360)

Il sito (`sito/js/prenota.js`) usa questo contratto quando `API_BASE` in `sito/js/config.js` e' valorizzato (senza slash finale). Se e' vuoto, il box mostra il modulo di richiesta via email/WhatsApp.

Requisiti: HTTPS, CORS aperto al dominio del sito (`Access-Control-Allow-Origin`, metodi GET/POST/OPTIONS, header `Content-Type`). Date in formato `YYYY-MM-DD`. Nessuna autenticazione dal browser: il backend deve limitare la frequenza delle richieste (rate limit per IP).

## GET `{API_BASE}/disponibilita`
Query: `alloggio` (`bilocale` | `trilocale`), `dal` (arrivo), `al` (partenza, esclusa), `ospiti` (intero >= 1).

Risposta 200:
```json
{ "disponibile": true, "totale": 480.00, "valuta": "EUR" }
```
- `disponibile` booleano obbligatorio. `totale` (numero, soggiorno completo incluso tutto cio' che si paga a prenotazione) e `valuta` (ISO 4217, default EUR) sono facoltativi se non disponibile.
- 400 per parametri non validi, 429 per troppe richieste; il sito mostra un messaggio generico.

## POST `{API_BASE}/prenota`
`Content-Type: application/json`
```json
{ "alloggio": "bilocale", "dal": "2027-05-10", "al": "2027-05-13", "ospiti": 2,
  "nome": "Mario Rossi", "email": "mario@example.com", "telefono": "+39 333 0000000", "lingua": "it" }
```
Il backend rivalida disponibilita' e prezzo (non si fida del totale mostrato), blocca le date per un tempo limitato e crea una sessione Stripe Checkout.

Risposta 200:
```json
{ "checkoutUrl": "https://checkout.stripe.com/c/pay/..." }
```
Il sito reindirizza il browser a `checkoutUrl` solo se inizia con `https://`.
- 409 se nel frattempo le date non sono piu' libere; 400/429 come sopra.
- Dopo il pagamento Stripe richiama il webhook del backend (non il sito): li' si conferma la prenotazione e si inviano le email. `success_url` / `cancel_url` della sessione puntano a pagine del sito da creare (oggi non esistono: da aggiungere insieme al backend).

## Note
- Il campo `lingua` (`it` | `en`) serve per le email e la pagina di pagamento.
- Dati personali: indicare il backend nell'informativa privacy (`OWNER_*` in config.js).

## Giorni occupati (calendario del sito)
`GET {API_BASE}/calendario?alloggio=bilocale|trilocale&dal=AAAA-MM-GG&al=AAAA-MM-GG`
Risposta: `{ "occupati": ["2027-01-03", "2027-01-04"] }`. Ogni data è una notte già venduta, cioè un giorno in cui non si può arrivare. Il giorno di partenza resta libero.
Il sito chiede tre mesi alla volta. Se la chiamata fallisce, il calendario si vede lo stesso, ma senza giorni barrati. I dati arrivano da Beds24.
