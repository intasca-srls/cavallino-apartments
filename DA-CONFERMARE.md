# Da confermare prima della pubblicazione

Tutti i valori vanno in `sito/js/config.js`. Finché un campo è vuoto, la parte del sito che lo usa resta nascosta (nessun segnaposto visibile).

## Dati del sito (config.js)
- `CIN_BLU`, `CIN_VERDE`: codici identificativi nazionali dei due alloggi (appaiono nel footer e nella pagina dell'appartamento).
- `PHONE`, `EMAIL`, `WHATSAPP` (solo cifre con prefisso, es. 39081...): senza almeno email o WhatsApp (o `API_BASE`) il box di prenotazione e i link "Prenota" spariscono.
- `OWNER_NAME`, `OWNER_ADDRESS`, `OWNER_VAT`, `PRIVACY_EMAIL`: titolare del trattamento per privacy/cookie.
- `PRICES.blu`, `PRICES.verde`: prezzo "da" a notte.
- `MAX_GUESTS.blu`, `MAX_GUESTS.verde`: ospiti massimi (Verde: probabile 6, da confermare). Valida anche il numero di ospiti nel modulo.
- `CHECKIN`, `CHECKOUT`: orari (compaiono nelle FAQ).
- `API_BASE`: indirizzo del backend InTasca 360 (vedi API-CONTRATTO.md).

## Frasi opzionali per ospedali/lunghi soggiorni (config.js, testo libero o {it,en}; vuote = non mostrate)
- `HOSPITAL_DISTANCES`: tempi a piedi/in auto dagli ospedali (Cardarelli, Policlinico Federico II, Monaldi, CTO, Pascale). Oggi il sito nomina gli ospedali come presenti nella zona, senza distanze.
- `FLEX_CHECKIN`, `LONG_STAY_DISCOUNT`, `RECEIPT_FOR_REIMBURSEMENT`, `MONTHLY_STAYS`: check-in flessibile, sconti lunghe permanenze, ricevuta/fattura per rimborsi, soggiorni mensili. Da confermare prima di scriverle.
- Indirizzo: Via Bernardo Cavallino 115/D (il civico 115 non e' in OpenStreetMap: la mappa mostra la via, senza segnaposto).
- Affermazioni sul sito da verificare: "Arenella (Rione Alto)" come zona; elenco degli ospedali "nella zona"; Wi-Fi solo nel Blu; Verde "due divani letto in piu'".

## Fatti non dichiarati sul sito (verificare e, se veri, aggiungere)
- Piano, ascensore, parcheggio, metri quadri.
- Distanze da metro/funicolare/centro/attrazioni (la zona è descritta solo in modo generico).
- Wi-Fi nell'Appartamento Verde (nelle foto compare solo il router del Blu): oggi è elencato solo per il Blu.
- Biancheria, prodotti di cortesia nel Verde, culle, animali, fumo, politica di cancellazione, cauzione, tassa di soggiorno.
- Numero di posti letto effettivo (Blu: il divano è un letto?).

## Tecnico
- Dominio: nel generatore e' preimpostato `https://www.cavallinoapartments.it` (canonical, Open Graph, sitemap, JSON-LD). Se e' diverso: `python -E -P strumenti/genera.py https://dominio-vero.it`.
- Il JSON-LD non contiene telefono, email, prezzi, valutazioni (non confermati).
- Nome del titolare e informativa privacy/cookie: far rivedere da un consulente prima di andare online (testo di impostazione standard, tempi di conservazione non quantificati).
- Foto: alt generici per stanza (non descrivono la singola inquadratura); se serve, rifinirli.
- Hosting da scegliere (sito statico: qualsiasi hosting va bene; il box prenotazione con API richiede CORS dal dominio del sito sul backend).
