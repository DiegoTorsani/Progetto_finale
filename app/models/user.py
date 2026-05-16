from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app.extensions import db, login_manager


class User(db.Model, UserMixin):
    __tablename__ = 'utente'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    indirizzo = db.Column(db.String(200))
    is_admin = db.Column(db.Boolean, default=False)
    data_creazione = db.Column(db.DateTime, default=datetime.utcnow)

    carrello = db.relationship('CarrelloItem', backref='utente', lazy=True, cascade='all, delete-orphan')
    ordini = db.relationship('Ordine', backref='utente', lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.email}>'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
