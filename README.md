# Delivery Tracking

A full-stack delivery tracking application built with FastAPI (backend) and React + TypeScript + MUI (frontend).

## Prerequisites

- Python 3.12+
- Node.js 18+
- MongoDB running on `localhost:27017`

---

## Backend Application

- **API URL:** http://localhost:8007
- **Port:** 8007

### Install Dependencies

```bash
cd backend
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Seed Data

```bash
cd backend
source .venv/bin/activate
python seed.py
```

### Start the API Server

```bash
cd backend
source .venv/bin/activate
uvicorn app.main:app --host 0.0.0.0 --port 8007
```

### Run Tests

```bash
cd backend
source .venv/bin/activate
python -m pytest tests/ -v
```

---

## Frontend Application

- **Application URL:** http://localhost:5177
- **Port:** 5177

### Login Credentials

| Role       | Email               | Password       |
|------------|---------------------|----------------|
| Admin      | admin@test.com      | Admin@123      |
| Dispatcher | dispatcher@test.com | Dispatcher@123 |
| Driver     | driver@test.com     | Driver@123     |

### Install Dependencies

```bash
cd frontend
npm install
```

### Start the Frontend Application

```bash
cd frontend
npm run dev
```
