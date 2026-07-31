from django.http import JsonResponse
from django.urls import path


def index(request):
    return JsonResponse({"message": "Hello from your AfriDeploy Django starter!"})


def health(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("", index),
    path("health", health),
]
