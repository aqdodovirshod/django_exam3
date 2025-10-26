from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *


def get_all_dishes(request):
    if not request.user.is_authenticated:
        return redirect('login')
    products = Dish.objects.all()
    return render(request, "home.html", context={"data": products})

def add_dishes(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.method == "GET":
        categories = Category.objects.all()
        return render(request, "create.html", context={"categories": categories})
    elif request.method == "POST":
        dish_name = request.POST.get("dish_name", None)
        description = request.POST.get("description", None)
        price = request.POST.get("price", None)
        category_id = request.POST.get("category_id")
        image = request.FILES.get("image") 
        if not dish_name or not description or not price or not category_id or not image:
            return HttpResponse("All fields are required")
        category = Category.objects.filter(id=category_id).first()
        if not category:
            return HttpResponse(f"Category with id {category_id} not found")
        Dish.objects.create(dish_name=dish_name, description=description, price=price, category=category, image=image)
        return redirect("home")

def add_to_order(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')
    dish = Dish.objects.filter(id=pk).first()
    if not dish:
        return HttpResponse("Dish not found")
    Order.objects.create(user=request.user, dish=dish)
    return redirect('order')

def order_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    orders = Order.objects.filter(user=request.user)
    return render(request, "order.html", context={"orders": orders})
