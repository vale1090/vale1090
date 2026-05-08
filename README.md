# SMB Defensive Scanner API (Sprint 1)

FastAPI backend focused on **defensive** domain hygiene checks for small businesses.

## Sprint 1 scope
- FastAPI app bootstrapping
- SQLite database + SQLAlchemy models
- JWT authentication (register/login/me)
- Domain validation utility
- First safe scan endpoint: DNS + TLS metadata checks only (no exploit scanning)

## Run
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API docs
- `http://127.0.0.1:8000/docs`
