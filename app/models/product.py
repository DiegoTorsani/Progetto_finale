from app.extensions import db


class Prodotto(db.Model):
    __tablename__ = 'prodotto'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(150), nullable=False)
    descrizione = db.Column(db.Text)
    prezzo = db.Column(db.Float, nullable=False)
    quantita_disponibile = db.Column(db.Integer, default=0)
    immagine_url = db.Column(db.String(300), default='')
    in_evidenza = db.Column(db.Boolean, default=False)
    categoria_id = db.Column(db.Integer, db.ForeignKey('categoria.id'), nullable=False)

    carrello_items = db.relationship('CarrelloItem', backref='prodotto', lazy=True)
    ordine_items = db.relationship('OrdineProdotto', backref='prodotto', lazy=True)

    @property
    def disponibile(self):
        return self.quantita_disponibile > 0

    @property
    def prezzo_str(self):
        return f'{self.prezzo:.2f} €'

    def __repr__(self):
        return f'<Prodotto {self.nome}>'
