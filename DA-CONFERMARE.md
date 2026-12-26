# Da confermare prima della pubblicazione

**Stato al 24/12/2026.** L'anteprima è online su https://intasca-srls.github.io/cavallino-apartments/ ed è nascosta ai motori di ricerca.

Prossimi passi, in ordine:
1. CIN dei due alloggi: si chiede con lo SPID della proprietaria su bdsr.ministeroturismo.gov.it, oppure si verifica con la professionista se è già stato richiesto.
2. SUAP del secondo alloggio: la ricevuta in nostro possesso riguarda solo il SUB 5.
3. Dati del sito (elenco sotto).
4. OK per il dominio cavallinoapartments.it (circa 10–15 € l'anno).
5. Account Beds24: circa 23–24 € al mese con due alloggi e due canali.
6. Annunci su Booking e Airbnb, a nome della proprietaria.
7. Stripe, sempre a nome della proprietaria.
8. Collegamento a InTasca 360 secondo `API-CONTRATTO.md`.
9. Alloggiati Web e tassa di soggiorno.

Per andare in produzione: `PREVIEW=0 python -E -P strumenti/genera.py <URL>`.

Tutti i valori vanno in `sito/js/config.js`. Finché un campo è vuoto, la parte del sito che lo usa resta nascosta (nessun segnaposto visibile).

## Dati del sito (config.js)
- `CIN_BILOCALE`, `CIN_TRILOCALE`: codici identificativi nazionali dei due alloggi (appaiono nel footer e nella pagina dell'appartamento).
- `PHONE`, `EMAIL`, `WHATSAPP` (solo cifre con prefisso, es. 39081...): senza almeno email o WhatsApp (o `API_BASE`) il box di prenotazione e i link "Prenota" spariscono.
- `OWNER_NAME`, `OWNER_ADDRESS`, `OWNER_VAT`, `PRIVACY_EMAIL`: titolare del trattamento per privacy/cookie.
- `PRICES.bilocale`, `PRICES.trilocale`: prezzo "da" a notte.
- `MAX_GUESTS.bilocale`, `MAX_GUESTS.trilocale`: ospiti massimi. 26/12: 4 il Bilocale, 6 il Trilocale (il titolare ha detto «app. 1 max 6, app. 2 max 4»: abbinati in base ai letti). Valida anche il numero di ospiti nel modulo.
- `CHECKIN`, `CHECKOUT`: vuoti per scelta del titolare (26/12): gli orari si concordano in base alla disponibilità (`FLEX_CHECKIN`).
- `HOST_NAME`, `HOST_TEXT`: chi ospita, due righe (sezione "Chi ti ospita", nascosta finché vuota).
- `HOUSE_RULES`: regole della casa (sezione "Orari e regole della casa", nascosta finché vuota).
- `API_BASE`: indirizzo del backend InTasca 360 (vedi API-CONTRATTO.md).

## Gia' compilati nel config (verificare il testo)
- `HOSPITAL_DISTANCES`: tempi indicativi dalla via (routing OSM; il civico non e' mappato): Cardarelli, Policlinico Federico II, Pascale circa 10 min a piedi / circa 5 min in auto; Monaldi e CTO circa 30 min a piedi / 5-10 min in auto (auto: traffico permettendo). Da controllare sul posto dal civico reale.
- `MONTHLY_STAYS`, `LONG_STAY_DISCOUNT` (tariffe ridotte per piu' settimane, senza percentuale), `FLEX_CHECKIN` (anche a tarda ora dopo un turno, nessuna promessa 24h), `RECEIPT_FOR_REIMBURSEMENT`.
- DA DECIDERE (titolare): il tipo di documento fiscale per `RECEIPT_FOR_REIMBURSEMENT`. Il sito scrive solo "documentazione del soggiorno intestata, per chi chiede il rimborso all'ospedale o all'azienda" e non usa la parola "fattura" (locazione breve non in regime d'impresa).
- Indirizzo: Via Bernardo Cavallino 115/D (il civico non e' in OpenStreetMap: la mappa mostra la via, senza segnaposto).
- Affermazioni da verificare: "Arenella (Rione Alto)" come zona; elenco ospedali "nella zona"; Trilocale con "due divani letto in piu'".

## Fatti non dichiarati sul sito (verificare e, se veri, aggiungere)
- Piano, ascensore, parcheggio, metri quadri.
- Distanze da metro/funicolare/centro/attrazioni (quelle degli ospedali sono gia' in config) (la zona è descritta solo in modo generico).
- Wi-Fi: confermato in entrambi (26/12).
- Biancheria, prodotti di cortesia nel Trilocale, culle, animali, fumo, politica di cancellazione, cauzione, tassa di soggiorno.
- Numero di posti letto effettivo (Bilocale: il divano è un letto?).

## Tecnico
- ANTEPRIMA (GitHub Pages): il sito e' generato con PREVIEW attivo di default: noindex su ogni pagina, robots.txt `Disallow: /`, nessuna sitemap, percorsi relativi. URL anteprima preimpostato `https://intasca-srls.github.io/cavallino-apartments` (usato per canonical/hreflang/og:url).
- Messa in produzione: `PREVIEW=0 python -E -P strumenti/genera.py https://dominio-vero.it` (toglie noindex, scrive sitemap e robots con Allow).
- Ordine di rigenerazione: `strumenti/ottimizza.py`, poi `strumenti/extra.py` (hero ritagliato, immagini social, icone), poi `strumenti/genera.py`.
- Pubblicazione: `.github/workflows/pages.yml` pubblica solo `sito/` a ogni push su main (da abilitare in Settings > Pages > Source: GitHub Actions). La pagina 404 esiste solo in italiano.
- Comodita' non verificate con Lighthouse (non eseguito): pesi immagini, CSS unico e poco CSS bloccante controllati a mano.
- Il JSON-LD non contiene telefono, email, prezzi, valutazioni (non confermati).
- Nome del titolare e informativa privacy/cookie: far rivedere da un consulente prima di andare online (testo di impostazione standard, tempi di conservazione non quantificati).
- Foto: alt generici per stanza (non descrivono la singola inquadratura); se serve, rifinirli.
- Hosting da scegliere (sito statico: qualsiasi hosting va bene; il box prenotazione con API richiede CORS dal dominio del sito sul backend).

## Da verificare (24/12)
- Tempi in "Come muoversi" (metro, autobus, auto): calcolati sulle mappe, non provati sul posto.
- Navetta su richiesta, a pagamento: mete scritte sul sito aeroporto, stazione centrale, porto; prezzo da comunicare all'ospite.
