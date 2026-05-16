"""
Popola il database con dati di esempio.
Eseguire con: python seed.py
"""
from app import create_app
from app.extensions import db
from app.models.user import User
from app.models.category import Categoria
from app.models.product import Prodotto

app = create_app()

CATEGORIE = [
    {'nome': 'Carne Fresca',  'descrizione': 'Carne fresca selezionata ogni giorno',   'icona': '🥩'},
    {'nome': 'Salumi',        'descrizione': 'Salumi artigianali di alta qualità',      'icona': '🍖'},
    {'nome': 'Insaccati',     'descrizione': 'Salsicce e insaccati tradizionali',       'icona': '🌭'},
    {'nome': 'Macinati',      'descrizione': 'Carne macinata fresca ogni giorno',       'icona': '🫙'},
    {'nome': 'Marinati',      'descrizione': 'Pronti da cuocere, già marinati',         'icona': '🍋'},
]

PRODOTTI = [
    # Carne Fresca
    {'nome': 'Bistecca di Manzo T-Bone', 'descrizione': 'Bistecca T-Bone di manzo di prima scelta, perfetta per la griglia. Stagionatura minima 21 giorni.', 'prezzo': 18.90, 'quantita': 25, 'categoria': 'Carne Fresca', 'evidenza': True},
    {'nome': 'Costine di Maiale',        'descrizione': 'Costine di maiale ideali per barbecue o al forno. Carne tenera e saporita.', 'prezzo': 8.50, 'quantita': 40, 'categoria': 'Carne Fresca', 'evidenza': False},
    {'nome': 'Petto di Pollo',           'descrizione': 'Petto di pollo fresco, da allevamento a terra. Ideale per ricette leggere.', 'prezzo': 6.90, 'quantita': 60, 'categoria': 'Carne Fresca', 'evidenza': False},
    {'nome': 'Agnello alla Scottadito',  'descrizione': 'Costolette di agnello giovane, dalla carne delicata e profumata.', 'prezzo': 14.50, 'quantita': 20, 'categoria': 'Carne Fresca', 'evidenza': True},
    {'nome': 'Stinco di Vitello',        'descrizione': 'Stinco di vitello intero, ideale per cotture lente in umido.', 'prezzo': 12.00, 'quantita': 15, 'categoria': 'Carne Fresca', 'evidenza': False},
    # Salumi
    {'nome': 'Prosciutto Crudo DOP',     'descrizione': 'Prosciutto crudo stagionato 24 mesi. Affettato al momento.', 'prezzo': 22.50, 'quantita': 30, 'categoria': 'Salumi', 'evidenza': True},
    {'nome': 'Salame Milano Artigianale','descrizione': 'Salame Milano preparato con ricetta tradizionale. Stagionatura 3 mesi.', 'prezzo': 16.00, 'quantita': 25, 'categoria': 'Salumi', 'evidenza': False},
    {'nome': 'Coppa di Testa',           'descrizione': 'Coppa di testa artigianale con spezie naturali. Tradizione italiana.', 'prezzo': 10.50, 'quantita': 20, 'categoria': 'Salumi', 'evidenza': False},
    {'nome': 'Mortadella Bologna IGP',   'descrizione': 'Mortadella artigianale con pistacchi. Produzione artigianale locale.', 'prezzo': 9.80, 'quantita': 35, 'categoria': 'Salumi', 'evidenza': True},
    # Insaccati
    {'nome': 'Salsiccia Toscana',        'descrizione': 'Salsiccia fresca preparata con carne di maiale e spezie. Ideale alla griglia.', 'prezzo': 7.50, 'quantita': 50, 'categoria': 'Insaccati', 'evidenza': True},
    {'nome': 'Luganega',                 'descrizione': 'Salsiccia lunga tipica lombarda, ottima con polenta o al forno.', 'prezzo': 6.90, 'quantita': 45, 'categoria': 'Insaccati', 'evidenza': False},
    {'nome': 'Nduja Calabrese',          'descrizione': 'Nduja spalmabile piccante della Calabria. Prodotto artigianale autentico.', 'prezzo': 11.00, 'quantita': 30, 'categoria': 'Insaccati', 'evidenza': False},
    # Macinati
    {'nome': 'Macinato di Manzo',        'descrizione': 'Macinato di manzo fresco, preparato al momento. Ideale per ragù e polpette.', 'prezzo': 9.50, 'quantita': 40, 'categoria': 'Macinati', 'evidenza': False},
    {'nome': 'Macinato Misto',           'descrizione': 'Mix di manzo e maiale macinato, perfetto per sughi e ripieni.', 'prezzo': 8.00, 'quantita': 40, 'categoria': 'Macinati', 'evidenza': False},
    # Marinati
    {'nome': 'Spiedini Misti Marinati',  'descrizione': 'Spiedini con carne di maiale e manzo, marinati in erbe aromatiche e limone.', 'prezzo': 10.50, 'quantita': 25, 'categoria': 'Marinati', 'evidenza': True},
    {'nome': 'Tagliata Marinata al Rosmarino', 'descrizione': 'Tagliata di manzo marinata con rosmarino, aglio e olio EVO.', 'prezzo': 15.00, 'quantita': 20, 'categoria': 'Marinati', 'evidenza': False},
]


def seed():
    with app.app_context():
        print('Pulizia database...')
        db.drop_all()
        db.create_all()

        print('Creazione categorie...')
        cat_map = {}
        for c in CATEGORIE:
            cat = Categoria(nome=c['nome'], descrizione=c['descrizione'], icona=c['icona'])
            db.session.add(cat)
            db.session.flush()
            cat_map[c['nome']] = cat.id

        print('Creazione prodotti...')
        for p in PRODOTTI:
            prod = Prodotto(
                nome=p['nome'],
                descrizione=p['descrizione'],
                prezzo=p['prezzo'],
                quantita_disponibile=p['quantita'],
                categoria_id=cat_map[p['categoria']],
                in_evidenza=p['evidenza']
            )
            db.session.add(prod)

        print('Creazione utente admin...')
        admin = User(nome='Admin Torsani', email='admin@torsani.it', is_admin=True)
        admin.set_password('admin123')
        db.session.add(admin)

        print('Creazione utente demo...')
        demo = User(nome='Mario Rossi', email='mario@email.it',
                    indirizzo='Via Roma 1, Milano, 20100')
        demo.set_password('demo123')
        db.session.add(demo)

        db.session.commit()
        print('\nDatabase popolato con successo!')
        print('  Admin  : admin@torsani.it  /  admin123')
        print('  Demo   : mario@email.it    /  demo123')


if __name__ == '__main__':
    seed()
