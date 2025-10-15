from django.http import HttpResponse, JsonResponse, HttpResponseRedirect
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.views.decorators.http import require_http_methods
<<<<<<< HEAD
from django.views.decorators.csrf import csrf_exempt
=======
from django.views.decorators.csrf import csrf_exempt 
>>>>>>> debf6c04ad98c7617a23c439c5a793407960cb5f

from .models import UserDetails

def home(request):
<<<<<<< HEAD
=======

>>>>>>> debf6c04ad98c7617a23c439c5a793407960cb5f
    return HttpResponse("Hello, world! This is Loginify.")

def success(request):
    return render(request, "loginify/success.html")

@require_http_methods(["GET", "POST"])
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")

        if not username or not email:
            return render(request, "loginify/signup.html", {"error": "Please fill all fields"})

<<<<<<< HEAD
=======
    
>>>>>>> debf6c04ad98c7617a23c439c5a793407960cb5f
        if UserDetails.objects.filter(email=email).exists():
            return render(request, "loginify/signup.html", {"error": "Email already taken"})

        UserDetails.objects.create(username=username, email=email, password=password)
        return redirect("login")
    return render(request, "loginify/signup.html")

@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")

        try:
            user = UserDetails.objects.get(email=email)
        except UserDetails.DoesNotExist:
            return render(request, "loginify/login.html", {"error": "Invalid email or password"})

        if user.password == password:
            return redirect("success")
        else:
            return render(request, "loginify/login.html", {"error": "Wrong password"})
    return render(request, "loginify/login.html")

# CRUD JSON APIs

def api_users_list(request):
    data = list(UserDetails.objects.values("username", "email"))
    return JsonResponse({"users": data})

def api_user_by_email(request, email):
    user = get_object_or_404(UserDetails, email=email.lower())
    return JsonResponse({"username": user.username, "email": user.email})

@csrf_exempt
@require_http_methods(["POST"])
def api_user_update(request, email):
    user = get_object_or_404(UserDetails, email=email.lower())
    username = request.POST.get("username")
    password = request.POST.get("password")
    updates = {}
    if username:
        user.username = username
        updates["username"] = username
    if password is not None:
        user.password = password
<<<<<<< HEAD
        updates["password"] = "***"
=======
        updates["password"] = "***"  
>>>>>>> debf6c04ad98c7617a23c439c5a793407960cb5f
    user.save()
    return JsonResponse({"updated": True, "fields": updates})

@csrf_exempt
@require_http_methods(["DELETE", "POST"])
def api_user_delete(request, email):
    user = get_object_or_404(UserDetails, email=email.lower())
    user.delete()
    return JsonResponse({"deleted": True, "email": email.lower()})