# UPQC

UPQC is a Flask web app for searching and comparing Amazon product listings.

## Requirements

- Python 3.10 or newer
- The packages listed in `requirements.txt`

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open <http://127.0.0.1:5000> in your browser and register an account.

The app creates its SQLite databases locally. Database files and virtual
environments are ignored by Git and are not part of this repository.

## Configuration

Set `SECRET_KEY` to a long, random value when running the app in a persistent
environment. If it is unset, the app generates a temporary key each time it
starts, which invalidates existing sessions after a restart.

Debug mode is disabled by default. Set `FLASK_DEBUG=1` only for local
development.
