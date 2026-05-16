from flask import render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from app.blueprints.admin import admin_bp
from app.repositories.order_repository import OrderRepository
from app.repositories.product_repository import ProductRepository
from app.repositories.user_repository import UserRepository
from app.models.order import Ordine
from app.models.category import Categoria
from app.extensions import db


def admin_required():
    if not current_user.is_authenticated or not current_user.is_admin:
        abort(403)


@admin_bp.route('/')
@login_required
def index():
    admin_required()
    ordini = OrderRepository.get_all()
    prodotti = ProductRepository.get_all()
    utenti = UserRepository.get_all()
    return render_template('admin/index.html', ordini=ordini, prodotti=prodotti, utenti=utenti)


@admin_bp.route('/ordini')
@login_required
def ordini():
    admin_required()
    tutti_ordini = OrderRepository.get_all()
    return render_template('admin/orders.html', ordini=tutti_ordini, stati=Ordine.STATI)


@admin_bp.route('/ordini/<int:ordine_id>/stato', methods=['POST'])
@login_required
def aggiorna_stato(ordine_id):
    admin_required()
    ordine = OrderRepository.get_by_id(ordine_id)
    if not ordine:
        abort(404)
    nuovo_stato = request.form.get('stato')
    if nuovo_stato in Ordine.STATI:
        OrderRepository.update_stato(ordine, nuovo_stato)
        flash(f'Stato ordine #{ordine.id} aggiornato a "{nuovo_stato}".', 'success')
    return redirect(url_for('admin.ordini'))


@admin_bp.route('/prodotti')
@login_required
def prodotti():
    admin_required()
    tutti_prodotti = ProductRepository.get_all()
    categorie = ProductRepository.get_all_categorie()
    return render_template('admin/products.html', prodotti=tutti_prodotti, categorie=categorie)


@admin_bp.route('/prodotti/nuovo', methods=['GET', 'POST'])
@login_required
def nuovo_prodotto():
    admin_required()
    categorie = ProductRepository.get_all_categorie()
    if request.method == 'POST':
        nome = request.form.get('nome', '').strip()
        descrizione = request.form.get('descrizione', '').strip()
        prezzo = float(request.form.get('prezzo', 0))
        quantita = int(request.form.get('quantita', 0))
        categoria_id = int(request.form.get('categoria_id'))
        immagine_url = request.form.get('immagine_url', '').strip()
        in_evidenza = request.form.get('in_evidenza') == 'on'
        ProductRepository.create(nome, descrizione, prezzo, quantita, categoria_id, immagine_url, in_evidenza)
        flash(f'Prodotto "{nome}" creato.', 'success')
        return redirect(url_for('admin.prodotti'))
    return render_template('admin/product_form.html', prodotto=None, categorie=categorie)


@admin_bp.route('/prodotti/<int:prodotto_id>/modifica', methods=['GET', 'POST'])
@login_required
def modifica_prodotto(prodotto_id):
    admin_required()
    prodotto = ProductRepository.get_by_id(prodotto_id)
    if not prodotto:
        abort(404)
    categorie = ProductRepository.get_all_categorie()
    if request.method == 'POST':
        ProductRepository.update(prodotto,
            nome=request.form.get('nome', '').strip(),
            descrizione=request.form.get('descrizione', '').strip(),
            prezzo=float(request.form.get('prezzo', 0)),
            quantita_disponibile=int(request.form.get('quantita', 0)),
            categoria_id=int(request.form.get('categoria_id')),
            immagine_url=request.form.get('immagine_url', '').strip(),
            in_evidenza=request.form.get('in_evidenza') == 'on'
        )
        flash(f'Prodotto "{prodotto.nome}" aggiornato.', 'success')
        return redirect(url_for('admin.prodotti'))
    return render_template('admin/product_form.html', prodotto=prodotto, categorie=categorie)


@admin_bp.route('/prodotti/<int:prodotto_id>/elimina', methods=['POST'])
@login_required
def elimina_prodotto(prodotto_id):
    admin_required()
    prodotto = ProductRepository.get_by_id(prodotto_id)
    if prodotto:
        nome = prodotto.nome
        ProductRepository.delete(prodotto)
        flash(f'Prodotto "{nome}" eliminato.', 'success')
    return redirect(url_for('admin.prodotti'))
