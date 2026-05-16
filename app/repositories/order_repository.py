from app.extensions import db
from app.models.order import Ordine, OrdineProdotto


class OrderRepository:
    @staticmethod
    def get_by_id(order_id):
        return Ordine.query.get(order_id)

    @staticmethod
    def get_by_user(utente_id):
        return Ordine.query.filter_by(utente_id=utente_id).order_by(Ordine.data_ordine.desc()).all()

    @staticmethod
    def get_by_stripe_session(session_id):
        return Ordine.query.filter_by(stripe_session_id=session_id).first()

    @staticmethod
    def get_all():
        return Ordine.query.order_by(Ordine.data_ordine.desc()).all()

    @staticmethod
    def create(utente_id, totale, items, indirizzo_consegna=None, stripe_session_id=None):
        ordine = Ordine(
            utente_id=utente_id,
            totale=totale,
            indirizzo_consegna=indirizzo_consegna,
            stripe_session_id=stripe_session_id
        )
        db.session.add(ordine)
        db.session.flush()

        for item in items:
            op = OrdineProdotto(
                ordine_id=ordine.id,
                prodotto_id=item['prodotto_id'],
                quantita=item['quantita'],
                prezzo_unitario=item['prezzo_unitario']
            )
            db.session.add(op)

        db.session.commit()
        return ordine

    @staticmethod
    def get_recent_addresses(utente_id, limit=5):
        ordini = (Ordine.query
                  .filter_by(utente_id=utente_id)
                  .filter(Ordine.indirizzo_consegna != None)
                  .filter(Ordine.indirizzo_consegna != '')
                  .order_by(Ordine.data_ordine.desc())
                  .all())
        seen = set()
        result = []
        for o in ordini:
            addr = (o.indirizzo_consegna or '').strip()
            if addr and addr not in seen:
                seen.add(addr)
                result.append(addr)
                if len(result) >= limit:
                    break
        return result

    @staticmethod
    def update_stato(ordine, nuovo_stato):
        ordine.stato = nuovo_stato
        db.session.commit()
        return ordine
