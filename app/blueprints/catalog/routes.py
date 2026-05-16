from flask import render_template, request
from app.blueprints.catalog import catalog_bp
from app.repositories.product_repository import ProductRepository


@catalog_bp.route('/')
def index():
    categoria_id = request.args.get('categoria', type=int)
    cerca = request.args.get('cerca', '').strip()
    ordina = request.args.get('ordina', 'nome')
    prodotti = ProductRepository.get_all(categoria_id=categoria_id, cerca=cerca, ordina=ordina)
    categorie = ProductRepository.get_all_categorie()
    categoria_sel = ProductRepository.get_categoria_by_id(categoria_id) if categoria_id else None
    return render_template('catalog/index.html',
                           prodotti=prodotti,
                           categorie=categorie,
                           categoria_sel=categoria_sel,
                           cerca=cerca,
                           ordina=ordina)


@catalog_bp.route('/prodotto/<int:prodotto_id>')
def prodotto(prodotto_id):
    p = ProductRepository.get_by_id(prodotto_id)
    if not p:
        return render_template('errors/404.html'), 404
    correlati = ProductRepository.get_all(categoria_id=p.categoria_id)
    correlati = [c for c in correlati if c.id != p.id][:4]
    return render_template('catalog/product.html', prodotto=p, correlati=correlati)
