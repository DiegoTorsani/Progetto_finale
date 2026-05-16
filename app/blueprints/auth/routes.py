from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app.blueprints.auth import auth_bp
from app.repositories.user_repository import UserRepository


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        remember = request.form.get('remember') == 'on'
        user = UserRepository.get_by_email(email)
        if user and user.check_password(password):
            login_user(user, remember=remember)
            flash('Bentornato, ' + user.nome + '!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('main.index'))
        flash('Email o password non corretti.', 'danger')
    return render_template('auth/login.html')


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    if request.method == 'POST':
        nome = request.form.get('nome', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        conferma = request.form.get('conferma_password', '')
        indirizzo = request.form.get('indirizzo', '').strip()
        if not nome or not email or not password:
            flash('Compila tutti i campi obbligatori.', 'danger')
        elif password != conferma:
            flash('Le password non coincidono.', 'danger')
        elif UserRepository.get_by_email(email):
            flash('Questa email è già registrata.', 'danger')
        else:
            user = UserRepository.create(nome, email, password, indirizzo)
            login_user(user)
            flash('Account creato con successo! Benvenuto, ' + user.nome + '!', 'success')
            return redirect(url_for('main.index'))
    return render_template('auth/register.html')


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Hai effettuato il logout.', 'info')
    return redirect(url_for('main.index'))
