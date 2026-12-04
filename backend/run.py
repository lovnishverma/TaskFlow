"""Development and WSGI entry point for the TaskFlow Flask backend.

Run locally:
    flask run --debug
or:
    python run.py
"""

import os

from app import create_app

app = create_app(os.getenv("FLASK_ENV", "development"))

if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=app.config.get("DEBUG", False))
