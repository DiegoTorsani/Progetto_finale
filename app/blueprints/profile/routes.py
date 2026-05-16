from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.blueprints.profile import profile_bp
from app.repositories.user_repository import UserRepository
from app.repositories.order_repository import OrderRepository


@profile_bp.route('/', methods=['GET', 'POST'])
@login_required
def index():
    if request.method == 'POST':
        nome = request.form.get('nome', '').strip()
        nuova_password = request.form.get('nuova_password', '')
        conferma_password = request.form.get('conferma_password', '')

        if not nome:
            flash('Il nome non può essere vuoto.', 'danger')
        else:
            updates = {'nome': nome}
            if nuova_password:
                if nuova_password != conferma_password:
                    flash('Le password non coincidono.', 'danger')
                    return redirect(url_for('profile.index'))
                current_user.set_password(nuova_password)
            UserRepository.update(current_user, **updates)
            flash('Profilo aggiornato con successo.', 'success')
            return redirect(url_for('profile.index'))

    recent_addresses = OrderRepository.get_recent_addresses(current_user.id)
    return render_template('profile/index.html', recent_addresses=recent_addresses)
