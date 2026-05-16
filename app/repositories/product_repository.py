from app.extensions import db
from app.models.product import Prodotto
from app.models.category import Categoria


class ProductRepository:
    @staticmethod
    def get_by_id(product_id):
        return Prodotto.query.get(product_id)

    @staticmethod
    def get_all(categoria_id=None, cerca=None, ordina='nome'):
        query = Prodotto.query
        if categoria_id:
            query = query.filter_by(categoria_id=categoria_id)
        if cerca:
            query = query.filter(Prodotto.nome.ilike(f'%{cerca}%'))
        if ordina == 'prezzo_asc':
            query = query.order_by(Prodotto.prezzo.asc())
        elif ordina == 'prezzo_desc':
            query = query.order_by(Prodotto.prezzo.desc())
        else:
            query = query.order_by(Prodotto.nome.asc())
        return query.all()

    @staticmethod
    def get_in_evidenza():
        return Prodotto.query.filter_by(in_evidenza=True).limit(6).all()

    @staticmethod
    def get_all_categorie():
        return Categoria.query.order_by(Categoria.nome).all()

    @staticmethod
    def get_categoria_by_id(cat_id):
        return Categoria.query.get(cat_id)

    @staticmethod
    def create(nome, descrizione, prezzo, quantita, categoria_id, immagine_url='', in_evidenza=False):
        p = Prodotto(
            nome=nome,
            descrizione=descrizione,
            prezzo=prezzo,
            quantita_disponibile=quantita,
            categoria_id=categoria_id,
            immagine_url=immagine_url,
            in_evidenza=in_evidenza
        )
        db.session.add(p)
        db.session.commit()
        return p

    @staticmethod
    def update(prodotto, **kwargs):
        for key, value in kwargs.items():
            if hasattr(prodotto, key):
                setattr(prodotto, key, value)
        db.session.commit()
        return prodotto

    @staticmethod
    def delete(prodotto):
        db.session.delete(prodotto)
        db.session.commit()
