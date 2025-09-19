from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def login_user(request):
    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))
        email = data.get("email")
        password = data.get("password")

        # Try to authenticate (Django uses username, so we map email to username field if needed)
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return JsonResponse({"message": " Email not registered!"}, status=400)

        user = authenticate(username=user.username, password=password)
        if user is not None:
            return JsonResponse({"message": "Login successful!"}, status=200)
        else:
            return JsonResponse({"message": "Invalid password!"}, status=400)

    return JsonResponse({"message": "Invalid request"}, status=405)
