from flask import render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app.blueprints.cart import cart_bp
from app.repositories.cart_repository import CartRepository
from app.repositories.product_repository import ProductRepository


@cart_bp.route('/')
@login_required
def index():
    items = CartRepository.get_items(current_user.id)
    totale = CartRepository.get_total(current_user.id)
    return render_template('cart/index.html', items=items, totale=totale)


@cart_bp.route('/aggiungi/<int:prodotto_id>', methods=['POST'])
@login_required
def aggiungi(prodotto_id):
    prodotto = ProductRepository.get_by_id(prodotto_id)
    if not prodotto or not prodotto.disponibile:
        flash('Prodotto non disponibile.', 'danger')
        return redirect(request.referrer or url_for('catalog.index'))
    quantita = int(request.form.get('quantita', 1))
    CartRepository.add_or_update(current_user.id, prodotto_id, quantita)
    flash(f'"{prodotto.nome}" aggiunto al carrello.', 'success')
    return redirect(request.referrer or url_for('cart.index'))


@cart_bp.route('/aggiorna/<int:prodotto_id>', methods=['POST'])
@login_required
def aggiorna(prodotto_id):
    quantita = int(request.form.get('quantita', 1))
    CartRepository.update_quantity(current_user.id, prodotto_id, quantita)
    return redirect(url_for('cart.index'))


@cart_bp.route('/rimuovi/<int:prodotto_id>', methods=['POST'])
@login_required
def rimuovi(prodotto_id):
    CartRepository.remove_item(current_user.id, prodotto_id)
    flash('Articolo rimosso dal carrello.', 'info')
    return redirect(url_for('cart.index'))


@cart_bp.route('/svuota', methods=['POST'])
@login_required
def svuota():
    CartRepository.clear(current_user.id)
    flash('Carrello svuotato.', 'info')
    return redirect(url_for('cart.index'))
