from flask import Flask


def create_app():
    """Aplicação factory para facilitar testes e configuração."""
    app = Flask(__name__)

    from .routes import bp as main_bp
    app.register_blueprint(main_bp)

    return app
