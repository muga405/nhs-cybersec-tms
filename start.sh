#!/usr/bin/env bash
# ---------------------------------------------------------------
#  NHS CyberSec TMS -- Gunicorn launcher
#
#  Usage:
#    chmod +x start.sh
#    ./start.sh
#
#  Override defaults with environment variables:
#    HOST=127.0.0.1 PORT=8000 WORKERS=2 ./start.sh
# ---------------------------------------------------------------

HOST="${HOST:-0.0.0.0}"
PORT="${PORT:-5000}"
WORKERS="${WORKERS:-4}"
TIMEOUT="${TIMEOUT:-120}"

echo "---------------------------------------------------------------"
echo "  NHS CyberSec TMS -- Starting with Gunicorn"
echo "  URL     : http://${HOST}:${PORT}"
echo "  Workers : ${WORKERS}"
echo "  Timeout : ${TIMEOUT}s"
echo "  Admin   : admin / Password1!"
echo "---------------------------------------------------------------"

exec gunicorn wsgi:app \
    --workers "${WORKERS}" \
    --bind "${HOST}:${PORT}" \
    --timeout "${TIMEOUT}" \
    --access-logfile - \
    --error-logfile - \
    --log-level info
