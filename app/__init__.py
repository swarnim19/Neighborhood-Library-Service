from flask import Flask
from .config import Config
from .extensions import db, migrate, redis_client, es_client
from .api import register_blueprints


def create_app(config_object: str | None = None):
    app = Flask(__name__)
    app.config.from_object(Config)

    # init extensions
    db.init_app(app)
    migrate.init_app(app, db)
    redis_client.init_app(app)
    es_client.init_app(app)

    register_blueprints(app)

    return app
