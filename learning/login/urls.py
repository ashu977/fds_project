from django.urls import path
from .views import login_user  # import your view from views.py

urlpatterns = [
    path("", login_user),  # /api/register/ endpoint
]
