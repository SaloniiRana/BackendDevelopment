# Lecture 26: Django Framework — Detailed Overview, Architecture, and Setup

## Key Concepts
- **MVT Architecture:** Model (ORM/data layer), View (request/business logic), Template (presentation layer).
- **Project vs. App:** `student_system` is the project container (`settings.py`, `urls.py`, `wsgi.py`, `asgi.py`), while `students` is a modular app registered in `INSTALLED_APPS`.
- **Endpoints:** `/` returns a JSON API status response (`JsonResponse`), and `/welcome/` returns an HTML greeting (`HttpResponse`).

## Run Instructions
~~~bash
cd student_system
python manage.py runserver
# Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
~~~
