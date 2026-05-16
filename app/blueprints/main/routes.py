from flask import render_template
from app.blueprints.main import main_bp
from app.repositories.product_repository import ProductRepository


@main_bp.route('/')
def index():
    prodotti_evidenza = ProductRepository.get_in_evidenza()
    categorie = ProductRepository.get_all_categorie()
    return render_template('index.html', prodotti_evidenza=prodotti_evidenza, categorie=categorie)
