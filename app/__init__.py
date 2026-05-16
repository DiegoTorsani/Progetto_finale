from flask import Flask
from config import Config
from app.extensions import db, login_manager


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login_manager.init_app(app)

    from app.blueprints.main import main_bp
    from app.blueprints.auth import auth_bp
    from app.blueprints.catalog import catalog_bp
    from app.blueprints.cart import cart_bp
    from app.blueprints.orders import orders_bp
    from app.blueprints.profile import profile_bp
    from app.blueprints.admin import admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(catalog_bp, url_prefix='/catalogo')
    app.register_blueprint(cart_bp, url_prefix='/carrello')
    app.register_blueprint(orders_bp, url_prefix='/ordini')
    app.register_blueprint(profile_bp, url_prefix='/profilo')
    app.register_blueprint(admin_bp, url_prefix='/admin')

    @app.route('/lingua/<lang>')
    def set_language(lang):
        from flask import session, redirect, request
        from app.i18n import SUPPORTED_LANGS
        if lang in SUPPORTED_LANGS:
            session['lang'] = lang
        return redirect(request.referrer or '/')

    @app.context_processor
    def inject_globals():
        from flask_login import current_user
        from flask import session
        from app.i18n import get_translation, SUPPORTED_LANGS

        count = 0
        if current_user.is_authenticated:
            from app.repositories.cart_repository import CartRepository
            count = CartRepository.count_items(current_user.id)

        lang = session.get('lang', 'it')

        def t(key):
            return get_translation(lang, key)

        return {'cart_count': count, 't': t, 'current_lang': lang,
                'supported_langs': SUPPORTED_LANGS}

    @app.errorhandler(403)
    def forbidden(e):
        from flask import render_template
        return render_template('errors/403.html'), 403

    @app.errorhandler(404)
    def not_found(e):
        from flask import render_template
        return render_template('errors/404.html'), 404

    with app.app_context():
        db.create_all()

    return app
