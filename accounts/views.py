from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate

def register_view(request):
    if request.method == "GET" :
        return render(request, "register.html")
    elif request.method == "POST":
        first_name = request.POST.get("first_name", None)
        last_name = request.POST.get("last_name", None)
        username = request.POST.get("username", None)
        email = request.POST.get("email", None)
        password = request.POST.get("password", None)
        password1 = request.POST.get("confirm_password", None)
        if not username or not email or not password or not password1:
            return HttpResponse('Fields are required')
        if password != password1:
            return HttpResponse("Password don't match")
        user = User.objects.filter(username=username).first()
        if user:
            return HttpResponse(f"User wit username {username} already exists")
        user = User.objects.create_user(username=username, email=email, password=password, first_name=first_name, last_name=last_name)
        login(request, user)
        return redirect("home")

def login_view(request):
    if request.method == "GET":
        return render(request, 'login.html')
    elif request.method == "POST":
        username = request.POST.get("username", None)
        password = request.POST.get("password", None)
        if not username or not password:
            return HttpResponse("Fields are required")
        user = User.objects.filter(username=username).first()
        if not user:
            return HttpResponse(f"User with username {username} not found")
        user = authenticate(request, username=username, password=password)
        if not user:
            return HttpResponse("Invalid credentials")
        login(request, user)
        return redirect("home")
    

def logout_view(request):
    if request.method == "POST" or request.method == "GET":
        logout(request)
        return redirect('login')