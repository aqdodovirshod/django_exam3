from django.urls import path, include
from .views import *
urlpatterns = [
    path('', get_all_dishes, name='home'),
    path('add/', add_dishes, name='add-dishes'),
    path('order/', order_view, name='order'),
    path('<int:pk>/add-order/', add_to_order, name='add-to-order'),
]