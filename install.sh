#!/usr/bin/env bash
# Pulse — one-command setup: deps → seed → done (exits, never starts server)
set -euo pipefail

cd "$(dirname "$0")"

echo "=== Pulse setup ==="

# Generate session secret if .env doesn't have one
if [ ! -f .env ]; then
  cp .env.example .env
fi
if ! grep -q '^SESSION_SECRET=' .env 2>/dev/null || grep -q 'SESSION_SECRET=change-me' .env 2>/dev/null; then
  NEW_SECRET="cenius-$(python3 -c 'import secrets; print(secrets.token_hex(16))')"
  if grep -q '^SESSION_SECRET=' .env 2>/dev/null; then
    sed -i "s|^SESSION_SECRET=.*|SESSION_SECRET=${NEW_SECRET}|" .env
  else
    echo "SESSION_SECRET=${NEW_SECRET}" >> .env
  fi
  echo "  Session secret generated."
fi

# Install Python dependencies
echo "  Installing Python packages..."
pip3 install --upgrade pip setuptools wheel -q
pip3 install -r requirements.txt -q

# Create tables + seed data
echo "  Creating database and seeding demo data..."
python3 -c "
from database import engine, Base
from seed import seed_database
Base.metadata.create_all(bind=engine)
seed_database()
print('  Database ready — 30 days of sample runs seeded.')
"

echo ""
echo "=== Setup complete ==="
echo "Run the app:  python3 -m uvicorn main:app --host 0.0.0.0 --port \${PORT:-8000}"
echo "Then open:    http://localhost:8000"
