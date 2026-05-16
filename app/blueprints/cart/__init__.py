from flask import Blueprint

cart_bp = Blueprint('cart', __name__)

from app.blueprints.cart import routes  # noqa: E402, F401
