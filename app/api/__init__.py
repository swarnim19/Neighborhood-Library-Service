from flask import Flask


def register_blueprints(app: Flask):
    from .books import bp as books_bp
    from .members import bp as members_bp
    from .loans import bp as loans_bp
    from .health import bp as health_bp
    from .search import bp as search_bp

    app.register_blueprint(health_bp)
    app.register_blueprint(books_bp, url_prefix='/books')
    app.register_blueprint(members_bp, url_prefix='/members')
    app.register_blueprint(loans_bp, url_prefix='/loans')
    app.register_blueprint(search_bp, url_prefix='/search')
