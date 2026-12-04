"""Flask extension instances.

Why this file exists:
    In a Flask application factory, extensions (like SQLAlchemy and Migrate)
    are created *before* the Flask `app` object exists. Defining them here as
    unattached instances prevents circular imports between `app/__init__.py`,
    models, and routes. Later, `create_app()` binds each extension to the
    application via `extension.init_app(app)`.
"""

from flask_cors import CORS
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
migrate = Migrate()
cors = CORS()
