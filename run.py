"""
NHS CyberSec TMS — Development runner.

HOW TO RUN
──────────
Option A (recommended — double-click or terminal):
    python run.py

Option B (PyCharm):
    Right-click run.py → Run 'run'
    If you get ModuleNotFoundError, go to:
        Run → Edit Configurations → Working directory
        and set it to the folder that contains this run.py file.

Option C (Gunicorn / production):
    gunicorn wsgi:app --workers 4 --bind 0.0.0.0:5000

Open browser at:  http://localhost:5000
Admin login:      admin / Password1!
"""

import sys
import os

# ── CRITICAL: make sure the folder that contains nhs_app/ is on sys.path ──
# This works whether you run from the project root, from PyCharm, or from
# any other working directory — because we resolve relative to __file__.
_HERE = os.path.dirname(os.path.abspath(__file__))

# Change working directory to the project root so SQLite database,
# instance/ folder and all relative paths resolve correctly on Windows.
os.chdir(_HERE)

# Add project root to Python path so `from nhs_app.app import ...` works.
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from nhs_app.app import create_app

app = create_app()

if __name__ == "__main__":
    print("=" * 60)
    print("  NHS CyberSec TMS")
    print("  Jean Pierre Baraka Muganza (2304461)")
    print("  Newman University Birmingham")
    print("=" * 60)
    print("  URL:   http://localhost:5000")
    print("  Admin: admin / Password1!")
    print("  Test:  test_nurse_b5 / Password1!")
    print("=" * 60)
    app.run(debug=False, port=5000, host="0.0.0.0", use_reloader=False)
