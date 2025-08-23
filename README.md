
# Vibeosys Assignment – Product API (Django REST + Optional FastAPI)

This repository contains a **Product API** implemented with **Django 5 + Django REST Framework (DRF)** using **SQLite**.
Optionally, you can run an equivalent API using **FastAPI + SQLAlchemy** if you prefer.

---

## Contents

- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Quick Start (Django + DRF)](#quick-start-django--drf)
- [API Endpoints (Django)](#api-endpoints-django)
- [Optional: Run with FastAPI](#optional-run-with-fastapi)
- [GitHub: Add & Push README](#github-add--push-readme)
- [Troubleshooting](#troubleshooting)

---

## Tech Stack

- **Python** 3.10+ recommended
- **Django** 5.x
- **Django REST Framework** (DRF)
- **SQLite** (default local DB)
- **Optional**: FastAPI, Uvicorn, SQLAlchemy

---

## Project Structure

```
vibeosys_assignment/
└── vibeosys_assignment/              # Django project root (has manage.py, db.sqlite3)
    ├── manage.py
    ├── db.sqlite3                    # created after migrations; may be absent initially
    ├── products/                     # Django app
    │   ├── models.py                 # Product model (db_table="products")
    │   ├── serializers.py            # ProductSerializer (DRF)
    │   ├── views.py                  # List/Retrieve/Create/Update views
    │   └── urls.py                   # /product/* endpoints
    └── vibeosys_assignment/
        ├── settings.py               # Django settings (DRF enabled, pagination=10)
        └── urls.py                   # includes products.urls
```

> Note: Depending on how you unpacked the zip, you might see an extra nested folder. The **Django root** is the folder that contains `manage.py`.

---

## Quick Start (Django + DRF)

1) **Create & activate a virtual environment**

**Windows (PowerShell)**
```powershell
cd path\to\vibeosys_assignment\vibeosys_assignment
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
cd path/to/vibeosys_assignment/vibeosys_assignment
python3 -m venv .venv
source .venv/bin/activate
```

2) **Install dependencies**
```bash
pip install django djangorestframework
```

3) **Apply migrations / create the database**
```bash
python manage.py makemigrations products
python manage.py migrate
```

4) **Run the development server**
```bash
python manage.py runserver
```

5) **Open the API**
- Home: `http://127.0.0.1:8000/`
- Endpoints: see below

---

## API Endpoints (Django)

The `products` app exposes these routes (from `products/urls.py`):

- **List (paginated)**  
  `GET /product/list?page=N`

- **Retrieve by ID**  
  `GET /product/<pid>/info`

- **Create**  
  `POST /product/add`  
  Body (JSON):
  ```json
  {
    "name": "Sample",
    "category": "finished",
    "description": "Demo item",
    "product_image": "https://example.com/img.png",
    "sku": "SKU-001",
    "unit_of_measure": "mtr",
    "lead_time": 5
  }
  ```

- **Update**  
  `PUT /product/<pid>/update`  
  Body (JSON – send only fields you want to change):
  ```json
  {
    "name": "Updated name",
    "lead_time": 7
  }
  ```

**Allowed values**
- `category`: `finished | semi-finished | raw`
- `unit_of_measure`: `mtr | mm | ltr | ml | cm`

> Pagination defaults to page size 10 (DRF PageNumberPagination in `settings.py`).

---

## Optional: Run with FastAPI

You can also run an equivalent API using FastAPI + SQLAlchemy (reusing the same `db.sqlite3`).

1) Save a `main.py` **in the same folder as `db.sqlite3`** (the Django root with `manage.py`).  
2) Install FastAPI dependencies:
```bash
pip install fastapi uvicorn[standard] sqlalchemy pydantic
```
3) Run:
```bash
uvicorn main:app --reload
```
4) Docs:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

> If you see `sqlite3.DatabaseError: file is not a database`, delete the stale `db.sqlite3` and let FastAPI recreate it, or run Django migrations first to create a valid DB.

---

## GitHub: Add & Push README

From the **project root** (the folder that contains the outer `vibeosys_assignment/`):

```bash
git init
git add README.md
git commit -m "Add README with setup and API usage"
git remote add origin https://github.com/<your-username>/<your-repo>.git
git branch -M main
git push -u origin main
```

If the remote already exists:
```bash
git remote set-url origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

If GitHub has an existing commit (e.g., auto-created README), pull first:
```bash
git pull origin main --rebase
git push -u origin main
```

---

## Troubleshooting

- **`ModuleNotFoundError: No module named 'django'`**  
  Install Django in your venv: `pip install django`

- **`ModuleNotFoundError: No module named 'rest_framework'`**  
  Install DRF: `pip install djangorestframework`

- **`sqlite3.DatabaseError: file is not a database`**  
  Your `db.sqlite3` is corrupt or not yet initialized.  
  - If using Django: run `python manage.py migrate` to create it.  
  - If using FastAPI only: delete `db.sqlite3` and let SQLAlchemy create new tables.

- **`uvicorn` not recognized**  
  Use `python -m uvicorn main:app --reload` or install: `pip install uvicorn[standard]`.

- **Port already in use**  
  Stop other servers or change port: `python manage.py runserver 0.0.0.0:8001` or `uvicorn main:app --reload --port 8001`.

---

## License
MIT (or update accordingly)
