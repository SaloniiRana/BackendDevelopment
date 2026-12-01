# Lecture 19: Implementing RESTful APIs — Building API Endpoints

## Features Implemented
- Full CRUD endpoints for `/students` with filtering (`branch`, `department_id`, `search`) and pagination (`page`, `limit`, `total`, `total_pages`).
- Course management endpoints (`GET /courses`, `POST /courses`).
- Nested enrollment endpoints (`/students/{student_id}/enrollments`).
- Pydantic request/response validation and HTTP status codes (`200`, `201`, `204`, `404`, `409`, `422`).
- Interactive Swagger UI available at `http://127.0.0.1:8000/docs`.

## Run Instructions
```bash
cd student_api
pip install -r requirements.txt
python main.py
