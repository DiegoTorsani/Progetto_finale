from app.extensions import db


class CarrelloItem(db.Model):
    __tablename__ = 'carrello'

    id = db.Column(db.Integer, primary_key=True)
    utente_id = db.Column(db.Integer, db.ForeignKey('utente.id'), nullable=False)
    prodotto_id = db.Column(db.Integer, db.ForeignKey('prodotto.id'), nullable=False)
    quantita = db.Column(db.Integer, nullable=False, default=1)

    @property
    def subtotale(self):
        return self.prodotto.prezzo * self.quantita

    def __repr__(self):
        return f'<CarrelloItem user={self.utente_id} prod={self.prodotto_id} qty={self.quantita}>'
