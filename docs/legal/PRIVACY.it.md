# Informativa sulla privacy

Come Wildstyle tratta i dati personali, ai sensi del Regolamento generale sulla protezione dei dati (GDPR, Regolamento (UE) 2016/679) e del Codice in materia di protezione dei dati personali (D.Lgs. 196/2003).
In breve: Wildstyle è un insieme di file di colori, non invia nulla e l'autore non riceve alcun dato tramite esso. [English version](PRIVACY.md).

- 🟢 [In breve](#in-breve)
- 🧑 [Titolare del trattamento](#titolare-del-trattamento)
- 💻 [Cosa fa Wildstyle sul tuo computer](#cosa-fa-wildstyle-sul-tuo-computer)
- 📦 [Download e installazione](#download-e-installazione)
- 💬 [Quando contatti l'autore](#quando-contatti-lautore)
- ⚖️ [I tuoi diritti](#i-tuoi-diritti)
- 🧒 [Minori](#minori)
- 🔄 [Modifiche all'informativa](#modifiche-allinformativa)

Ultimo aggiornamento: 26 dicembre 2026, per la palette 1.0.0 e 77 port.

## In breve

- Wildstyle è fatto di file di temi: fogli di stile, colori, impostazioni, immagini e pochi piccoli script, come i prompt della shell. Non contiene strumenti di analisi, pubblicità, tracciamento, segnalazione dei crash né controlli degli aggiornamenti, e nessun port può caricare nulla dalla rete.
- Non ci sono account né cookie.
- L'app a cui applichi Wildstyle continua a trattare i tuoi dati come prima. Wildstyle cambia il suo aspetto, non ciò che fa con le tue note o i tuoi file.
- L'autore riceve dati personali solo se scegli di contattarlo, per esempio aprendo una segnalazione su GitHub.

## Titolare del trattamento

Wildstyle è scritto e mantenuto da **HexRelic**, persona fisica che pubblica il progetto con questo nome. Per i dati descritti in [Quando contatti l'autore](#quando-contatti-lautore), il titolare del trattamento è HexRelic.

Contatto per le richieste sulla privacy e per tutto ciò che è riservato: [roundish-old-comic@duck.com](mailto:roundish-old-comic@duck.com). Puoi anche usare la pagina GitHub del progetto, https://github.com/HexRelic/wildstyle, dove il modulo privato in **Security**, **Report a vulnerability** è letto solo dal manutentore.

Non c'è un responsabile della protezione dei dati: non è richiesto per un progetto che non tratta dati personali su larga scala (art. 37 GDPR).

## Cosa fa Wildstyle sul tuo computer

- **Il port per Obsidian** è un file CSS che Obsidian legge dalla cartella `.obsidian/themes/Wildstyle/` del tuo vault. Dice a Obsidian come disegnare l'interfaccia; non può leggere le tue note, eseguire codice o inviare nulla. Non contiene `@import`, `url()` né indirizzi di server, quindi usarlo non genera traffico di rete.
- **Gli altri port** sono temi e impostazioni che copi tu nelle cartelle delle tue app. Alcuni contengono codice, perché l'app lo richiede: i prompt della shell chiedono a git il nome del ramo corrente e te lo mostrano, il riquadro di Conky mostra sul tuo schermo il nome e il carico del computer, la schermata di blocco chiede la data, e i temi per SDDM e Plymouth disegnano il campo della password, mentre sono SDDM e Plymouth a gestire ciò che scrivi. Nessuno di essi conserva dati o si collega alla rete. L'elenco è in [SECURITY.md](../../SECURITY.md).
- **I file della palette** (`palette.json`, `blends.json`, `wildstyle.css`, le palette per GIMP) sono elenchi di colori che copi tu in altri strumenti.
- **Lo strumento della palette** (`tools/palette.py`) si avvia solo quando lo lanci tu. Legge `palette.json`, scrive file dentro la cartella del repository e non si collega mai alla rete.

I font indicati dai port vengono cercati sul tuo sistema; non si scarica nulla. Per rimuovere un port, scegli un altro tema, poi cancella i suoi file e le righe che hai aggiunto per usarlo.

## Download e installazione

Wildstyle si ottiene da GitHub, clonando il repository o scaricandolo come zip. GitHub vede la richiesta (compreso il tuo indirizzo IP) e la tratta secondo la propria [informativa](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement). L'autore vede solo i dati aggregati che GitHub mostra ai proprietari dei repository, come il numero di clonazioni e di visite, mai chi sei.

Wildstyle può arrivarti anche da altri canali, che trattano i dati secondo le proprie informative:

- il catalogo dei temi della community di Obsidian, se il port per Obsidian vi è elencato: Obsidian scarica il tema da GitHub quando lo installi o lo aggiorni;
- LinuxRicer, che include il tema per Obsidian e la palette. Vedi l'informativa sulla privacy di LinuxRicer.

## Quando contatti l'autore

Se scrivi all'autore per email, oppure apri una segnalazione, commenti, invii una pull request o una segnalazione privata su GitHub, l'autore riceve ciò che scegli di inviare: il tuo indirizzo email o il tuo nome utente e profilo GitHub, il testo ed eventuali allegati (per esempio uno screenshot).

- **Finalità:** risponderti, correggere i problemi, conservare la storia dello sviluppo del progetto.
- **Base giuridica:** il legittimo interesse dell'autore a mantenere il progetto e a rispondere a chi lo usa (art. 6, par. 1, lett. f GDPR). Non sei obbligato a fornire nulla; senza queste informazioni l'autore semplicemente non può risponderti.
- **Chi altro li vede:** segnalazioni, commenti e pull request sono pubblici su GitHub. Le segnalazioni private sono visibili solo al manutentore. GitHub, Inc. ospita il progetto e tratta questi dati come titolare autonomo secondo la propria [informativa](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement), compresi i trasferimenti al di fuori dello Spazio economico europeo con le garanzie lì descritte. Le email passano dal servizio di inoltro DuckDuckGo Email Protection, che non le conserva, fino alla casella privata dell'autore; i fornitori di posta coinvolti trattano i messaggi solo per recapitarli e conservarli. L'autore non vende né comunica i tuoi dati ad altri.
- **Per quanto tempo:** segnalazioni e pull request pubbliche restano nella storia del progetto finché il progetto esiste. Le email e le segnalazioni private sono cancellate quando non servono più a gestire la questione, al più tardi due anni dopo la chiusura. Puoi chiedere in qualsiasi momento la rimozione dei tuoi dati (vedi [I tuoi diritti](#i-tuoi-diritti)); puoi anche modificare o eliminare da solo i tuoi commenti su GitHub.

Gli screenshot di un'app con il tema possono mostrare titoli di note, nomi di file o il tuo nome utente. Controllali prima di allegarli a una segnalazione pubblica.

Non vengono prese decisioni automatizzate né effettuata profilazione.

## I tuoi diritti

Ai sensi degli articoli da 15 a 22 GDPR puoi chiedere all'autore l'accesso ai tuoi dati personali, la rettifica o la cancellazione, la limitazione del trattamento, la portabilità, e puoi opporti al trattamento basato sul legittimo interesse. Scrivi a [roundish-old-comic@duck.com](mailto:roundish-old-comic@duck.com) (oppure usa i canali indicati in [Titolare del trattamento](#titolare-del-trattamento)). L'autore può chiederti informazioni per verificare la tua identità quando servono a capire quali dati sono tuoi. Riceverai risposta entro un mese, prorogabile di altri due mesi per le richieste complesse (art. 12 GDPR). Le richieste sono gratuite.

Poiché Wildstyle non invia nulla, l'autore non ha dati su come lo usi.

Hai inoltre il diritto di proporre reclamo a un'autorità di controllo (art. 77 GDPR): in Italia il Garante per la protezione dei dati personali, https://www.garanteprivacy.it, oppure l'autorità del Paese dell'UE in cui vivi o lavori.

## Minori

Wildstyle non raccoglie dati personali di nessuno, minori compresi. Il contatto con l'autore avviene su GitHub, che prevede una propria età minima.

## Modifiche all'informativa

Se un giorno cambiasse il modo in cui Wildstyle tratta i dati, questa informativa verrà aggiornata prima del rilascio della modifica, con una nuova data in alto. La storia completa del testo è nel repository git del progetto.

In caso di differenze tra la versione italiana e quella inglese, prevale la versione italiana.
