from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def signup_user(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body.decode("utf-8"))
            username = data.get("username")
            email = data.get("email")
            password = data.get("password")

            # check if user already exists
            if User.objects.filter(username=username).exists():
                return JsonResponse({"message": "Username already taken"}, status=400)
            
            if User.objects.filter(email=email).exists():
                return JsonResponse({"message": "Email already registered"}, status=400)

            # create new user
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()

            return JsonResponse({"message": "Signup successful!"}, status=201)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
    
    return JsonResponse({"message": "Invalid request method"}, status=405)
