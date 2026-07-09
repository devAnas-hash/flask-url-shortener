import logging
from flask import Flask, render_template
from config import Config
from models import db
from routes import bp

def create_app():
    """Application Factory"""
    app = Flask(__name__)
    app.config.from_object(Config)

    # Professional touch: Setup basic logging
    logging.basicConfig(level=logging.INFO)

    # Initialize database
    db.init_app(app)

    # Register Blueprints
    app.register_blueprint(bp)

    # Create database tables
    with app.app_context():
        db.create_all()

    # -------------------------
    # Error Handlers
    # -------------------------
    @app.errorhandler(404)
    def page_not_found(error):
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def internal_server_error(error):
        db.session.rollback()
        return render_template("500.html"), 500

    return app

app = create_app()

# Error Fix: 'name' should be '__name__' and 'main' should be '__main__'
if __name__ == "__main__":
    app.run(debug=True)