"""Student Management System - application factory."""
import os
import time

from flask import Flask
from sqlalchemy.exc import OperationalError

from .models import db
from .routes import bp

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")


def create_app(config=None):
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL", "sqlite:///students.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-change-me")
    app.config["APP_VERSION"] = APP_VERSION
    if config:
        app.config.update(config)

    db.init_app(app)
    app.register_blueprint(bp)

    with app.app_context():
        _create_tables_with_retry(retries=1 if app.testing else 15)
    return app


def _create_tables_with_retry(retries, delay=2):
    """Create tables; wait for the database container when it is starting."""
    for attempt in range(1, retries + 1):
        try:
            db.create_all()
            return
        except OperationalError:
            if attempt == retries:
                raise
            time.sleep(delay)
