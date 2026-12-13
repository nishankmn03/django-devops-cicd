from django.http import JsonResponse
from django.db import connection


def home(request):
    return JsonResponse({
        "project": "Automated CI/CD Pipeline",
        "message": "Welcome to our DevOps application!",
        "status": "Running Successfully",
        "technology": "Django + Docker + GitHub Actions",
        "version": "1.0"
    })


def health(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")

        return JsonResponse({
            "status": "healthy",
            "database": "connected",
            "application": "Django DevOps"
        })

    except Exception:
        return JsonResponse({
            "status": "unhealthy",
            "database": "disconnected"
        }, status=503)
