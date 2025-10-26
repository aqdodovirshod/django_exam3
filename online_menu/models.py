from django.db import models
from django.contrib.auth.models import User

class Customer(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Customer's name")


class Dish(models.Model):
    dish_name = models.CharField(max_length=100, verbose_name="dish's name")
    description = models.TextField(null=True, blank=True, verbose_name="Description")
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Price")
    image = models.ImageField(upload_to='dishes/', verbose_name="Image")
    category = models.ForeignKey('Category', on_delete=models.CASCADE, null=True, blank=True)
    def __str__(self):
        return self.dish_name

class ContactMessage(models.Model):
    sender_name = models.CharField(max_length=100, verbose_name="Sender's name")
    sender_email = models.EmailField(verbose_name="Email")
    message = models.TextField(verbose_name="Message")
    sent_at = models.DateTimeField(auto_now=True, verbose_name="Sent at")
    def __str__(self):
        return f"Message from {self.sender_name} ({self.sender_email})"
    

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Category Name")
    description = models.TextField(null=True, blank=True, verbose_name="Description")
    def __str__(self):
        return self.name

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.dish.dish_name} for {self.user.username}"