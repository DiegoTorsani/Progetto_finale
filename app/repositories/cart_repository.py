from app.extensions import db
from app.models.cart import CarrelloItem


class CartRepository:
    @staticmethod
    def get_items(utente_id):
        return CarrelloItem.query.filter_by(utente_id=utente_id).all()

    @staticmethod
    def get_item(utente_id, prodotto_id):
        return CarrelloItem.query.filter_by(utente_id=utente_id, prodotto_id=prodotto_id).first()

    @staticmethod
    def count_items(utente_id):
        items = CarrelloItem.query.filter_by(utente_id=utente_id).all()
        return sum(i.quantita for i in items)

    @staticmethod
    def add_or_update(utente_id, prodotto_id, quantita=1):
        item = CarrelloItem.query.filter_by(utente_id=utente_id, prodotto_id=prodotto_id).first()
        if item:
            item.quantita += quantita
        else:
            item = CarrelloItem(utente_id=utente_id, prodotto_id=prodotto_id, quantita=quantita)
            db.session.add(item)
        db.session.commit()
        return item

    @staticmethod
    def update_quantity(utente_id, prodotto_id, quantita):
        item = CarrelloItem.query.filter_by(utente_id=utente_id, prodotto_id=prodotto_id).first()
        if item:
            if quantita <= 0:
                db.session.delete(item)
            else:
                item.quantita = quantita
            db.session.commit()

    @staticmethod
    def remove_item(utente_id, prodotto_id):
        item = CarrelloItem.query.filter_by(utente_id=utente_id, prodotto_id=prodotto_id).first()
        if item:
            db.session.delete(item)
            db.session.commit()

    @staticmethod
    def clear(utente_id):
        CarrelloItem.query.filter_by(utente_id=utente_id).delete()
        db.session.commit()

    @staticmethod
    def get_total(utente_id):
        items = CarrelloItem.query.filter_by(utente_id=utente_id).all()
        return sum(i.subtotale for i in items)
