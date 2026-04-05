"""
WSGI entry point for Gunicorn / production.

    gunicorn wsgi:app --workers 4 --bind 0.0.0.0:5000
"""

import sys
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(_HERE)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from nhs_app.app import create_app

app = create_app()
