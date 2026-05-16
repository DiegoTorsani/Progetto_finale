import stripe
from flask import render_template, redirect, url_for, flash, request, current_app, session
from flask_login import login_required, current_user
from app.blueprints.orders import orders_bp
from app.repositories.cart_repository import CartRepository
from app.repositories.order_repository import OrderRepository
from app.repositories.user_repository import UserRepository


@orders_bp.route('/checkout')
@login_required
def checkout():
    items = CartRepository.get_items(current_user.id)
    if not items:
        flash('Il tuo carrello è vuoto.', 'warning')
        return redirect(url_for('cart.index'))
    totale = CartRepository.get_total(current_user.id)
    recent_addresses = OrderRepository.get_recent_addresses(current_user.id)
    return render_template('orders/checkout.html',
                           items=items,
                           totale=totale,
                           recent_addresses=recent_addresses)


@orders_bp.route('/crea-sessione-pagamento', methods=['POST'])
@login_required
def crea_sessione():
    items = CartRepository.get_items(current_user.id)
    if not items:
        flash('Il tuo carrello è vuoto.', 'warning')
        return redirect(url_for('cart.index'))

    indirizzo = request.form.get('indirizzo', '').strip()
    if not indirizzo:
        flash('Inserisci un indirizzo di consegna per procedere.', 'warning')
        return redirect(url_for('orders.checkout'))

    salva = request.form.get('salva_indirizzo') == 'on'
    if salva:
        UserRepository.update(current_user, indirizzo=indirizzo)

    session['delivery_address'] = indirizzo

    stripe.api_key = current_app.config['STRIPE_SECRET_KEY']

    line_items = []
    for item in items:
        line_items.append({
            'price_data': {
                'currency': 'eur',
                'product_data': {
                    'name': item.prodotto.nome,
                    'description': (item.prodotto.descrizione or '')[:100],
                },
                'unit_amount': int(item.prodotto.prezzo * 100),
            },
            'quantity': item.quantita,
        })

    stripe_session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=line_items,
        mode='payment',
        customer_email=current_user.email,
        success_url=url_for('orders.success', _external=True) + '?session_id={CHECKOUT_SESSION_ID}',
        cancel_url=url_for('cart.index', _external=True),
        metadata={'utente_id': current_user.id}
    )
    return redirect(stripe_session.url, code=303)


@orders_bp.route('/successo')
@login_required
def success():
    session_id = request.args.get('session_id')
    if not session_id:
        return redirect(url_for('main.index'))

    ordine_esistente = OrderRepository.get_by_stripe_session(session_id)
    if ordine_esistente:
        return render_template('orders/success.html', ordine=ordine_esistente)

    stripe.api_key = current_app.config['STRIPE_SECRET_KEY']
    try:
        stripe_session = stripe.checkout.Session.retrieve(session_id)
    except stripe.error.StripeError:
        flash('Impossibile verificare il pagamento.', 'danger')
        return redirect(url_for('main.index'))

    if stripe_session.payment_status != 'paid':
        flash('Il pagamento non è stato completato.', 'danger')
        return redirect(url_for('cart.index'))

    items = CartRepository.get_items(current_user.id)
    totale = CartRepository.get_total(current_user.id)
    indirizzo = session.pop('delivery_address', current_user.indirizzo or '')

    items_data = [
        {'prodotto_id': i.prodotto_id, 'quantita': i.quantita, 'prezzo_unitario': i.prodotto.prezzo}
        for i in items
    ]

    ordine = OrderRepository.create(
        utente_id=current_user.id,
        totale=totale,
        items=items_data,
        indirizzo_consegna=indirizzo,
        stripe_session_id=session_id
    )
    CartRepository.clear(current_user.id)
    return render_template('orders/success.html', ordine=ordine)


@orders_bp.route('/storico')
@login_required
def storico():
    ordini = OrderRepository.get_by_user(current_user.id)
    return render_template('orders/history.html', ordini=ordini)


@orders_bp.route('/dettaglio/<int:ordine_id>')
@login_required
def dettaglio(ordine_id):
    ordine = OrderRepository.get_by_id(ordine_id)
    if not ordine or ordine.utente_id != current_user.id:
        flash('Ordine non trovato.', 'danger')
        return redirect(url_for('orders.storico'))
    return render_template('orders/detail.html', ordine=ordine)
