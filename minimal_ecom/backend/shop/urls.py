from django.urls import path
from . import views

urlpatterns = [
    path("auth/login/", views.login),
    path("products/", views.list_products),
    path("products/<int:pk>/", views.product_detail),
    path("cart/<int:user_id>/", views.cart_view),
    path("cart/<int:user_id>/add/", views.add_to_cart),
    path("orders/<int:user_id>/place/", views.place_order),
    path("orders/<int:user_id>/", views.order_history),
    path("", views.home),


]
