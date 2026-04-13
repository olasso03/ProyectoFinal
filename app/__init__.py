from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app(test_config=None):
    # Factory function para crear la aplicación Flask
    app = Flask(__name__)

    from app.config import Config
    app.config.from_object(Config)

    if test_config:
        app.config.update(test_config)

    db.init_app(app)

    from app.routes import bp
    app.register_blueprint(bp)

    with app.app_context():
        db.create_all()
        _seed_admin_token(app)

    return app

def _seed_admin_token(app):
    # Crea el token del admin si no existe
    from app.models import AdminToken
    if not AdminToken.query.filter_by(username='admin').first():
        token = AdminToken(username='admin', token='12345')
        db.session.add(token)
        db.session.commit()
