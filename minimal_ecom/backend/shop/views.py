from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from django.http import JsonResponse

def home(request):
    return JsonResponse({
        "message": "Welcome to Minimal E-commerce API!",
        "endpoints": [
            "/auth/login/",
            "/products/",
            "/products/<id>/",
            "/cart/<user_id>/",
            "/cart/<user_id>/add/",
            "/orders/<user_id>/place/",
            "/orders/<user_id>/"
        ]
    })

# Fake in-memory data
USERS = [
    {"id": 1, "username": "admin", "role": "admin"},
    {"id": 2, "username": "alice", "role": "customer"},
]

PRODUCTS = [
    {"id": 1, "title": "Laptop", "price": 1200, "inventory": 5, "created_by": 1},
    {"id": 2, "title": "Phone", "price": 800, "inventory": 10, "created_by": 2},
]

CARTS = {2: []}
ORDERS = []
ORDER_COUNTER = 1

# AUTH
@api_view(["POST"])
@permission_classes([AllowAny])
def login(request):
    username = request.data.get("username")
    user = next((u for u in USERS if u["username"] == username), None)
    if not user:
        return Response({"detail": "Invalid credentials"}, status=400)
    return Response({"token": f"fake-jwt-for-{username}", "user": user})

# PRODUCTS
@api_view(["GET"])
def list_products(request):
    return Response(PRODUCTS)

@api_view(["GET"])
def product_detail(request, pk):
    product = next((p for p in PRODUCTS if p["id"] == pk), None)
    if not product:
        return Response({"detail": "Not found"}, status=404)
    return Response(product)

# CART
@api_view(["GET"])
def cart_view(request, user_id):
    return Response(CARTS.get(user_id, []))

@api_view(["POST"])
def add_to_cart(request, user_id):
    product_id = request.data.get("product_id")
    qty = int(request.data.get("quantity", 1))
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        return Response({"detail": "Invalid product"}, status=400)
    CARTS.setdefault(user_id, [])
    CARTS[user_id].append({"product_id": product_id, "quantity": qty})
    return Response({"cart": CARTS[user_id]})

# ORDERS
@api_view(["POST"])
def place_order(request, user_id):
    global ORDER_COUNTER
    cart = CARTS.get(user_id, [])
    if not cart:
        return Response({"detail": "Cart empty"}, status=400)

    total = 0
    items = []
    for item in cart:
        product = next(p for p in PRODUCTS if p["id"] == item["product_id"])
        if product["inventory"] < item["quantity"]:
            return Response({"detail": f"Not enough stock for {product['title']}"}, status=400)
        product["inventory"] -= item["quantity"]
        total += product["price"] * item["quantity"]
        items.append({"product": product, "quantity": item["quantity"]})

    order = {"id": ORDER_COUNTER, "user_id": user_id, "total": total, "items": items}
    ORDERS.append(order)
    ORDER_COUNTER += 1
    CARTS[user_id] = []
    return Response(order, status=201)

@api_view(["GET"])
def order_history(request, user_id):
    user_orders = [o for o in ORDERS if o["user_id"] == user_id]
    return Response(user_orders)
