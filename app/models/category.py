from app.extensions import db


class Categoria(db.Model):
    __tablename__ = 'categoria'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False, unique=True)
    descrizione = db.Column(db.String(300))
    icona = db.Column(db.String(50), default='🥩')

    prodotti = db.relationship('Prodotto', backref='categoria', lazy=True)

    def __repr__(self):
        return f'<Categoria {self.nome}>'
