# Backend

A minimal FastAPI app.

## Setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

With the virtualenv activated:

```bash
python3 main.py
```

(Equivalent to `uvicorn main:app --reload --port 8000`.)

Then open:

- http://localhost:8000 — returns `{"message": "Hello, World!"}`
- http://localhost:8000/docs — interactive API docs
