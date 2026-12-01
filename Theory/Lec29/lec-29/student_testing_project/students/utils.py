import requests


def get_external_data(student_id: int) -> dict:
    try:
        response = requests.get(f"[https://api.example.com/students/](https://api.example.com/students/){student_id}", timeout=3)
        response.raise_for_status()
        return {"data": response.json(), "error": None}
    except requests.Timeout:
        return {"data": None, "error": "External service timed out"}
    except requests.RequestException as exc:
        return {"data": None, "error": str(exc)}
