import logging
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import Student

logger = logging.getLogger(__name__)


def health_check(request):
    return JsonResponse({"status": "ok"}, status=200)


def student_list(request):
    students = list(Student.objects.values("id", "name", "email", "branch"))
    return JsonResponse({"students": students, "count": len(students)}, status=200)


def student_detail(request, student_id):
    logger.info("Looking up student_id=%s", student_id)
    student = get_object_or_404(Student, id=student_id)
    return JsonResponse({
        "student_id": student.id,
        "name": student.name,
        "email": student.email,
        "branch": student.branch,
    }, status=200)
