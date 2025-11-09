# Fullstack FastAPI + PostgreSQL + Frontend

## 🚀 Backend Setup

1. Create PostgreSQL DB:
```
createdb learningdb
```

2. Import sample data:
```
psql learningdb < sample_data.sql
```

3. Install dependencies:
```
pip install -r requirements.txt
```

4. Run backend:
```
uvicorn main:app --reload
```

Backend runs at:
http://127.0.0.1:8000

Docs:
http://127.0.0.1:8000/docs

---

## 🌐 Frontend Setup
Open `frontend/index.html` in browser.
