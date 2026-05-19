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

# Unsplash image URLs (free to use, no attribution required)
IMG = {
    # Salumi e affettati
    'prosciutto':    'https://plus.unsplash.com/premium_photo-1723600992810-f240a1b9ff2f?w=600&q=80&fit=crop',
    'salami_board':  'https://images.unsplash.com/photo-1768758922609-fd805f703507?w=600&q=80&fit=crop',
    'salami_dark':   'https://images.unsplash.com/photo-1768758923759-bb572a8857ee?w=600&q=80&fit=crop',
    'salami_sauce':  'https://images.unsplash.com/photo-1768758922235-744d7342683a?w=600&q=80&fit=crop',
    'sliced_meat':   'https://images.unsplash.com/photo-1620578504566-6d883f9aaddb?w=600&q=80&fit=crop',
    'sausage':       'https://images.unsplash.com/photo-1685798830559-fcdda5b0915d?w=600&q=80&fit=crop',
    # Carni fresche
    'lamb':          'https://images.unsplash.com/photo-1692106914421-e04e1066bd62?w=600&q=80&fit=crop',
    'steak':         'https://plus.unsplash.com/premium_photo-1723507248047-ac349d6738b2?w=600&q=80&fit=crop',
    'raw_meat':      'https://images.unsplash.com/photo-1603048297172-c92544798d5a?w=600&q=80&fit=crop',
    'hamburger':     'https://plus.unsplash.com/premium_photo-1776314512497-31a76cbfa448?w=600&q=80&fit=crop',
    'roasted_meat':  'https://images.unsplash.com/photo-1630444249787-11c13e802152?w=600&q=80&fit=crop',
    # Pasta fresca
    'fresh_pasta':   'https://images.unsplash.com/photo-1692640911594-d6d8da5e05a2?w=600&q=80&fit=crop',
    'stuffed_pasta': 'https://images.unsplash.com/photo-1665761543682-6305ccc5398b?w=600&q=80&fit=crop',
    'gnocchi':       'https://plus.unsplash.com/premium_photo-1661677213294-529bbb8ce5d7?w=600&q=80&fit=crop',
    'lasagna':       'https://plus.unsplash.com/premium_photo-1671547330493-b07d377085ca?w=600&q=80&fit=crop',
    'lasagna2':      'https://images.unsplash.com/photo-1511640372071-29793e8abbf2?w=600&q=80&fit=crop',
    'pasta_pile':    'https://plus.unsplash.com/premium_photo-1726001347054-89fcc712bc3b?w=600&q=80&fit=crop',
    # Ragu e sughi
    'bolognese':     'https://images.unsplash.com/photo-1598866594230-a7c12756260f?w=600&q=80&fit=crop',
    'bolognese2':    'https://plus.unsplash.com/premium_photo-1677000666741-17c3c57139a2?w=600&q=80&fit=crop',
    'seafood_pasta': 'https://plus.unsplash.com/premium_photo-1661445014453-784cd6c59ac8?w=600&q=80&fit=crop',
    'broth':         'https://plus.unsplash.com/premium_photo-1675707499423-c09ed0d084c6?w=600&q=80&fit=crop',
    # Piada
    'piadina':       'https://plus.unsplash.com/premium_photo-1675382377431-d0e28a0e87da?w=600&q=80&fit=crop',
    # Formaggi
    'pecorino':      'https://images.unsplash.com/photo-1655662844300-e59c3d2e7587?w=600&q=80&fit=crop',
    'parmigiano':    'https://images.unsplash.com/photo-1654184750621-1110fe5afcdc?w=600&q=80&fit=crop',
    # Piatti pronti
    'italian_dish':  'https://images.unsplash.com/photo-1629213911949-471e4063a566?w=600&q=80&fit=crop',
    'ravioli':       'https://plus.unsplash.com/premium_photo-1701013639123-f623ed37e299?w=600&q=80&fit=crop',
}

CATEGORIE = [
    {'nome': 'Salumi e Affettati', 'descrizione': 'Salumi artigianali e affettati di alta qualita',      'icona': '🍖'},
    {'nome': 'Carni Fresche',      'descrizione': 'Carni fresche selezionate ogni giorno',               'icona': '🥩'},
    {'nome': 'Pasta Fresca',       'descrizione': 'Pasta fresca artigianale preparata ogni giorno',      'icona': '🍝'},
    {'nome': 'Pasta Surgelata',    'descrizione': 'Pasta surgelata e pronti da cuocere',                 'icona': '❄️'},
    {'nome': 'Ragu e Sughi',       'descrizione': 'Ragu artigianali e sughi pronti surgelati',           'icona': '🥘'},
    {'nome': 'Piada e Crescioni',  'descrizione': 'Piadina romagnola e crescioni artigianali',           'icona': '🫓'},
    {'nome': 'Formaggi',           'descrizione': 'Formaggi italiani selezionati',                       'icona': '🧀'},
    {'nome': 'Piatti Pronti',      'descrizione': 'Piatti pronti e specialita pronte da scaldare',       'icona': '🍱'},
]

# fmt: off
PRODOTTI = [
    # ── SALUMI E AFFETTATI ───────────────────────────────────────────────────
    {'nome': 'Prosciutto di Parma DOP',
     'desc': 'Prosciutto crudo di Parma stagionato 24 mesi, da coscia di suino italiano. Dolce e profumato, affettato al momento. Prezzo per 100g.',
     'prezzo': 2.90, 'q': 50, 'cat': 'Salumi e Affettati', 'ev': True,  'img': 'prosciutto'},
    {'nome': 'Prosciutto San Daniele DOP',
     'desc': 'Prosciutto crudo San Daniele da coscia di suino e sale. Stagionatura minima 13 mesi, aroma delicato. Prezzo per 100g.',
     'prezzo': 3.10, 'q': 40, 'cat': 'Salumi e Affettati', 'ev': False, 'img': 'prosciutto'},
    {'nome': 'Bresaola',
     'desc': 'Bresaola di bovino italiano, stagionata con sale e spezie. Carne magra, delicata e profumata. Prezzo per 100g.',
     'prezzo': 3.20, 'q': 35, 'cat': 'Salumi e Affettati', 'ev': True,  'img': 'sliced_meat'},
    {'nome': 'Salame Abruzzese',
     'desc': 'Salame di suino 97% con spezie tradizionali abruzzesi. Stagionatura artigianale, sapore deciso. Prezzo per 100g.',
     'prezzo': 2.20, 'q': 60, 'cat': 'Salumi e Affettati', 'ev': False, 'img': 'salami_board'},
    {'nome': 'Salame Romagnolo',
     'desc': 'Classico salame romagnolo di suino 97%, stagionatura lenta con ricetta tradizionale. Prezzo per 100g.',
     'prezzo': 2.20, 'q': 60, 'cat': 'Salumi e Affettati', 'ev': False, 'img': 'salami_sauce'},
    {'nome': 'Salame Piccante',
     'desc': 'Salame di suino con peperoncino, spezie e budello naturale. Sapore intenso e persistente. Prezzo per 100g.',
     'prezzo': 2.40, 'q': 45, 'cat': 'Salumi e Affettati', 'ev': True,  'img': 'salami_dark'},
    {'nome': 'Coppa Stagionata',
     'desc': 'Coppa di suino stagionata con sale e spezie. Taglio pregiato dalla capocollo, morbida e saporita. Prezzo per 100g.',
     'prezzo': 2.00, 'q': 40, 'cat': 'Salumi e Affettati', 'ev': False, 'img': 'sliced_meat'},
    {'nome': 'Culaccino Stagionato',
     'desc': 'Culaccino romagnolo di suino stagionato con sale e spezie, budello naturale. Produzione artigianale. Prezzo per 100g.',
     'prezzo': 2.00, 'q': 40, 'cat': 'Salumi e Affettati', 'ev': False, 'img': 'sliced_meat'},
    {'nome': 'Pancetta Stagionata',
     'desc': 'Pancetta di suino stagionata con sale e spezie. Ideale per soffritti, carbonara e pasta. Prezzo per 100g.',
     'prezzo': 1.70, 'q': 50, 'cat': 'Salumi e Affettati', 'ev': False, 'img': 'salami_board'},
    {'nome': 'Guanciale Stagionato',
     'desc': 'Guanciale di suino stagionato, grasso pregiato dal sapore intenso. Indispensabile per carbonara e amatriciana. Prezzo per 100g.',
     'prezzo': 1.80, 'q': 45, 'cat': 'Salumi e Affettati', 'ev': True,  'img': 'sliced_meat'},
    {'nome': 'Guanciale a Cubetti',
     'desc': 'Guanciale di suino tagliato a cubetti, pronto per la padella. Ideale per condire pasta e risotti. Confezione da 200g.',
     'prezzo': 3.90, 'q': 40, 'cat': 'Salumi e Affettati', 'ev': False, 'img': 'sliced_meat'},
    {'nome': 'Mortadella',
     'desc': 'Mortadella artigianale di suino con spezie naturali, cotta lentamente. Consistenza morbida e sapore autentico. Prezzo per 100g.',
     'prezzo': 1.50, 'q': 60, 'cat': 'Salumi e Affettati', 'ev': True,  'img': 'salami_dark'},
    {'nome': 'Salsiccia Stagionata',
     'desc': 'Salsiccia di suino 97% stagionata in luogo fresco e asciutto. Speziata con ricetta tradizionale. Prezzo per 100g.',
     'prezzo': 1.90, 'q': 50, 'cat': 'Salumi e Affettati', 'ev': False, 'img': 'sausage'},
    {'nome': 'Lardo Stagionato',
     'desc': 'Lardo di suino stagionato, con sale e spezie. Grasso pregiato dal profumo intenso. Ideale su pane caldo. Prezzo per 100g.',
     'prezzo': 1.50, 'q': 35, 'cat': 'Salumi e Affettati', 'ev': False, 'img': 'sliced_meat'},
    {'nome': 'Wurstel',
     'desc': 'Wurstel di suino 96% con aromi naturali, origine Italia. Ideali alla griglia o bolliti. Confezione da 300g.',
     'prezzo': 3.50, 'q': 60, 'cat': 'Salumi e Affettati', 'ev': False, 'img': 'sausage'},

    # ── CARNI FRESCHE ────────────────────────────────────────────────────────
    {'nome': 'Agnello',
     'desc': 'Carni ovine di origine italiana, allevamento naturale. Carne tenera e delicata, ideale arrosto o in umido. Confezione da 500g.',
     'prezzo': 8.90, 'q': 25, 'cat': 'Carni Fresche', 'ev': True,  'img': 'lamb'},
    {'nome': 'Arrosto di Vitello',
     'desc': 'Carne di vitello di origine italiana, taglio ideale per arrosti. Cottura lenta in forno per una carne tenera. Confezione da 500g.',
     'prezzo': 10.90, 'q': 30, 'cat': 'Carni Fresche', 'ev': False, 'img': 'steak'},
    {'nome': 'Rosbif',
     'desc': 'Rosbif di vitellone italiano, carne magra e saporita. Ideale servito freddo in fette sottili. Confezione da 500g.',
     'prezzo': 12.90, 'q': 20, 'cat': 'Carni Fresche', 'ev': True,  'img': 'steak'},
    {'nome': 'Salsiccia Fresca',
     'desc': 'Salsiccia fresca di suino 97%, preparata ogni giorno nel nostro laboratorio. Ricetta tradizionale. Confezione da 500g.',
     'prezzo': 5.90, 'q': 60, 'cat': 'Carni Fresche', 'ev': True,  'img': 'sausage'},
    {'nome': 'Salsiccia Fresca Vecchia Osteria',
     'desc': 'Salsiccia fresca di suino con acqua e spezie tipiche della Vecchia Osteria. Impasto morbido e gustoso. Confezione da 500g.',
     'prezzo': 5.90, 'q': 55, 'cat': 'Carni Fresche', 'ev': False, 'img': 'sausage'},
    {'nome': 'Impasto Salsiccia',
     'desc': 'Carne di suino 97% gia macinata e speziata come per la salsiccia. Ottima per polpette, sughi e farciture. Confezione da 500g.',
     'prezzo': 5.50, 'q': 40, 'cat': 'Carni Fresche', 'ev': False, 'img': 'raw_meat'},
    {'nome': 'Hamburger di Manzo',
     'desc': 'Hamburger di bovino 83%, macinato fresco ogni mattina. Porzionato a mano, ideale per grigliata. Confezione da 2 pezzi (200g).',
     'prezzo': 3.90, 'q': 50, 'cat': 'Carni Fresche', 'ev': False, 'img': 'hamburger'},
    {'nome': 'Hamburger di Pollo',
     'desc': 'Hamburger di pollo 95%, leggero e saporito. Ideale per chi preferisce carni bianche. Confezione da 2 pezzi (200g).',
     'prezzo': 3.50, 'q': 45, 'cat': 'Carni Fresche', 'ev': False, 'img': 'hamburger'},
    {'nome': 'Porchetta',
     'desc': 'Porchetta di suino intero, speziata con sale, rosmarino e aglio. Cotta lentamente, crosta croccante. Prezzo per 100g.',
     'prezzo': 1.90, 'q': 40, 'cat': 'Carni Fresche', 'ev': True,  'img': 'roasted_meat'},

    # ── PASTA FRESCA ─────────────────────────────────────────────────────────
    {'nome': 'Tagliatelle Fresche',
     'desc': 'Tagliatelle fresche all\'uovo artigianali. Conservare 0/4 C, ideali con ragu di carne o al burro. Confezione da 250g.',
     'prezzo': 3.50, 'q': 70, 'cat': 'Pasta Fresca', 'ev': True,  'img': 'fresh_pasta'},
    {'nome': 'Strozzapreti Freschi',
     'desc': 'Strozzapreti freschi di semola e farina 00, forma tipica romagnola. Ottimi con sughi rustici. Confezione da 250g.',
     'prezzo': 3.50, 'q': 65, 'cat': 'Pasta Fresca', 'ev': False, 'img': 'fresh_pasta'},
    {'nome': 'Cappelletti Nonna Rina',
     'desc': 'I cappelletti della Nonna Rina, freschi con ripieno di formaggio di S. Patrignano e mortadella. Perfetti in brodo. Confezione da 250g.',
     'prezzo': 5.90, 'q': 50, 'cat': 'Pasta Fresca', 'ev': True,  'img': 'stuffed_pasta'},
    {'nome': 'Tortellini Freschi',
     'desc': 'Tortellini freschi ripieni di carne e formaggio, ripieno artigianale. Cuocere in brodo o con panna. Confezione da 250g.',
     'prezzo': 5.90, 'q': 50, 'cat': 'Pasta Fresca', 'ev': False, 'img': 'stuffed_pasta'},

    # ── PASTA SURGELATA ──────────────────────────────────────────────────────
    {'nome': 'Gnocchi Congelati',
     'desc': 'Gnocchi di patate 50% e farina 00, surgelati subito. Cottura in acqua bollente senza scongelare. Confezione da 500g.',
     'prezzo': 3.90, 'q': 80, 'cat': 'Pasta Surgelata', 'ev': True,  'img': 'gnocchi'},
    {'nome': 'Lasagne Congelate',
     'desc': 'Lasagne al forno con ragu di carne e besciamella, Parmigiano Reggiano DOP. Pronte da infornare. Confezione da 500g.',
     'prezzo': 8.90, 'q': 60, 'cat': 'Pasta Surgelata', 'ev': True,  'img': 'lasagna'},
    {'nome': 'Ravioli',
     'desc': 'Ravioli surgelati con pasta di semola all\'uovo e ripieno di carne. Cuocere direttamente in acqua bollente. Confezione da 250g.',
     'prezzo': 5.50, 'q': 70, 'cat': 'Pasta Surgelata', 'ev': False, 'img': 'ravioli'},
    {'nome': 'Ravioli di Pesce',
     'desc': 'Ravioli con ripieno di pesce e verdure, pasta di semola all\'uovo. Ideali con burro e salvia o pomodorini. Confezione da 250g.',
     'prezzo': 6.50, 'q': 55, 'cat': 'Pasta Surgelata', 'ev': True,  'img': 'ravioli'},
    {'nome': 'Ravioli ai Funghi',
     'desc': 'Ravioli ripieni di funghi porcini surgelati, pasta di semola. Ideali con burro e tartufo. Confezione da 250g.',
     'prezzo': 5.90, 'q': 60, 'cat': 'Pasta Surgelata', 'ev': False, 'img': 'ravioli'},
    {'nome': 'Ravioli al Tartufo',
     'desc': 'Ravioli ripieni con tartufo e formaggio. Pasta di semola, ripieno profumato. Ideali con burro fuso. Confezione da 250g.',
     'prezzo': 7.90, 'q': 40, 'cat': 'Pasta Surgelata', 'ev': False, 'img': 'ravioli'},
    {'nome': 'Cannelloni di Carne',
     'desc': 'Cannelloni ripieni di carne e besciamella, pasta di semola fresca. Surgelati pronti da infornare. Confezione da 300g.',
     'prezzo': 7.90, 'q': 50, 'cat': 'Pasta Surgelata', 'ev': False, 'img': 'lasagna'},
    {'nome': 'Cannelloni di Funghi',
     'desc': 'Cannelloni ripieni di funghi e ricotta, pasta di semola. Surgelati pronti da infornare. Confezione da 300g.',
     'prezzo': 7.50, 'q': 45, 'cat': 'Pasta Surgelata', 'ev': False, 'img': 'lasagna'},
    {'nome': 'Passatelli Congelati',
     'desc': 'Passatelli romagnoli con uova, pane grattugiato e Parmigiano. Pronti per il brodo. Confezione da 300g.',
     'prezzo': 4.90, 'q': 60, 'cat': 'Pasta Surgelata', 'ev': False, 'img': 'pasta_pile'},
    {'nome': 'Tagliatelle Congelate',
     'desc': 'Tagliatelle all\'uovo surgelate. Ottima alternativa alle fresche, cottura direttamente in acqua bollente. Confezione da 300g.',
     'prezzo': 3.90, 'q': 70, 'cat': 'Pasta Surgelata', 'ev': False, 'img': 'fresh_pasta'},
    {'nome': 'Tortellini Congelati',
     'desc': 'Tortellini ripieni di carne e formaggio surgelati. Ottimi in brodo o con panna. Confezione da 300g.',
     'prezzo': 4.90, 'q': 65, 'cat': 'Pasta Surgelata', 'ev': False, 'img': 'pasta_pile'},
    {'nome': 'Lasagnette ai Frutti di Mare',
     'desc': 'Lasagnette di semola con sogliole, vongole e mazzancole. Surgelate pronte da cuocere. Confezione da 300g.',
     'prezzo': 8.90, 'q': 40, 'cat': 'Pasta Surgelata', 'ev': True,  'img': 'seafood_pasta'},
    {'nome': 'Lasagnette Primavera',
     'desc': 'Lasagnette di semola con verdure di stagione e Parmigiano Reggiano. Leggere e profumate. Confezione da 300g.',
     'prezzo': 7.50, 'q': 45, 'cat': 'Pasta Surgelata', 'ev': False, 'img': 'lasagna2'},
    {'nome': 'Strozzapreti Congelati',
     'desc': 'Strozzapreti di semola surgelati, forma romagnola. Ottimi con sughi di carne, pesce o verdure. Confezione da 300g.',
     'prezzo': 3.90, 'q': 60, 'cat': 'Pasta Surgelata', 'ev': False, 'img': 'fresh_pasta'},

    # ── RAGU E SUGHI ─────────────────────────────────────────────────────────
    {'nome': 'Ragu Classico',
     'desc': 'Ragu di bovino 30% con pomodoro, carote, sedano e spezie. Artigianale e surgelato. Per 4 persone. Confezione da 500g.',
     'prezzo': 6.90, 'q': 70, 'cat': 'Ragu e Sughi', 'ev': True,  'img': 'bolognese'},
    {'nome': 'Ragu di Cinghiale',
     'desc': 'Ragu di cinghiale 30% con pomodoro, vino rosso e aromi. Sapore intenso, ideale con pappardelle. Confezione da 500g.',
     'prezzo': 7.90, 'q': 55, 'cat': 'Ragu e Sughi', 'ev': True,  'img': 'bolognese2'},
    {'nome': 'Ragu Porcini e Salsiccia',
     'desc': 'Ragu di salsiccia e funghi porcini in salsa di pomodoro. Profumato e ricco, ideale con rigatoni. Confezione da 500g.',
     'prezzo': 7.50, 'q': 60, 'cat': 'Ragu e Sughi', 'ev': False, 'img': 'bolognese'},
    {'nome': 'Ragu di Lepre',
     'desc': 'Ragu di lepre 40% con pomodoro, vino e erbe aromatiche. Tipico della cucina romagnola. Confezione da 500g.',
     'prezzo': 7.90, 'q': 45, 'cat': 'Ragu e Sughi', 'ev': False, 'img': 'bolognese'},
    {'nome': 'Ragu di Anatra',
     'desc': 'Ragu di anatra 35% con pomodoro e aromi. Sapore delicato e profumato, ideale con pasta fresca. Confezione da 500g.',
     'prezzo': 7.50, 'q': 40, 'cat': 'Ragu e Sughi', 'ev': False, 'img': 'bolognese2'},
    {'nome': 'Ragu Salsiccia e Piselli',
     'desc': 'Ragu di salsiccia di suino con piselli, pomodoro e aromi. Sugo saporito e completo. Confezione da 500g.',
     'prezzo': 6.90, 'q': 55, 'cat': 'Ragu e Sughi', 'ev': False, 'img': 'bolognese'},
    {'nome': 'Ragu Mare',
     'desc': 'Ragu di mare con astici, gamberi e molluschi in salsa di pomodoro con zucchine. Confezione da 500g.',
     'prezzo': 9.90, 'q': 40, 'cat': 'Ragu e Sughi', 'ev': True,  'img': 'seafood_pasta'},
    {'nome': 'Ragu alle Vongole',
     'desc': 'Ragu di vongole in pomodoro fresco. Ideale per spaghetti alle vongole. Confezione da 500g.',
     'prezzo': 8.90, 'q': 40, 'cat': 'Ragu e Sughi', 'ev': False, 'img': 'seafood_pasta'},
    {'nome': 'Ragu Verduroso',
     'desc': 'Ragu di verdure con carciofi e asparagi. Leggero e saporito, ideale per vegetariani. Confezione da 500g.',
     'prezzo': 5.90, 'q': 50, 'cat': 'Ragu e Sughi', 'ev': False, 'img': 'bolognese'},
    {'nome': 'Brodo di Carne',
     'desc': 'Brodo artigianale surgelato con sedano, carote e carne bovina. Ideale per passatelli, cappelletti e risotti. Confezione da 1 litro.',
     'prezzo': 4.50, 'q': 60, 'cat': 'Ragu e Sughi', 'ev': False, 'img': 'broth'},

    # ── PIADA E CRESCIONI ────────────────────────────────────────────────────
    {'nome': 'Piada Artigianale',
     'desc': 'Piada romagnola artigianale di farina di grano tenero, strutto e sale. Diametro 30cm, spessore tradizionale. Confezione da 2 pezzi.',
     'prezzo': 2.50, 'q': 100, 'cat': 'Piada e Crescioni', 'ev': True,  'img': 'piadina'},
    {'nome': 'Piada Integrale',
     'desc': 'Piada di farina integrale e strutto. Gusto rustico e profumato, ideale per farciture saporite. Confezione da 2 pezzi.',
     'prezzo': 2.90, 'q': 80,  'cat': 'Piada e Crescioni', 'ev': False, 'img': 'piadina'},
    {'nome': 'Piada del Contadino',
     'desc': 'Piada rustica di farina di grano tenero 0, a lievitazione naturale. Sapore antico e genuino. Confezione da 2 pezzi.',
     'prezzo': 2.90, 'q': 70,  'cat': 'Piada e Crescioni', 'ev': False, 'img': 'piadina'},
    {'nome': 'Cascione Salsiccia e Cipolla',
     'desc': 'Crescione romagnolo ripieno di salsiccia di suino 50% e cipolla. Pasta di farina 0 e strutto, farcito a mano. Pronto da scaldare.',
     'prezzo': 5.90, 'q': 60,  'cat': 'Piada e Crescioni', 'ev': True,  'img': 'piadina'},
    {'nome': 'Cascione Rosso',
     'desc': 'Crescione di pasta lievitata con pomodori pelati e mozzarella. Ripieno saporito e croccante. Pronto da scaldare.',
     'prezzo': 5.50, 'q': 55,  'cat': 'Piada e Crescioni', 'ev': False, 'img': 'piadina'},
    {'nome': 'Cascione Porcini e Scamorza',
     'desc': 'Crescione di farina 0 con salsiccia 33%, funghi porcini e scamorza affumicata. Un classico della gastronomia romagnola.',
     'prezzo': 6.50, 'q': 50,  'cat': 'Piada e Crescioni', 'ev': False, 'img': 'piadina'},
    {'nome': 'Cascione Salame Piccante e Scamorza',
     'desc': 'Crescione con salame piccante 60% e scamorza affumicata 38%. Pasta croccante, ripieno deciso. Pronto da scaldare.',
     'prezzo': 6.50, 'q': 45,  'cat': 'Piada e Crescioni', 'ev': False, 'img': 'piadina'},

    # ── FORMAGGI ─────────────────────────────────────────────────────────────
    {'nome': 'Parmigiano Reggiano DOP',
     'desc': 'Parmigiano Reggiano DOP, latte, caglio e sale. Stagionatura minima 24 mesi. Sapore intenso e granuloso. Prezzo per 100g.',
     'prezzo': 2.20, 'q': 60, 'cat': 'Formaggi', 'ev': True,  'img': 'parmigiano'},
    {'nome': 'Parmigiano Reggiano Grattugiato',
     'desc': 'Parmigiano Reggiano DOP grattugiato al momento. Pronto per pasta, risotti e zuppe. Confezione da 100g.',
     'prezzo': 2.50, 'q': 50, 'cat': 'Formaggi', 'ev': False, 'img': 'parmigiano'},
    {'nome': 'Grana Padano DOP',
     'desc': 'Grana Padano DOP, stagionato almeno 9 mesi. Sapore dolce e delicato, ottimo da tavola e grattugiato. Prezzo per 100g.',
     'prezzo': 1.90, 'q': 60, 'cat': 'Formaggi', 'ev': False, 'img': 'parmigiano'},
    {'nome': 'Pecorino Stagionato',
     'desc': 'Pecorino di pecora stagionato di origine Sardegna. Sapore intenso e piccante, ideale da tavola o grattugiato. Prezzo per 100g.',
     'prezzo': 2.20, 'q': 45, 'cat': 'Formaggi', 'ev': True,  'img': 'pecorino'},
    {'nome': 'Pecorino Semistagionato',
     'desc': 'Pecorino di pecora semistagionato da latte pastorizzato. Sapore delicato e lattoso, ideale da tavola. Prezzo per 100g.',
     'prezzo': 1.90, 'q': 45, 'cat': 'Formaggi', 'ev': False, 'img': 'pecorino'},

    # ── PIATTI PRONTI ────────────────────────────────────────────────────────
    {'nome': 'Vitellone Tonnato',
     'desc': 'Roast beef di vitello con salsa di tonno, uova e capperi. Classico della cucina italiana, servito freddo. Prezzo per 100g.',
     'prezzo': 2.80, 'q': 35, 'cat': 'Piatti Pronti', 'ev': True,  'img': 'italian_dish'},
    {'nome': 'Nidi di Rondine',
     'desc': 'Rotoli di pasta fresca farciti con prosciutto cotto, mozzarella e besciamella. Pronti da infornare. Confezione da 300g.',
     'prezzo': 8.90, 'q': 35, 'cat': 'Piatti Pronti', 'ev': True,  'img': 'lasagna'},
    {'nome': 'Trippa Cotta',
     'desc': 'Trippa di vitellone 65% cotta con pomodoro, sedano e aromi. Pronta da riscaldare e servire. Confezione da 300g.',
     'prezzo': 4.90, 'q': 30, 'cat': 'Piatti Pronti', 'ev': False, 'img': 'bolognese'},
    {'nome': 'Cotechino',
     'desc': 'Cotechino di suino con sale e spezie, da cuocere lentamente. Tradizionale del periodo natalizio, ottimo con lenticchie. Confezione da 300g.',
     'prezzo': 4.90, 'q': 40, 'cat': 'Piatti Pronti', 'ev': False, 'img': 'sausage'},
    {'nome': 'Zampone',
     'desc': 'Zampone di suino con sale e spezie, da cuocere. Tradizionale accompagnamento delle lenticchie per Capodanno. Confezione da 500g.',
     'prezzo': 7.90, 'q': 30, 'cat': 'Piatti Pronti', 'ev': False, 'img': 'sausage'},
    {'nome': 'Testa Cotta',
     'desc': 'Testa di suino cotta con sale e spezie, conservante E250. Sapore intenso e caratteristico. Prezzo per 100g.',
     'prezzo': 1.50, 'q': 25, 'cat': 'Piatti Pronti', 'ev': False, 'img': 'sliced_meat'},
]
# fmt: on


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
                descrizione=p['desc'],
                prezzo=p['prezzo'],
                quantita_disponibile=p['q'],
                immagine_url=IMG[p['img']],
                categoria_id=cat_map[p['cat']],
                in_evidenza=p['ev'],
            )
            db.session.add(prod)

        print('Creazione utente admin...')
        admin = User(nome='Admin Torsani', email='admin@torsani.it', is_admin=True)
        admin.set_password('admin123')
        db.session.add(admin)

        print('Creazione utente demo...')
        demo = User(nome='Mario Rossi', email='mario@email.it')
        demo.set_password('demo123')
        db.session.add(demo)

        db.session.commit()
        total = len(PRODOTTI)
        print(f'\nDatabase popolato: {total} prodotti in {len(CATEGORIE)} categorie.')
        print('  Admin  : admin@torsani.it  /  admin123')
        print('  Demo   : mario@email.it    /  demo123')


if __name__ == '__main__':
    seed()
