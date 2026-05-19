# Torsani Angelo & Figli — E-commerce

Sito di vendita online per la macelleria e gastronomia **Torsani Angelo & Figli** di Rimini (Via San Giovanni 30, tel. 0541 612014). Progetto scolastico realizzato con Python/Flask.

---

## Cosa fa il sito

Il sito permette ai clienti di sfogliare il catalogo prodotti (carni fresche, salumi, pasta fresca, ragù, formaggi e altro), aggiungere articoli al carrello e completare l'acquisto tramite pagamento online con Stripe. Esiste anche un pannello admin per gestire ordini e prodotti.

**Funzionalità principali:**
- Catalogo con 70 prodotti divisi in 8 categorie, filtrabile per categoria
- Carrello persistente (sessione utente)
- Registrazione e login utenti
- Checkout con indirizzo di consegna (gli indirizzi usati vengono salvati per usi futuri)
- Pagamento tramite Stripe Checkout (modalità hosted)
- Storico ordini nel profilo utente
- Pannello amministratore: gestione ordini, prodotti, aggiunta nuovo prodotto
- Interfaccia in tre lingue: Italiano, English, Español

---

## Tech stack

| Componente | Tecnologia |
|---|---|
| Backend | Python 3.12 + Flask 3.1 |
| Database | SQLite + Flask-SQLAlchemy |
| Autenticazione | Flask-Login |
| Pagamenti | Stripe Checkout Sessions |
| Frontend | Bootstrap 5 + Bootstrap Icons |
| Internazionalizzazione | Sistema i18n personalizzato (IT/EN/ES) |

---

## Installazione e avvio

```bash
# 1. Clona il repository
git clone https://github.com/DiegoTorsani/Progetto_finale.git
cd Progetto_finale

# 2. Crea e attiva il virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# 3. Installa le dipendenze
pip install -r requirements.txt

# 4. Configura le variabili d'ambiente
cp .env.example .env
# Apri .env e inserisci le chiavi Stripe (opzionale per testare senza pagamenti)

# 5. Popola il database con i prodotti di esempio
python seed.py

# 6. Avvia il server
flask run
```

Apri il browser su `http://127.0.0.1:5000`.

---

## Credenziali di accesso predefinite

| Ruolo | Email | Password |
|---|---|---|
| Admin | admin@torsani.it | admin123 |
| Utente demo | mario@email.it | demo123 |

> Il pannello admin è raggiungibile su `/admin`.

---

## Struttura del progetto

```
Progetto_finale/
├── app/
│   ├── blueprints/          # Route divise per area (auth, catalog, cart, orders, profile, admin)
│   ├── models/              # Modelli SQLAlchemy (User, Product, Category, Order, ...)
│   ├── repositories/        # Pattern Repository per l'accesso ai dati
│   ├── templates/           # Template Jinja2 (base.html + per blueprint)
│   ├── static/              # CSS, JS, immagini statiche
│   ├── i18n.py              # Dizionari di traduzione IT/EN/ES
│   └── __init__.py          # Factory dell'app, registrazione blueprint
├── instance/                # Database SQLite (generato automaticamente, non in git)
├── seed.py                  # Script per popolare il database con prodotti e utenti
├── config.py                # Configurazione dell'app (legge da .env)
├── .env.example             # Template variabili d'ambiente
└── requirements.txt         # Dipendenze Python
```

---

## Pagamenti Stripe (test)

Per testare il pagamento senza addebitare denaro reale, inserisci nel file `.env` le chiavi **test** di Stripe (che iniziano con `sk_test_` e `pk_test_`). Usa il numero di carta di test `4242 4242 4242 4242` con qualsiasi data futura e CVC.

---

## Note

Progetto scolastico — non destinato alla produzione. Il database e i file `.env` sono esclusi dal repository tramite `.gitignore`.
