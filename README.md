# 🎟️ CLRD Ticketing API

A ticketing system built with **FastAPI** to enable real-time complaint logging and resolution between users and administrators.

---

## 🚀 Features

### ✅ Users Can:
- Create a new support ticket
- Add follow-up comments using phone number as identifier
- View their ticket history
- Close an open ticket
- Cannot create more than one open ticket per phone number

### 🛠️ Admins Can:
- View all tickets
- Filter by status (`OPEN`, `IN_PROGRESS`, `RESOLVED`, `CLOSED`, `ALL`)
- Update ticket status
- Add response comments
- Close tickets

### ⚙️ Background Task (Celery + Redis):
- Automatically closes `IN_PROGRESS` tickets after 48 hours of no user response

### 🔐 Security:
- All endpoints are protected using an `x-api-key` header

---

## 🧱 Tech Stack

- Python 3.13
- FastAPI
- PostgreSQL
- SQLAlchemy
- Uvicorn (for development)
- Pydantic
- Redis
- Celery
- OpenAPI (SwaggerUI)

---

## 📁 Project Structure

```

app/
├── core/               # Celery app, config
├── crud/               # Database logic
├── models/             # SQLAlchemy models
├── routes/             # FastAPI routes (users, admin)
├── schemas/            # Pydantic schemas
├── celery\_tasks/       # Background job definitions
├── main.py             # Application entry point

````

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone git clone https://ifecog@bitbucket.org/nqb8-dev-team/ticketing.git
````

### 2. Create and Activate Virtual Environment

```bash
python -m venv venv
# Activate it:
# On Windows:
venv\Scripts\activate
# On Unix/macOS:
source venv/bin/activate
```

### 3. Install Requirements

```bash
pip install -r requirements.txt
```

### 4. Start Redis (on WSL or Docker)

```bash
# On WSL:
sudo service redis-server start

# OR using Docker:
docker run -d -p 6379:6379 redis
```

### 5. Run Application (Dev)

```bash
uvicorn app.main:app --reload
```
---

## 🧪 Health Check

```bash
GET /
# Response: { "message": "CLRD Ticketing API is running!" }

GET /health
# Response: { "status": "CLRD Ticketing API is...wait for it>>> healthy!" }
```

### 6. Start Celery Worker

```bash
celery -A app.core.celery.celery_app worker --loglevel=info --pool=solo
```

---

## 🔑 API Authentication

All routes require an API key in the request headers:

```
x-api-key: YOUR_SECRET_API_KEY
```

You can set this via `.env` or hardcode it in a config file during development.

---

## 🔎 API Documentation

* **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
* **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## 📬 Sample Endpoints

### 📱 User Routes

* `POST /tickets/` – Create ticket
* `GET /tickets/by-phone/{phone_number}` – View ticket history
* `POST /tickets/{phone_number}/comments` – Add comment as user
* `PATCH /tickets/{ticket_id}/close` – Close your ticket

### 🛡️ Admin Routes

* `GET /admin/tickets/?status=OPEN` – Get tickets by status
* `GET /admin/tickets/{ticket_id}` – View single ticket
* `PATCH /admin/tickets/{ticket_id}` – Update ticket status
* `POST /admin/tickets/{ticket_id}/comments` – Add admin response

---

## 🧠 Environment Variables (`.env`)

```env
API_KEY=secret-api-key
DATABASE_URL=postgresql://postgres:db_password@localhost:db_port/db_name
REDIS_URL=redis://localhost:redis_port
```

---

## 📄 License

MIT License – [Open Source, Use Freely](LICENSE)

---


