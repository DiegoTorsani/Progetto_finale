# Documento dei Requisiti – Torsani E-commerce

## 1. Introduzione

### 1.1 Scopo del documento

Lo scopo di questo documento è:
- descrivere in modo chiaro il prodotto **Torsani E-commerce** che si intende realizzare;
- raccogliere i requisiti funzionali e non funzionali del sistema;
- fornire una prima progettazione concettuale tramite diagrammi ER, UML e casi d'uso;
- definire una roadmap di lavoro con milestone e attività principali.

### 1.2 Contesto

Il progetto nasce nell'ambito del quinto anno del corso di informatica. L'obiettivo è realizzare un'applicazione web completa con backend in **Python/Flask** e database relazionale **SQLite**, rispettando i seguenti criteri tecnici:
- gestione dati persistente tramite database;
- interfaccia web con visualizzazione dinamica lato server (Jinja2);
- organizzazione del codice con pattern **Blueprint** per separare le route e pattern **Repository** per separare la logica di accesso ai dati;
- relazioni tra più tabelle nel database.

Il progetto può essere eseguito localmente tramite ambiente virtuale Python ed è versionato su GitHub.

### 1.3 Tema d'esempio

Tema scelto per il progetto: **Torsani E-commerce**.

Torsani E-commerce è un'applicazione web che permette agli utenti di acquistare online prodotti di macelleria come carne fresca, salumi, insaccati e altri articoli correlati. Gli utenti possono registrarsi, sfogliare il catalogo prodotti, aggiungere articoli al carrello, effettuare ordini e gestire il proprio account. L'applicazione include un sistema di autenticazione per associare gli acquisti a un account utente specifico.

## 2. Obiettivi generali

- Permettere la **registrazione e autenticazione degli utenti** con account personali.
- Fornire un **catalogo prodotti** organizzato per categorie, con descrizioni, prezzi e immagini.
- Consentire la **gestione del carrello** per aggiungere, modificare e rimuovere prodotti prima dell'acquisto.
- Supportare il **processo di checkout** con calcolo automatico del totale, applicazione di sconti e conferma dell'ordine.
- Gestire gli **ordini** con stato e storico degli acquisti per ogni utente.
- Utilizzare template predefiniti per le pagine web principali, come home, catalogo, carrello e profilo utente.
- Fornire un'interfaccia web semplice e accessibile, ottimizzata per dispositivi mobili.
- Strutturare il codice in modo modulare e manutenibile tramite Blueprint e Repository.

## 3. Stakeholder e attori

| Stakeholder | Ruolo | Interesse |
| --- | --- | --- |
| Studente | Sviluppatore | Realizzare il progetto rispettando i requisiti |
| Docente | Valutatore | Verificare correttezza tecnica e completezza |
| Utente finale | Cliente | Usare l'app per consultare prodotti e acquistare |

### Attori principali

- `Visitatore`
- `Utente autenticato`
- `Amministratore`

## 4. Requisiti funzionali

### 4.1 Requisiti principali

1. Registrazione e login.
2. Visualizzazione del catalogo prodotti per categoria.
3. Visualizzazione del dettaglio di ogni prodotto con immagini, descrizione e prezzo.
4. Ricerca e filtro dei prodotti per categoria, prezzo o tipologia.
5. Aggiunta di prodotti al carrello.
6. Modifica delle quantità e rimozione degli articoli dal carrello.
7. Creazione dell'ordine a partire dal carrello.
8. Visualizzazione dello storico ordini dell'utente.
9. Aggiornamento dello stato degli ordini da parte dell'amministratore.
10. Modifica del profilo utente con dati personali e indirizzo di consegna.

### 4.2 User stories

- Come **utente**, voglio registrarmi e accedere affinché i miei acquisti siano associati al mio account.
- Come **utente**, voglio navigare nel catalogo in modo da trovare rapidamente i prodotti che mi interessano.
- Come **utente autenticato**, voglio aggiungere prodotti al carrello per prepararne l'acquisto.
- Come **utente autenticato**, voglio completare un ordine per acquistare i prodotti selezionati.
- Come **amministratore**, voglio aggiornare lo stato degli ordini per gestire correttamente la spedizione.

## 5. Requisiti non funzionali

- L'app deve avere un'interfaccia semplice e chiara.
- Il login deve essere protetto con hashing delle password.
- Il backend deve usare un database relazionale, ad esempio SQLite.
- Il codice deve essere organizzato con Blueprint e repository pattern.
- Deve essere possibile eseguire il progetto localmente con un ambiente virtuale Python.
- I dati devono essere persistenti tra una sessione e l'altra.

## 6. Casi d'uso

### 6.1 Casi d'uso essenziali

1. `Registrazione utente`
2. `Login`
3. `Visualizza catalogo prodotti`
4. `Visualizza dettaglio prodotto`
5. `Aggiungi al carrello`
6. `Effettua checkout`
7. `Visualizza storico ordini`

### 6.2 Descrizione semplificata dei casi d'uso

- **Registrazione utente**: il visitatore inserisce nome, email e password; il sistema crea un account e apre la sessione.
- **Login**: l'utente inserisce email e password; il sistema verifica le credenziali e apre la sessione.
- **Visualizza catalogo prodotti**: il visitatore o l'utente autenticato vede l'elenco dei prodotti disponibili.
- **Visualizza dettaglio prodotto**: l'utente seleziona un prodotto dall'elenco e legge descrizione, prezzo e disponibilità.
- **Aggiungi al carrello**: l'utente autenticato seleziona un prodotto e lo inserisce nel carrello con una quantità definita.
- **Effettua checkout**: l'utente autenticato conferma il carrello; il sistema calcola il totale e crea l'ordine.
- **Visualizza storico ordini**: l'utente autenticato consulta gli ordini effettuati in precedenza.

### 6.3 Relazioni tra casi d'uso: include ed extend

In un diagramma dei casi d'uso si usano due tipi di relazioni aggiuntive:

- `<<include>>`: rappresenta un comportamento obbligatorio riutilizzabile.
- `<<extend>>`: rappresenta un comportamento opzionale o alternativo che si aggiunge al caso d'uso base solo in certe condizioni.

I casi d'uso non devono essere confusi con i rapporti tra attori. Nel nostro esempio, `Utente autenticato` è un attore specializzato di `Visitatore`: l'utente può fare tutto ciò che può fare un visitatore, più alcune azioni aggiuntive. Questo si modella con una generalizzazione tra attori, non con `include` o `extend`.

Per questo progetto, le relazioni principali sono:

- `Aggiungi al carrello` `<<include>>` `Verifica autenticazione`
- `Effettua checkout` `<<include>>` `Calcola totale ordine`

Esempi di `extend`:

- `Sconto applicato` `<<extend>>` `Effettua checkout`: lo sconto si applica solo se l'ordine rispetta certe condizioni.
- `Modifica quantità carrello` `<<extend>>` `Aggiungi al carrello`: la modifica della quantità è un'azione opzionale che avviene durante la revisione del carrello.

### 6.4 Diagramma dei casi d'uso

Il diagramma dei casi d'uso può essere realizzato come immagine a partire da un file PlantUML oppure come diagramma separato nella documentazione del progetto.

## 7. Glossario dei termini

- `Prodotto`: articolo venduto nel negozio online, con prezzo, descrizione e disponibilità.
- `Categoria`: raggruppamento di prodotti omogenei, come carne fresca o salumi.
- `Carrello`: elenco temporaneo dei prodotti selezionati dall'utente prima dell'acquisto.
- `Ordine`: acquisto confermato da un utente registrato.
- `Utente`: account registrato che può gestire carrello, ordini e profilo.

## 8. Pianificazione e milestone

Questa sezione descrive la sequenza di lavoro del progetto, con tre fasi principali:

- Analisi: definire i requisiti, i casi d'uso e i modelli concettuali.
- Sviluppo: realizzare le funzionalità principali, l'interfaccia e la gestione dati.
- Rifinitura: testare, correggere e preparare la consegna.

Nella fase di analisi si producono gli schemi ER e UML; questi documenti aiutano a progettare il database e le classi prima di scrivere il codice.

Un possibile piano di lavoro su 5 settimane:

| Settimana | Attività |
| --- | --- |
| 1 | Analisi dei requisiti, scelta del tema, disegno ER e UML, preparazione ambiente di lavoro |
| 2 | Configurazione Flask, sistema di autenticazione, gestione utenti |
| 3 | Implementazione catalogo prodotti e carrello |
| 4 | Checkout, ordini e storico acquisti |
| 5 | Testing, correzioni bug, documentazione, preparazione consegna GitHub |

### 8.1 Gantt semplificato

```mermaid
gantt
	dateFormat  YYYY-MM-DD
	title Piano di progetto esempio
	section Analisi
	Requisiti e schema ER         :a1, 2026-04-15, 5d
	Diagramma UML                 :a2, after a1, 3d
	section Sviluppo
	Autenticazione utente         :b1, after a2, 5d
	Catalogo e carrello           :b2, after b1, 6d
	Checkout e ordini             :b3, after b2, 4d
	Profilo utente                :b4, after b3, 3d
	section Rifinitura
	Test e documentazione         :c1, after b4, 4d
	Consegna su GitHub            :c2, after c1, 2d
```

> Il Gantt è uno strumento utile per pianificare, ma in classe può bastare anche una tabella di milestone.

## 9. Entità e relazioni (schema ER)

Di seguito un esempio di schema concettuale. Questo diagramma aiuta a capire le tabelle principali e i loro legami.

```mermaid
erDiagram
	UTENTE {
		int id PK
		string nome
		string email
		string password_hash
		string indirizzo
		datetime data_creazione
	}
	CATEGORIA {
		int id PK
		string nome
	}
	PRODOTTO {
		int id PK
		string nome
		string descrizione
		decimal prezzo
		int quantita_disponibile
		string immagine_url
		int categoria_id FK
	}
	CARRELLO {
		int id PK
		int utente_id FK
		int prodotto_id FK
		int quantita
	}
	ORDINE {
		int id PK
		int utente_id FK
		datetime data_ordine
		decimal totale
		string stato
	}
	ORDINE_PRODOTTO {
		int ordine_id FK
		int prodotto_id FK
		int quantita
		decimal prezzo_unitario
	}

	CATEGORIA ||--o{ PRODOTTO : contiene
	UTENTE ||--o{ CARRELLO : possiede
	PRODOTTO ||--o{ CARRELLO : inserito_in
	UTENTE ||--o{ ORDINE : effettua
	ORDINE ||--o{ ORDINE_PRODOTTO : include
	PRODOTTO ||--o{ ORDINE_PRODOTTO : venduto_come
```

> Questo ER è utile per la fase di progettazione, ma può essere adattato in base alle scelte implementative del progetto.

## 10. Diagramma UML delle classi

Di seguito un esempio semplificato di diagramma delle classi che mostra le classi principali del dominio dell'app.

```mermaid
classDiagram
	class Utente {
		+int id
		+string nome
		+string email
		+string password_hash
		+string indirizzo
		+datetime data_creazione
		+login(password)
		+logout()
		+isPasswordValida(password)
	}
	class Prodotto {
		+int id
		+string nome
		+string descrizione
		+decimal prezzo
		+int quantita_disponibile
		+string immagine_url
		+int categoria_id
	}
	class Categoria {
		+int id
		+string nome
	}
	class CarrelloItem {
		+int id
		+int utente_id
		+int prodotto_id
		+int quantita
		+aggiornaQuantita(nuovaQuantita)
	}
	class Ordine {
		+int id
		+int utente_id
		+datetime data_ordine
		+decimal totale
		+string stato
		+calcolaTotale()
		+aggiornaStato(stato)
	}
	class OrdineProdotto {
		+int ordine_id
		+int prodotto_id
		+int quantita
		+decimal prezzo_unitario
	}

	Categoria "1" -- "*" Prodotto : contiene
	Utente "1" -- "*" CarrelloItem : possiede
	Prodotto "1" -- "*" CarrelloItem : presente_in
	Utente "1" -- "*" Ordine : effettua
	Ordine "1" -- "*" OrdineProdotto : include
	Prodotto "1" -- "*" OrdineProdotto : venduto_come
```

> Il diagramma UML aiuta a capire le classi principali del dominio. Le classi di servizio e accesso ai dati, come repository e blueprint, possono essere aggiunte se si vuole rappresentare l'architettura applicativa.

## 11. Suggerimenti per la consegna

- Caricare il progetto su GitHub con una struttura chiara.
- Tenere un file `README.md` con istruzioni di installazione e uso.
- Usare `.gitignore` per escludere `__pycache__`, `.venv` e `instance/`.
- Includere i diagrammi di progetto se sono stati realizzati.
- Fare commit frequenti e significativi.