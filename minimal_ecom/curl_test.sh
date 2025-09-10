#!/bin/bash
# Quick cURL test script for minimal_ecom API (no jq)

BASE_URL="http://127.0.0.1:8000"

echo "1) Login as alice (customer)"
curl -s -X POST $BASE_URL/auth/login/ -H "Content-Type: application/json" -d '{"username":"alice"}'
echo -e "\n\n"

echo "2) List products"
curl -s $BASE_URL/products/
echo -e "\n\n"

echo "3) Add Laptop (id=1) to alice's cart (user_id=2)"
curl -s -X POST $BASE_URL/cart/2/add/ -H "Content-Type: application/json" -d '{"product_id":1,"quantity":2}'
echo -e "\n\n"

echo "4) View alice's cart"
curl -s $BASE_URL/cart/2/
echo -e "\n\n"

echo "5) Place order for alice (user_id=2)"
curl -s -X POST $BASE_URL/orders/2/place/
echo -e "\n\n"

echo "6) View alice's order history"
curl -s $BASE_URL/orders/2/
echo -e "\n\n"
