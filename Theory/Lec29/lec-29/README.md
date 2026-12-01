# Lecture 29: Testing and Debugging Django Applications

## Overview
Implements automated unit, endpoint, database, and mocked dependency tests in Django using `TestCase`, `SimpleTestCase`, Django's test client, `reverse()`, and `unittest.mock.patch`.

## Test Suite Coverage (`students/tests.py`)
1. **Health Endpoint Test (`test_health_endpoint`):** Verifies `GET /api/health/` returns HTTP `200` and `{"status": "ok"}`.
2. **List & Parameterized Detail Tests (`test_student_list_and_detail_endpoints`):** Uses an isolated test database record and `reverse("student-detail", kwargs={"student_id": student.id})`.
3. **Failure Path Test (`test_unknown_student_returns_404`):** Verifies missing student IDs return HTTP `404`.
4. **Mocked External Service Tests (`ExternalServiceTest`):** Patches `students.utils.requests.get` to test both `requests.Timeout` handling and successful JSON responses without live network calls.

## Run Tests Locally
~~~bash
cd student_testing_project
python manage.py test -v 2
~~~
