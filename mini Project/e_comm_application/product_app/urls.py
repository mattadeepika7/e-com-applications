from django.urls import path
from . import views

urlpatterns = [
    path('add_product/', views.add_product),
    path('view_product/', views.view_product),
    path('delete_product/<int:id>/', views.delete_product),
    path('update_product/<int:id>/', views.update_product),
    path('add_to_cart/<int:id>/', views.add_to_cart),
    path('cart/', views.cart_page),
    path('remove_from_cart/<int:id>/', views.remove_from_cart),
]