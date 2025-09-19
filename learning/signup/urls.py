from django.urls import path
from .views import signup_user  # import your view from views.py

urlpatterns = [
    path("", signup_user),  # /api/signup/ endpoint
]
