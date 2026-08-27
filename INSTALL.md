# Installation Guide

## Prerequisites

- **Python 3.11+** (the system interpreter)
- **pip** (bundled with Python)

No virtual environment is required — the install script uses the system Python.

## Step-by-step

### 1. Run the setup script

```bash
bash install.sh
```

This single command does everything:

1. Copies `.env.example` → `.env` (if missing) and generates a session secret.
2. Installs all Python packages from `requirements.txt`.
3. Creates the SQLite database (`app.db`) with the correct schema.
4. Seeds 30 days of sample check-ins and a default settings row.

The script **exits** after setup — it does NOT start the server.  
Re-running it is safe (idempotent): existing data is left untouched.

### 2. Start the server

```bash
python3 -m uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}
```

Open **http://localhost:8000** in your browser.

### 3. Seed more data (optional)

If you want to re-seed the demo data at any time, visit `/seed` in the browser or run:

```bash
python3 seed.py
```

---

## Troubleshooting

| Symptom | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'fastapi'` | Run `pip3 install -r requirements.txt` |
| `Address already in use` | Another process is on port 8000; use `PORT=8001` or kill the other process |
| Blank dashboard | Visit `/seed` to populate demo data |
| `database is locked` | Only one uvicorn worker can use SQLite; use `--workers 1` (the default) |
