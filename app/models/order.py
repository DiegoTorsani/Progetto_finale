from datetime import datetime
from app.extensions import db


class Ordine(db.Model):
    __tablename__ = 'ordine'

    id = db.Column(db.Integer, primary_key=True)
    utente_id = db.Column(db.Integer, db.ForeignKey('utente.id'), nullable=False)
    data_ordine = db.Column(db.DateTime, default=datetime.utcnow)
    totale = db.Column(db.Float, nullable=False)
    stato = db.Column(db.String(50), default='in attesa')
    indirizzo_consegna = db.Column(db.String(300))
    stripe_session_id = db.Column(db.String(200))

    items = db.relationship('OrdineProdotto', backref='ordine', lazy=True, cascade='all, delete-orphan')

    STATI = ['in attesa', 'confermato', 'in preparazione', 'spedito', 'consegnato', 'annullato']

    @property
    def totale_str(self):
        return f'{self.totale:.2f} €'

    def __repr__(self):
        return f'<Ordine #{self.id} user={self.utente_id} stato={self.stato}>'


class OrdineProdotto(db.Model):
    __tablename__ = 'ordine_prodotto'

    id = db.Column(db.Integer, primary_key=True)
    ordine_id = db.Column(db.Integer, db.ForeignKey('ordine.id'), nullable=False)
    prodotto_id = db.Column(db.Integer, db.ForeignKey('prodotto.id'), nullable=False)
    quantita = db.Column(db.Integer, nullable=False)
    prezzo_unitario = db.Column(db.Float, nullable=False)

    @property
    def subtotale(self):
        return self.prezzo_unitario * self.quantita

    def __repr__(self):
        return f'<OrdineProdotto ordine={self.ordine_id} prod={self.prodotto_id}>'
